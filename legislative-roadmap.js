/* California's published tentative 2027 calendar, checked 2026-12-10.
   This is a general calendar orientation, not a bill's actual procedural status. */
(function(){
"use strict";
const YEAR=2027, START="2026-12-07", END="2027-10-10";
const SOURCES={
  Assembly:"https://clerk.assembly.ca.gov/sites/clerk.assembly.ca.gov/files/2026-11/2027-assembly-legislative-calendar.pdf",
  Senate:"https://www.senate.ca.gov/legislative-deadlines"
};
const icons=[
'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 9h6M9 13h6M9 17h4"/>',
'<circle cx="9" cy="7" r="3"/><path d="M3 19v-2a6 6 0 0 1 12 0v2M16 4a3 3 0 0 1 0 6M17 13a5 5 0 0 1 4 5v1"/>',
'<path d="M3 8 12 3l9 5H3ZM5 21h14M6 11v7M12 11v7M18 11v7"/>',
'<path d="m8 10-2-5 9-3 3 8M4 11h16v10H4zM8 15h8"/>',
'<circle cx="9" cy="7" r="3"/><path d="M3 19v-2a6 6 0 0 1 12 0v2M16 4a3 3 0 0 1 0 6M17 13a5 5 0 0 1 4 5v1"/>',
'<path d="M3 8 12 3l9 5H3ZM5 21h14M6 11v7M12 11v7M18 11v7"/>',
'<path d="m8 10-2-5 9-3 3 8M4 11h16v10H4zM8 15h8"/>',
'<path d="m4 17 2-6L16 2l5 5-10 10-7 2zM13 5l5 5M4 22h16"/>'
];
const other=house=>house==="Assembly"?"Senate":"Assembly";
function milestones(house){
  const a=house==="Assembly",second=other(house);
  return [
    {label:"Introduction",house,dates:[a?"2027-02-12":"2027-02-19"],detail:"New bills are filed in the "+house+". This is a good time to share practical needs and ideas with a bill author's office."},
    {label:"Policy committees",house,dates:[a?"2027-04-23":"2027-04-30","2027-05-07"],detail:"Committees such as Health, Business and Professions, or Judiciary review the substance of bills referred to them. Fiscal bills have the earlier policy deadline; nonfiscal bills have until May 7."},
    {label:"Appropriations",house,dates:["2027-05-21"],detail:"Bills with fiscal impacts may receive additional financial review. The committee considers costs and budget implications before passage to the floor."},
    {label:"Floor vote",house,dates:["2027-06-04"],detail:"The "+house+" votes on bills from its own chamber. Bills that pass generally proceed to the "+second+"."},
    {label:"Policy committees",house:second,dates:["2027-07-16"],detail:"The "+second+" reviews the bill's policy provisions and may propose changes. This provides another opportunity for input on the substance of the proposal."},
    {label:"Appropriations",house:second,dates:["2027-08-27"],detail:"The "+second+" reviews fiscal impacts when required. Summer recess runs between the July policy deadline and the August 16 reconvening."},
    {label:"Final passage",house:second,dates:["2027-09-10"],detail:"The second chamber votes and the originating chamber must concur in any amendments. Both chambers must agree on identical text before the bill can reach the Governor."},
    {label:"Governor",house:"Governor",dates:[END],detail:"The Governor considers signing or vetoing legislation. October 10 is the year-end deadline for qualifying bills held after September 10; earlier bills may have earlier deadlines."}
  ];
}
function pacificDate(date=new Date()){
  const parts=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit"}).formatToParts(date);
  const get=k=>parts.find(x=>x.type===k).value;
  return get("year")+"-"+get("month")+"-"+get("day");
}
function phase(house,day){
  if(day<START||day>END)return -1;
  return milestones(house).findIndex(s=>day<=s.dates[s.dates.length-1]);
}
function nextDeadline(house,day){
  if(day<START||day>END)return null;
  const stages=milestones(house);
  for(let i=0;i<stages.length;i++){
    const date=stages[i].dates.find(d=>d>=day);
    if(date)return {date,index:i,label:stages[i].label};
  }
  return null;
}
const fmt=s=>new Intl.DateTimeFormat("en-US",{month:"short",day:"numeric",timeZone:"UTC"}).format(new Date(s+"T00:00:00Z"));
const dateLabel=s=>s.dates.map(fmt).join(" / ");
const delta=(a,b)=>Math.round((Date.parse(a)-Date.parse(b))/86400000);
if(typeof module!=="undefined"&&module.exports){module.exports={milestones,phase,nextDeadline,pacificDate};return;}
const root=document.getElementById("legislativeRoadmap");
if(!root)return;
let house="Assembly",selected=null;
const find=s=>root.querySelector(s);
const buttons=[...root.querySelectorAll("[data-roadmap-step]")];
for(const [i,button] of buttons.entries()){
  button.querySelector(".roadmapCircle").innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+icons[i]+'</svg>';
  button.addEventListener("click",()=>{selected=i;render()});
}
function render(){
  const day=pacificDate(),stages=milestones(house),current=phase(house,day);
  const chosen=selected===null?(current<0?0:current):selected;
  const next=nextDeadline(house,day);
  find("#roadmapOrigin").textContent=house+" · House of origin";
  find("#roadmapSecond").textContent=other(house)+" · Second chamber";
  find("#roadmapCross").textContent="Crosses to the "+other(house);
  for(const control of root.querySelectorAll("[data-roadmap-house]"))control.setAttribute("aria-pressed",String(control.dataset.roadmapHouse===house));
  for(const [i,button] of buttons.entries()){
    const s=stages[i];
    button.classList.toggle("roadmapCurrent",i===current);
    button.classList.toggle("roadmapSelected",i===chosen);
    button.classList.toggle("roadmapPast",day>s.dates[s.dates.length-1]);
    if(i===current)button.setAttribute("aria-current","step");else button.removeAttribute("aria-current");
    button.setAttribute("aria-pressed",String(i===chosen));
    button.querySelector(".roadmapMarker").textContent=i===current?"YOU ARE HERE":"";
    button.querySelector(".roadmapLabel").textContent=s.label;
    button.querySelector(".roadmapDate").textContent=dateLabel(s);
    button.setAttribute("aria-label",s.house+" "+s.label+", "+dateLabel(s)+(i===current?", current calendar phase":""));
  }
  find("#roadmapNext").textContent=next?"Next major deadline: "+fmt(next.date)+" · "+next.label+(delta(next.date,day)===0?" · Today":" · "+delta(next.date,day)+" days"):(day<START?"Calendar begins with the 2027–28 session.":"2027 year-end deadline has passed; consult the current official calendar.");
  find("#roadmapRecess").textContent=day>="2027-07-17"&&day<"2027-08-16"?"Summer recess · reconvenes Aug 16":day>="2027-03-19"&&day<"2027-03-29"?"Spring recess · reconvenes Mar 29":"";
  find("#roadmapDetailTitle").textContent=stages[chosen].house+" · "+stages[chosen].label+" · "+dateLabel(stages[chosen]);
  find("#roadmapDetail").textContent=stages[chosen].detail;
  find("#roadmapCalendarSource").href=SOURCES[house];
  find("#roadmapCalendarSource").textContent=house+" calendar";
}
for(const control of root.querySelectorAll("[data-roadmap-house]"))control.addEventListener("click",()=>{house=control.dataset.roadmapHouse;render()});
document.addEventListener("visibilitychange",()=>{if(document.visibilityState==="visible")render()});
window.addEventListener("pageshow",render);
render();
})();