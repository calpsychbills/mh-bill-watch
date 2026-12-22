"""Open a dated review request or independently report its outcome."""
import json
import os
import smtplib
import ssl
import subprocess
import sys
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path
from zoneinfo import ZoneInfo

repo = os.environ["GITHUB_REPOSITORY"]
now = datetime.now(ZoneInfo("America/Los_Angeles"))
day = now.date().isoformat()
branch = "editorial-request/" + day
title = "Bill Watch editorial review — " + day


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def requests():
    return json.loads(run("gh", "pr", "list", "--repo", repo, "--state", "all",
                          "--base", "main", "--head", branch, "--json", "number,title,url"))


def request():
    if requests():
        return
    summary = json.loads(Path("tracker/last_run.json").read_text())
    if summary["date"] != day:
        raise RuntimeError("Today's official ingestion has not completed")
    source = run("git", "rev-parse", "HEAD")
    receipt = {"date": day, "source_commit": source,
               "pending": summary["candidates_pending"], "amendments": summary["amendments_pending"]}
    run("git", "switch", "-c", branch)
    path = Path("tracker/review_requests") / (day + ".json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(receipt, indent=2) + "\n")
    run("git", "add", str(path))
    run("git", "-c", "user.name=github-actions[bot]", "-c",
        "user.email=41898282+github-actions[bot]@users.noreply.github.com",
        "commit", "-m", title)
    # A retry can reuse a previously pushed request if PR creation failed.
    remote = run("git", "ls-remote", "--heads", "origin", "refs/heads/" + branch)
    if not remote:
        run("git", "push", "origin", "HEAD:refs/heads/" + branch)
    run("gh", "pr", "create", "--repo", repo, "--base", "main", "--head", branch,
        "--title", title, "--body", "Manager review requested. Read the dated request file on this branch for the exact source commit and queue counts.")


def outcome():
    matches = [pr for pr in requests() if pr["title"] == title]
    if len(matches) != 1:
        return "no confirmed run", "No unique review request was found for today."
    pr = matches[0]
    login = os.environ["MANAGER_LOGIN"].strip().lower()
    if not login:
        raise ValueError("EDITORIAL_MANAGER_LOGIN is unset")
    pages = json.loads(run("gh", "api", "--paginate", "--slurp",
                           f"repos/{repo}/issues/{pr['number']}/comments"))
    comments = [c for page in pages for c in page if c["user"]["login"].lower() == login]
    for comment in reversed(comments):
        lines = comment["body"].splitlines()
        if not lines or lines[0] not in {"Bill Watch: picked up", "Bill Watch: incomplete",
                                         "Bill Watch: verified live", "Bill Watch: no changes"}:
            continue
        status = "completed" if lines[0] in {"Bill Watch: verified live", "Bill Watch: no changes"} else "incomplete"
        return status, comment["body"] + "\n" + comment["html_url"]
    return "no confirmed run", "Request exists without a recognized manager report.\n" + pr["url"]


def receipt():
    try:
        status, detail = outcome()
    except Exception as exc:
        status, detail = "no confirmed run", "Unable to verify the day's evidence: " + str(exc)
    message = EmailMessage()
    message["Subject"] = f"Bill Watch — {status} — {day}"
    message["From"] = os.environ["SMTP_USER"]
    message["To"] = os.environ["RECEIPT_TO"]
    message.set_content(detail + f"\nhttps://github.com/{repo}/actions/runs/" + os.environ["GITHUB_RUN_ID"])
    if not message["To"]:
        raise ValueError("Set EDITORIAL_RECEIPT_TO before sending")
    with smtplib.SMTP_SSL(os.environ["SMTP_HOST"], 465, timeout=30,
                          context=ssl.create_default_context()) as smtp:
        smtp.login(os.environ["SMTP_USER"], os.environ["SMTP_PASSWORD"])
        smtp.send_message(message)
    if status != "completed":
        raise SystemExit("Editorial receipt sent: " + status)


if __name__ == "__main__":
    action = sys.argv[1]
    hour, function = {"request": (8, request), "receipt": (10, receipt)}[action]
    if not os.environ.get("SCHEDULE") or now.hour == hour:
        function()
