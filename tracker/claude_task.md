# Bill Watch tasks for 2027-01-02

Python has already applied every status, stage, hearing and final-action change from official records, and written today's readout skeleton. Your job is only the judgment work below.

## B. Candidate bills to triage (186 of 186 pending, highest-scoring first)

Every new bill is listed here, so many will be off-topic. For each, decide `include` or `exclude` by following tracker/inclusion_rules.md exactly. Read it first, including its calibration examples: they are the site owner's own decisions. Mental health is read broadly there (care, AI and technology, the legal system, and people's safety, rights, belonging and basic security). When unsure, include and rate Low.

For every `include`, add a full bill entry to data.json, or verify/update the existing entry without duplicating it (all fields in the schema; status/stage as given below; `updatedAt` today; sources must include the official page) and add it to today's readout. Bills not yet heard can have short impact text; say what is known.

Record EVERY decision in tracker/decisions.json as a JSON list: [{"leginfoId": "...", "version": "exact version below", "measure": "AB 1", "decision": "include"|"exclude", "reason": "short"}]. Anything you don't decide stays queued for the next run.

### AB 236 — Crimes: sexual exploitation: clergy.
- leginfoId: `202720280AB236` · suggested id: `ab236` · session: 2027–28
- version: `20270AB23699INT`
- lead author: Asm. Ward
- status: Introduced (stage 1) · matcher score 26.5 (high) · suggested topics: board of psychology, confidentiality, consent, schools, substance use
- why flagged: 'psycholog(?:ist|ists|y|ical)' in body; 'psychotherap' in digest; 'substance use disorder|alcohol (?:and|or' in digest; 'psychotherapist|therapist' in digest; 'pupil|school' in digest
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB236

> Existing law prohibits the touching of an intimate part, as defined, of another person if the touching is against the will of the person touched and is for the specific purpose of sexual arousal, sexual gratification, or sexual abuse. Existing law makes a physician and surgeon, psychotherapist, or alcohol and drug abuse counselor who engages in specified sexual acts or sexual contact with a patient or client guilty of sexual exploitation and makes a violation of those provisions a crime, except as specified, punishable as a misdemeanor or a felony.This bill would make a member of the clergy or a religious counselor, as defined, or a person holding themselves out to be a member of the clergy or a religious counselor, who provides therapeutic counseling services, as defined, and who engages in specified sexual acts or contact with an individual receiving counseling services from that provider guilty of sexual exploitation in a therapeutic counseling relationship. The bill would make a provider of counseling services described above who engages in the above-described acts with a former recipient of counseling services within 2 years following the termination of the counseling relationship guilty of sexual exploitation in a therapeutic counseling relationship if the relationship was terminated primarily for the purpose of engaging in any of those acts. The bill would specify that consent is not a defense to a violation of those provisions and would make the crime punishable as a misdemeanor or a felony. By creating a new crime, this bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that no reimbursement is required by this act for a specified reason.

### AB 91 — Health care coverage: utilization review. 
- leginfoId: `202720280AB91` · suggested id: `ab91` · session: 2027–28
- version: `20270AB9199INT`
- lead author: Asm. Bonta
- status: Introduced (stage 1) · matcher score 22.0 (high) · suggested topics: ai, cmia, insurance, medi-cal, prior authorization
- why flagged: amends HSC 1367.01 (Utilization review); 'confidentiality of medical information|\' in body; subject: health care coverage|health coverage|hea; subject: prior authorization|utilization (?:revie; 'artificial intelligence' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB91

> Existing law, the Knox-Keene Health Care Service Plan Act of 1975, provides for the licensure and regulation of health care service plans by the Department of Managed Health Care. Existing law generally authorizes a health care service plan to use utilization review, under which a licensed physician or a licensed health care professional who is competent to evaluate specific clinical issues may approve, modify, delay, or deny requests for health care services based on medical necessity. For a request prior to or concurrent with the provision of health care services, existing law requires utilization review decisions to be made within 5 business days from the plan’s receipt of the information reasonably necessary and requested by the plan to make the determination, or within 72 hours if the enrollee faces an imminent and serious threat to their health or the normal timeframe would be detrimental to their life or health, as specified.This bill would make technical, nonsubstantive changes to those provisions.

### AB 66 — Public assistance.
- leginfoId: `202720280AB66` · suggested id: `ab66` · session: 2027–28
- version: `20270AB6699INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 9.0 (medium) · suggested topics: -
- why flagged: 'mental health' in digest; 'homeless' in digest
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB66

> Existing law establishes various public assistance programs to provide protection, care, and assistance to the people of the state who are in need of those services.This bill would state the intent of the Legislature to enact legislation that would impose mandatory work requirements for public assistance recipients and require citizenship for welfare eligibility, as provided. The bill would state that the measure would also allow homelessness programs to establish substance abuse and mental health requirements.

### AB 82 — Health care coverage: colorectal cancer screening.
- leginfoId: `202720280AB82` · suggested id: `ab82` · session: 2027–28
- version: `20270AB8299INT`
- lead author: Asm. Aguiar-Curry
- status: Introduced (stage 1) · matcher score 9.0 (medium) · suggested topics: insurance, schools
- why flagged: subject: health care coverage|health coverage|hea; 'health care service plan|disability insu' in digest; 'pupil|school' in digest
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB82

> Existing law, the Knox-Keene Health Care Service Plan Act of 1975, provides for the licensure and regulation of health care service plans by the Department of Managed Health Care, and makes a willful violation of the act a crime. Existing law provides for the regulation of health insurers by the Department of Insurance. Existing law generally requires a health care service plan contract or a health insurance policy issued, amended, or renewed on or after January 1, 2022, to provide coverage without cost sharing for a colorectal cancer screening test assigned either a grade of A or a grade of B by the United States Preventive Services Task Force and for a required colonoscopy for a positive result on a test with those grades.This bill would additionally require that coverage if the screening test is approved by the United States Food and Drug Administration and is included in the most recently published guidelines from the American Cancer Society. Because a violation of the bill by a health care service plan would be a crime, the bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that no reimbursement is required by this act for a specified reason.

### AB 98 — Financial institutions: artificial intelligence.
- leginfoId: `202720280AB98` · suggested id: `ab98` · session: 2027–28
- version: `20270AB9899INT`
- lead author: Asm. Zbur
- status: Introduced (stage 1) · matcher score 7.0 (medium) · suggested topics: ai
- why flagged: subject: artificial intelligence|automated decisi; 'artificial intelligence' in subject
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB98

> Existing law, the Financial Institutions Law, regulates the activities of various financial entities, including commercial banks, industrial banks, trust companies, credit unions, and savings associations. Existing law establishes the Department of Financial Protection and Innovation, which is responsible for the administration and enforcement of specified laws relating to various financial institutions and financial services.This bill would state the intent of the Legislature to enact legislation to regulate financial transactions and account activity initiated, facilitated, or undertaken by an artificial intelligence system or agent, as provided. In this regard, the bill would state the intent that the legislation establish certain requirements related to an artificial intelligence system’s or agent’s ability to authorize financial transactions on a consumer’s account. The bill would state the intent that the legislation establish requirements on artificial intelligence developers to enable financial institutions to discern when interactions involve an artificial intelligence system or agent. The bill would state the intent that the legislation establish safeguards to protect consumers and their financial assets from unauthorized or improper actions by an artificial intelligence system or agent. The bill would make related findings and declarations.

### AB 79 — Department of Technology: high-risk automated decision systems: inventory.
- leginfoId: `202720280AB79` · suggested id: `ab79` · session: 2027–28
- version: `20270AB7999INT`
- lead author: Asm. Ward
- status: Introduced (stage 1) · matcher score 4.8 (medium) · suggested topics: ai, licensing
- why flagged: subject: artificial intelligence|automated decisi; 'artificial intelligence' in body; 'healing arts|licensing board|department ' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB79

> Existing law establishes the Department of Technology within the Government Operations Agency and requires the Director of Technology to supervise the Department of Technology and report directly to the Governor on issues relating to information technology.Existing law requires the department, in coordination with other interagency bodies, to conduct, on or before September 1, 2024, a comprehensive inventory of all high-risk automated decision systems, as defined, that have been proposed for use, development, or procurement by, or are being used, developed, or procured by, state agencies, as defined. Existing law requires the comprehensive inventory to include a description of, among other things, the categories of data and personal information the automated decision system uses to make its decisions. On or before January 1, 2025, and annually thereafter, existing law requires the department to submit a report of the above-described comprehensive inventory to specified committees of the Legislature. Existing law makes this reporting requirement inoperative on January 1, 2029.This bill would, instead, require the department to submit the above-described report annually until January 1, 2034, as provided.

### AB 86 — Medi-Cal eligibility: assets or resources.
- leginfoId: `202720280AB86` · suggested id: `ab86` · session: 2027–28
- version: `20270AB8699INT`
- lead author: Asm. Schiavo
- status: Introduced (stage 1) · matcher score 3.0 (medium) · suggested topics: maternal mental health
- why flagged: 'postpartum|perinatal|maternal mental' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB86

> Existing law establishes the Medi-Cal program, which is administered by the State Department of Health Care Services and under which qualified low-income individuals receive health care services. The Medi-Cal program is in part governed by, and funded pursuant to, federal Medicaid program provisions. Existing law prohibits the use of an assets or resources test for an individual whose income eligibility for Medi-Cal is determined based on the application of a modified adjusted gross income (MAGI).Under existing law, for an applicant or beneficiary whose eligibility is not determined using the MAGI-based financial methods, until July 1, 2027, and subject to the Director of Health Care Services making a determination that systems have been programmed accordingly, the department is required to seek federal approval to implement a disregard of $130,000 in nonexempt property for a case with one member and $65,000 for each additional household member, up to a maximum of 10 members. Existing law, operative on July 1, 2027, and subject to a similar determination by the director, for that non-MAGI applicant or beneficiary, instead requires the department to seek federal approval to implement a resource limit of $21,000 in nonexempt property for a household with one member, $31,000 in nonexempt property for a household with 2 members, and $1,550 for each additional household member, up to a maximum of 10 members.This bill would delete the above-described provisions relating to property or resource limits. The bill would instead prohibit the use of resources, including property or other assets, for Medi-Cal eligibility determination to the extent permitted by federal law. The bill would require the department to seek federal authority to disregard all resources as authorized by the flexibilities provided under certain federal law or other available authorities. By creating new duties for counties relating to Medi-Cal eligibility determinations, the bill would impose a state-mandated local program.The bill would authorize the department to implement these provisions through policy letters or other similar instructions. The bill would require the department, by January 1, 2030, to adopt, amend, or repeal regulations and to update the department’s notices and forms. The bill would make various conforming changes to related provisions. The bill would require the department to provide certain status reports to the Legislature on a semiannual basis until regulations have been adopted.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that, if the Commission on State Mandates determines that the bill contains costs mandated by the state, reimbursement for those costs shall be made pursuant to the statutory provisions noted above.This bill would declare that it is to take effect immediately as an urgency statute.

### AB 74 — Pupil instruction: democracy.
- leginfoId: `202720280AB74` · suggested id: `ab74` · session: 2027–28
- version: `20270AB7499INT`
- lead author: Asm. Jackson
- status: Introduced (stage 1) · matcher score 1.5 (medium) · suggested topics: screening
- why flagged: 'depression|anxiety disorder' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB74

> Existing law establishes the Instructional Quality Commission and requires the commission to, among other things, recommend curriculum frameworks to the State Board of Education.This bill would require the commission, when the state board next revises the history-social science curriculum framework on or after January 1, 2028, to consider including in that framework recommendations for school districts, county offices of education, and charter schools to provide annual, developmentally appropriate lessons that include an emphasis on civic engagement, civic discord, and the key components of preserving democracy and its vital institutions, as provided, for each grade level served.

### AB 83 — Health facilities: emergency medical services.
- leginfoId: `202720280AB83` · suggested id: `ab83` · session: 2027–28
- version: `20270AB8399INT`
- lead author: Asm. Alanis
- status: Introduced (stage 1) · matcher score 1.2 (medium) · suggested topics: -
- why flagged: 'behavioral health' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB83

> Existing law requires the State Department of Public Health to license and regulate various health facilities, including general acute care hospitals. Existing law requires the department to issue a special permit, in addition to a license, to a health facility to offer one or more special services, such as an emergency center, if specified requirements are met, including that the department finds that the standards of care and services are adequate and appropriate.Existing law requires the department to issue a special permit to allow a general acute care hospital to offer emergency stabilization services at a location that is neither inside nor contiguous to the applicant hospital if the hospital provides satisfactory evidence to the department that, among other things, the hospital has a written transfer agreement with the hospital closest to the location where emergency stabilization services will be provided and satisfactory evidence to the department that this location meets certain requirements, including that the location is in the town of Paradise within the County of Butte and serves the same area previously served by Feather River Hospital.This bill would require the department to issue a waiver, as specified, to a publicly owned and operated general acute care hospital, in collaboration with Del Puerto Health Care District, to operate one rural emergency stabilization care unit and waive designated general acute care hospital licensure requirements if specified conditions are met. The bill would limit the term of the waiver based on prescribed factors, including the completion of a hospital build within a 5-mile radius of the emergency stabilization care unit or within 10 years from the initial issuance of the waiver, except as specified.This bill would make legislative findings and declarations as to the necessity of a special statute for Del Puerto Health Care District.

### AB 63 — Black Health and Human Services Navigator.
- leginfoId: `202720280AB63` · suggested id: `ab63` · session: 2027–28
- version: `20270AB6399INT`
- lead author: Asm. Jackson
- status: Introduced (stage 1) · matcher score 1.0 (medium) · suggested topics: crisis
- why flagged: 'crisis (?:stabilization|intervention|lin' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB63

> Existing law establishes the Department of Health Care Access and Information and requires the department to, among other things, maintain a Health Professions Career Opportunity Program that implements programs at colleges and universities selected by the department and includes pipeline programs that provide comprehensive academic enrichment, career development, mentorship, and advising to support students from underrepresented regions and backgrounds to pursue health careers.This bill would require the department to develop criteria for a specialty certificate program and specialized training requirements for a Black Health and Human Services Navigator certification, as specified. The bill would require the department to collect and regularly publish data, not less than annually, including, but not limited to, the number and corresponding demographic information of individuals certified as, and the number of individuals who are actively employed as, a Black Health and Human Services Navigator. The bill would make these provisions subject to an appropriation by the Legislature.

### AB 100 — Budget Act of 2027.
- leginfoId: `202720280AB100` · suggested id: `ab100` · session: 2027–28
- version: `20270AB10099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB100

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 101 — Budget Act of 2027.
- leginfoId: `202720280AB101` · suggested id: `ab101` · session: 2027–28
- version: `20270AB10199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB101

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 102 — Budget Act of 2027.
- leginfoId: `202720280AB102` · suggested id: `ab102` · session: 2027–28
- version: `20270AB10299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB102

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 103 — Budget Act of 2027.
- leginfoId: `202720280AB103` · suggested id: `ab103` · session: 2027–28
- version: `20270AB10399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB103

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 104 — Budget Act of 2027.
- leginfoId: `202720280AB104` · suggested id: `ab104` · session: 2027–28
- version: `20270AB10499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB104

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 105 — Budget Act of 2027.
- leginfoId: `202720280AB105` · suggested id: `ab105` · session: 2027–28
- version: `20270AB10599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB105

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 106 — Budget Act of 2027.
- leginfoId: `202720280AB106` · suggested id: `ab106` · session: 2027–28
- version: `20270AB10699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB106

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 107 — Budget Act of 2027.
- leginfoId: `202720280AB107` · suggested id: `ab107` · session: 2027–28
- version: `20270AB10799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB107

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 108 — Budget Act of 2027.
- leginfoId: `202720280AB108` · suggested id: `ab108` · session: 2027–28
- version: `20270AB10899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB108

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 109 — Budget Act of 2027.
- leginfoId: `202720280AB109` · suggested id: `ab109` · session: 2027–28
- version: `20270AB10999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB109

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 110 — Budget Act of 2027.
- leginfoId: `202720280AB110` · suggested id: `ab110` · session: 2027–28
- version: `20270AB11099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB110

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 111 — Budget Act of 2027.
- leginfoId: `202720280AB111` · suggested id: `ab111` · session: 2027–28
- version: `20270AB11199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB111

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 112 — Budget Act of 2027.
- leginfoId: `202720280AB112` · suggested id: `ab112` · session: 2027–28
- version: `20270AB11299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB112

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 113 — Budget Act of 2027.
- leginfoId: `202720280AB113` · suggested id: `ab113` · session: 2027–28
- version: `20270AB11399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB113

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 114 — Budget Act of 2027.
- leginfoId: `202720280AB114` · suggested id: `ab114` · session: 2027–28
- version: `20270AB11499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB114

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 115 — Budget Act of 2027.
- leginfoId: `202720280AB115` · suggested id: `ab115` · session: 2027–28
- version: `20270AB11599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB115

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 116 — Budget Act of 2027.
- leginfoId: `202720280AB116` · suggested id: `ab116` · session: 2027–28
- version: `20270AB11699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB116

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 117 — Budget Act of 2027.
- leginfoId: `202720280AB117` · suggested id: `ab117` · session: 2027–28
- version: `20270AB11799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB117

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 118 — Budget Act of 2027.
- leginfoId: `202720280AB118` · suggested id: `ab118` · session: 2027–28
- version: `20270AB11899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB118

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 119 — Budget Act of 2027.
- leginfoId: `202720280AB119` · suggested id: `ab119` · session: 2027–28
- version: `20270AB11999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB119

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 120 — Budget Act of 2027.
- leginfoId: `202720280AB120` · suggested id: `ab120` · session: 2027–28
- version: `20270AB12099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB120

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 121 — Budget Act of 2027.
- leginfoId: `202720280AB121` · suggested id: `ab121` · session: 2027–28
- version: `20270AB12199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB121

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 122 — Budget Act of 2027.
- leginfoId: `202720280AB122` · suggested id: `ab122` · session: 2027–28
- version: `20270AB12299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB122

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 123 — Budget Act of 2027.
- leginfoId: `202720280AB123` · suggested id: `ab123` · session: 2027–28
- version: `20270AB12399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB123

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 124 — Budget Act of 2027.
- leginfoId: `202720280AB124` · suggested id: `ab124` · session: 2027–28
- version: `20270AB12499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB124

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 125 — Budget Act of 2027.
- leginfoId: `202720280AB125` · suggested id: `ab125` · session: 2027–28
- version: `20270AB12599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB125

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 126 — Budget Act of 2027.
- leginfoId: `202720280AB126` · suggested id: `ab126` · session: 2027–28
- version: `20270AB12699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB126

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 127 — Budget Act of 2027.
- leginfoId: `202720280AB127` · suggested id: `ab127` · session: 2027–28
- version: `20270AB12799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB127

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 128 — Budget Act of 2027.
- leginfoId: `202720280AB128` · suggested id: `ab128` · session: 2027–28
- version: `20270AB12899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB128

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 129 — Budget Act of 2027.
- leginfoId: `202720280AB129` · suggested id: `ab129` · session: 2027–28
- version: `20270AB12999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB129

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 130 — Budget Act of 2027.
- leginfoId: `202720280AB130` · suggested id: `ab130` · session: 2027–28
- version: `20270AB13099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB130

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 131 — Budget Act of 2027.
- leginfoId: `202720280AB131` · suggested id: `ab131` · session: 2027–28
- version: `20270AB13199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB131

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 132 — Budget Act of 2027.
- leginfoId: `202720280AB132` · suggested id: `ab132` · session: 2027–28
- version: `20270AB13299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB132

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 133 — Budget Act of 2027.
- leginfoId: `202720280AB133` · suggested id: `ab133` · session: 2027–28
- version: `20270AB13399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB133

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 134 — Budget Act of 2027.
- leginfoId: `202720280AB134` · suggested id: `ab134` · session: 2027–28
- version: `20270AB13499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB134

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 135 — Budget Act of 2027.
- leginfoId: `202720280AB135` · suggested id: `ab135` · session: 2027–28
- version: `20270AB13599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB135

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 136 — Budget Act of 2027.
- leginfoId: `202720280AB136` · suggested id: `ab136` · session: 2027–28
- version: `20270AB13699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB136

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 137 — Budget Act of 2027.
- leginfoId: `202720280AB137` · suggested id: `ab137` · session: 2027–28
- version: `20270AB13799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB137

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 138 — Budget Act of 2027.
- leginfoId: `202720280AB138` · suggested id: `ab138` · session: 2027–28
- version: `20270AB13899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB138

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 139 — Budget Act of 2027.
- leginfoId: `202720280AB139` · suggested id: `ab139` · session: 2027–28
- version: `20270AB13999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB139

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 140 — Budget Act of 2027.
- leginfoId: `202720280AB140` · suggested id: `ab140` · session: 2027–28
- version: `20270AB14099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB140

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 141 — Budget Act of 2027.
- leginfoId: `202720280AB141` · suggested id: `ab141` · session: 2027–28
- version: `20270AB14199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB141

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 142 — Budget Act of 2027.
- leginfoId: `202720280AB142` · suggested id: `ab142` · session: 2027–28
- version: `20270AB14299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB142

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 143 — Budget Act of 2027.
- leginfoId: `202720280AB143` · suggested id: `ab143` · session: 2027–28
- version: `20270AB14399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB143

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 144 — Budget Act of 2027.
- leginfoId: `202720280AB144` · suggested id: `ab144` · session: 2027–28
- version: `20270AB14499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB144

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 145 — Budget Act of 2027.
- leginfoId: `202720280AB145` · suggested id: `ab145` · session: 2027–28
- version: `20270AB14599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB145

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 146 — Budget Act of 2027.
- leginfoId: `202720280AB146` · suggested id: `ab146` · session: 2027–28
- version: `20270AB14699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB146

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 147 — Budget Act of 2027.
- leginfoId: `202720280AB147` · suggested id: `ab147` · session: 2027–28
- version: `20270AB14799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB147

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 148 — Budget Act of 2027.
- leginfoId: `202720280AB148` · suggested id: `ab148` · session: 2027–28
- version: `20270AB14899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB148

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 149 — Budget Act of 2027.
- leginfoId: `202720280AB149` · suggested id: `ab149` · session: 2027–28
- version: `20270AB14999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB149

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 150 — Budget Act of 2027.
- leginfoId: `202720280AB150` · suggested id: `ab150` · session: 2027–28
- version: `20270AB15099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB150

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 151 — Budget Act of 2027.
- leginfoId: `202720280AB151` · suggested id: `ab151` · session: 2027–28
- version: `20270AB15199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB151

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 152 — Budget Act of 2027.
- leginfoId: `202720280AB152` · suggested id: `ab152` · session: 2027–28
- version: `20270AB15299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB152

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 153 — Budget Act of 2027.
- leginfoId: `202720280AB153` · suggested id: `ab153` · session: 2027–28
- version: `20270AB15399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB153

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 154 — Budget Act of 2027.
- leginfoId: `202720280AB154` · suggested id: `ab154` · session: 2027–28
- version: `20270AB15499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB154

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 155 — Budget Act of 2027.
- leginfoId: `202720280AB155` · suggested id: `ab155` · session: 2027–28
- version: `20270AB15599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB155

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 156 — Budget Act of 2027.
- leginfoId: `202720280AB156` · suggested id: `ab156` · session: 2027–28
- version: `20270AB15699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB156

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 157 — Budget Act of 2027.
- leginfoId: `202720280AB157` · suggested id: `ab157` · session: 2027–28
- version: `20270AB15799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB157

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 158 — Budget Act of 2027.
- leginfoId: `202720280AB158` · suggested id: `ab158` · session: 2027–28
- version: `20270AB15899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB158

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 159 — Budget Act of 2027.
- leginfoId: `202720280AB159` · suggested id: `ab159` · session: 2027–28
- version: `20270AB15999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB159

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 160 — Budget Act of 2027.
- leginfoId: `202720280AB160` · suggested id: `ab160` · session: 2027–28
- version: `20270AB16099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB160

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 161 — Budget Act of 2027.
- leginfoId: `202720280AB161` · suggested id: `ab161` · session: 2027–28
- version: `20270AB16199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB161

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 162 — Budget Act of 2027.
- leginfoId: `202720280AB162` · suggested id: `ab162` · session: 2027–28
- version: `20270AB16299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB162

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 163 — Budget Act of 2027.
- leginfoId: `202720280AB163` · suggested id: `ab163` · session: 2027–28
- version: `20270AB16399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB163

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 164 — Budget Act of 2027.
- leginfoId: `202720280AB164` · suggested id: `ab164` · session: 2027–28
- version: `20270AB16499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB164

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 165 — Budget Act of 2027.
- leginfoId: `202720280AB165` · suggested id: `ab165` · session: 2027–28
- version: `20270AB16599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB165

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 166 — Budget Act of 2027.
- leginfoId: `202720280AB166` · suggested id: `ab166` · session: 2027–28
- version: `20270AB16699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB166

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 167 — Budget Act of 2027.
- leginfoId: `202720280AB167` · suggested id: `ab167` · session: 2027–28
- version: `20270AB16799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB167

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 168 — Budget Act of 2027.
- leginfoId: `202720280AB168` · suggested id: `ab168` · session: 2027–28
- version: `20270AB16899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB168

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 169 — Budget Act of 2027.
- leginfoId: `202720280AB169` · suggested id: `ab169` · session: 2027–28
- version: `20270AB16999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB169

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 170 — Budget Act of 2027.
- leginfoId: `202720280AB170` · suggested id: `ab170` · session: 2027–28
- version: `20270AB17099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB170

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 171 — Budget Act of 2027.
- leginfoId: `202720280AB171` · suggested id: `ab171` · session: 2027–28
- version: `20270AB17199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB171

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 172 — Budget Act of 2027.
- leginfoId: `202720280AB172` · suggested id: `ab172` · session: 2027–28
- version: `20270AB17299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB172

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 173 — Budget Act of 2027.
- leginfoId: `202720280AB173` · suggested id: `ab173` · session: 2027–28
- version: `20270AB17399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB173

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 174 — Budget Act of 2027.
- leginfoId: `202720280AB174` · suggested id: `ab174` · session: 2027–28
- version: `20270AB17499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB174

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 175 — Budget Act of 2027.
- leginfoId: `202720280AB175` · suggested id: `ab175` · session: 2027–28
- version: `20270AB17599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB175

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 176 — Budget Act of 2027.
- leginfoId: `202720280AB176` · suggested id: `ab176` · session: 2027–28
- version: `20270AB17699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB176

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 177 — Budget Act of 2027.
- leginfoId: `202720280AB177` · suggested id: `ab177` · session: 2027–28
- version: `20270AB17799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB177

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 178 — Budget Act of 2027.
- leginfoId: `202720280AB178` · suggested id: `ab178` · session: 2027–28
- version: `20270AB17899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB178

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 179 — Budget Act of 2027.
- leginfoId: `202720280AB179` · suggested id: `ab179` · session: 2027–28
- version: `20270AB17999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB179

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 180 — Budget Act of 2027.
- leginfoId: `202720280AB180` · suggested id: `ab180` · session: 2027–28
- version: `20270AB18099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB180

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 181 — Budget Act of 2027.
- leginfoId: `202720280AB181` · suggested id: `ab181` · session: 2027–28
- version: `20270AB18199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB181

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 182 — Budget Act of 2027.
- leginfoId: `202720280AB182` · suggested id: `ab182` · session: 2027–28
- version: `20270AB18299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB182

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 183 — Budget Act of 2027.
- leginfoId: `202720280AB183` · suggested id: `ab183` · session: 2027–28
- version: `20270AB18399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB183

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 184 — Budget Act of 2027.
- leginfoId: `202720280AB184` · suggested id: `ab184` · session: 2027–28
- version: `20270AB18499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB184

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 185 — Budget Act of 2027.
- leginfoId: `202720280AB185` · suggested id: `ab185` · session: 2027–28
- version: `20270AB18599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB185

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 186 — Budget Act of 2027.
- leginfoId: `202720280AB186` · suggested id: `ab186` · session: 2027–28
- version: `20270AB18699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB186

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 187 — Budget Act of 2027.
- leginfoId: `202720280AB187` · suggested id: `ab187` · session: 2027–28
- version: `20270AB18799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB187

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 188 — Budget Act of 2027.
- leginfoId: `202720280AB188` · suggested id: `ab188` · session: 2027–28
- version: `20270AB18899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB188

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 189 — Budget Act of 2027.
- leginfoId: `202720280AB189` · suggested id: `ab189` · session: 2027–28
- version: `20270AB18999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB189

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 190 — Budget Act of 2027.
- leginfoId: `202720280AB190` · suggested id: `ab190` · session: 2027–28
- version: `20270AB19099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB190

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 191 — Budget Act of 2027.
- leginfoId: `202720280AB191` · suggested id: `ab191` · session: 2027–28
- version: `20270AB19199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB191

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 192 — Budget Act of 2027.
- leginfoId: `202720280AB192` · suggested id: `ab192` · session: 2027–28
- version: `20270AB19299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB192

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 193 — Budget Act of 2027.
- leginfoId: `202720280AB193` · suggested id: `ab193` · session: 2027–28
- version: `20270AB19399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB193

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 194 — Budget Act of 2027.
- leginfoId: `202720280AB194` · suggested id: `ab194` · session: 2027–28
- version: `20270AB19499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB194

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 195 — Budget Act of 2027.
- leginfoId: `202720280AB195` · suggested id: `ab195` · session: 2027–28
- version: `20270AB19599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB195

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 196 — Budget Act of 2027.
- leginfoId: `202720280AB196` · suggested id: `ab196` · session: 2027–28
- version: `20270AB19699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB196

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 197 — Budget Act of 2027.
- leginfoId: `202720280AB197` · suggested id: `ab197` · session: 2027–28
- version: `20270AB19799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB197

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 198 — Budget Act of 2027.
- leginfoId: `202720280AB198` · suggested id: `ab198` · session: 2027–28
- version: `20270AB19899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB198

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 199 — Budget Act of 2027.
- leginfoId: `202720280AB199` · suggested id: `ab199` · session: 2027–28
- version: `20270AB19999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB199

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 200 — Budget Act of 2027.
- leginfoId: `202720280AB200` · suggested id: `ab200` · session: 2027–28
- version: `20270AB20099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB200

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 201 — Budget Act of 2027.
- leginfoId: `202720280AB201` · suggested id: `ab201` · session: 2027–28
- version: `20270AB20199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB201

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 202 — Budget Act of 2027.
- leginfoId: `202720280AB202` · suggested id: `ab202` · session: 2027–28
- version: `20270AB20299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB202

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 203 — Budget Act of 2027.
- leginfoId: `202720280AB203` · suggested id: `ab203` · session: 2027–28
- version: `20270AB20399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB203

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 204 — Budget Act of 2027.
- leginfoId: `202720280AB204` · suggested id: `ab204` · session: 2027–28
- version: `20270AB20499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB204

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 205 — Budget Act of 2027.
- leginfoId: `202720280AB205` · suggested id: `ab205` · session: 2027–28
- version: `20270AB20599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB205

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 206 — Budget Act of 2027.
- leginfoId: `202720280AB206` · suggested id: `ab206` · session: 2027–28
- version: `20270AB20699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB206

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 207 — Budget Act of 2027.
- leginfoId: `202720280AB207` · suggested id: `ab207` · session: 2027–28
- version: `20270AB20799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB207

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 208 — Budget Act of 2027.
- leginfoId: `202720280AB208` · suggested id: `ab208` · session: 2027–28
- version: `20270AB20899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB208

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 209 — Budget Act of 2027.
- leginfoId: `202720280AB209` · suggested id: `ab209` · session: 2027–28
- version: `20270AB20999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB209

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 210 — Budget Act of 2027.
- leginfoId: `202720280AB210` · suggested id: `ab210` · session: 2027–28
- version: `20270AB21099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB210

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 211 — Budget Act of 2027.
- leginfoId: `202720280AB211` · suggested id: `ab211` · session: 2027–28
- version: `20270AB21199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB211

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 212 — Budget Act of 2027.
- leginfoId: `202720280AB212` · suggested id: `ab212` · session: 2027–28
- version: `20270AB21299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB212

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 213 — Budget Act of 2027.
- leginfoId: `202720280AB213` · suggested id: `ab213` · session: 2027–28
- version: `20270AB21399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB213

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 214 — Budget Act of 2027.
- leginfoId: `202720280AB214` · suggested id: `ab214` · session: 2027–28
- version: `20270AB21499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB214

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 215 — Budget Act of 2027.
- leginfoId: `202720280AB215` · suggested id: `ab215` · session: 2027–28
- version: `20270AB21599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB215

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 216 — Budget Act of 2027.
- leginfoId: `202720280AB216` · suggested id: `ab216` · session: 2027–28
- version: `20270AB21699INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB216

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 217 — Budget Act of 2027.
- leginfoId: `202720280AB217` · suggested id: `ab217` · session: 2027–28
- version: `20270AB21799INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB217

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 218 — Budget Act of 2027.
- leginfoId: `202720280AB218` · suggested id: `ab218` · session: 2027–28
- version: `20270AB21899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB218

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 219 — Budget Act of 2027.
- leginfoId: `202720280AB219` · suggested id: `ab219` · session: 2027–28
- version: `20270AB21999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB219

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 220 — Budget Act of 2027.
- leginfoId: `202720280AB220` · suggested id: `ab220` · session: 2027–28
- version: `20270AB22099INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB220

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 221 — Budget Act of 2027.
- leginfoId: `202720280AB221` · suggested id: `ab221` · session: 2027–28
- version: `20270AB22199INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB221

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 222 — Budget Act of 2027.
- leginfoId: `202720280AB222` · suggested id: `ab222` · session: 2027–28
- version: `20270AB22299INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB222

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 223 — Budget Act of 2027.
- leginfoId: `202720280AB223` · suggested id: `ab223` · session: 2027–28
- version: `20270AB22399INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB223

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 224 — Budget Act of 2027.
- leginfoId: `202720280AB224` · suggested id: `ab224` · session: 2027–28
- version: `20270AB22499INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB224

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 225 — Budget Act of 2027.
- leginfoId: `202720280AB225` · suggested id: `ab225` · session: 2027–28
- version: `20270AB22599INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB225

> This bill would express the intent of the Legislature to enact statutory changes relating to the Budget Act of 2027.

### AB 226 — Local government finance: property tax revenue allocations: vehicle license fee adjustments.
- leginfoId: `202720280AB226` · suggested id: `ab226` · session: 2027–28
- version: `20270AB22699INT`
- lead author: Asm. Ransom
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB226

> Existing property tax law requires the county auditor, in each fiscal year, to allocate property tax revenue to local jurisdictions in accordance with specified formulas and procedures, and generally provides that each jurisdiction be allocated an amount equal to the total of the amount of revenue allocated to that jurisdiction in the prior fiscal year, subject to certain modifications, and that jurisdiction’s portion of the annual tax increment, as defined.Existing property tax law also requires that, for purposes of determining property tax revenue allocations in each county for the 1992–93 and 1993–94 fiscal years, the amounts of property tax revenue deemed allocated in the prior fiscal year to the county, cities, and special districts be reduced in accordance with certain formulas. It requires that the revenues not allocated to the county, cities, and special districts as a result of these reductions be transferred to the Educational Revenue Augmentation Fund in that county for allocation to school districts, community college districts, and the county office of education.Beginning with the 2004–05 fiscal year and for each fiscal year thereafter, existing property tax law requires that each city, county, and city and county receive additional property tax revenues in the form of a vehicle license fee adjustment amount, as defined, from a Vehicle License Fee Property Tax Compensation Fund that exists in each county treasury. Existing law requires that these additional allocations be funded from ad valorem property tax revenues otherwise required to be allocated to educational entities. Existing property tax law, for the 2006–07 fiscal year, and for each fiscal year thereafter, requires the vehicle license fee adjustment amount to be the sum of the vehicle license fee adjustment amount for the prior fiscal year, if specified provisions did not apply, and the product of the amount as so described and the percentage change from the prior fiscal year in the gross taxable valuation within the jurisdiction of the entity. Existing law establishes a separate vehicle license fee adjustment amount for a city that was incorporated after January 1, 2004, and on or before January 1, 2012.This bill would establish a separate vehicle license fee adjustment amount for a city that was incorporated on or after January 1, 2024, and before January 1, 2025.By imposing additional duties upon local tax officials with respect to the allocation of ad valorem property tax revenues, this bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that, if the Commission on State Mandates determines that the bill contains costs mandated by the state, reimbursement for those costs shall be made pursuant to the statutory provisions noted above.

### AB 227 — Residential property insurance disclosure: flood insurance.
- leginfoId: `202720280AB227` · suggested id: `ab227` · session: 2027–28
- version: `20270AB22799INT`
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB227

> Existing law prohibits issuing a residential property insurance policy unless the named insured is provided with a copy of the California Residential Property Insurance Disclosure form and a copy of the California Residential Property Insurance Bill of Rights, which contains specified information a consumer is entitled to receive regarding residential property insurance from their insurance company, including an offer of coverage and premium quote for earthquake coverage, if eligible.This bill would require the Bill of Rights to include information on flood insurance.

### AB 228 — Family law: change in law.
- leginfoId: `202720280AB228` · suggested id: `ab228` · session: 2027–28
- version: `20270AB22899INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB228

> Existing law specifies the applicable law for matters governed by the Family Code when there has been a change in law and generally requires that the new law applies on its operative date to all matters governed by the new law. Existing law further specifies that the law in effect at the time a document or paper is filed governs the contents, execution, and notice of the document or paper, but that proceedings concerning the document or paper that occur after a change in law are governed by the new law, and that the validity of an order or an action on an order is governed by the law in effect at the time the order is made or the action on the order is taken, not by any new law enacted.This bill would make technical, nonsubstantive changes to those provisions.

### AB 229 — Pupils: use of smartphones.
- leginfoId: `202720280AB229` · suggested id: `ab229` · session: 2027–28
- version: `20270AB22999INT`
- lead author: Asm. Lowenthal
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB229

> Existing law requires the governing board of a school district, a county board of education, and the governing body of a charter school to, by July 1, 2026, develop and adopt a policy to limit or prohibit the use by its pupils of smartphones while the pupils are at a schoolsite or while the pupils are under the supervision and control of an employee or employees of that school district, county office of education, or charter school. Existing law, however, specifies circumstances in which a pupil may not be prohibited from possessing or using a smartphone.This bill would state the intent of the Legislature to enact subsequent legislation to impose a bell-to-bell restriction on pupils’ use of smartphones during the schoolday.

### AB 230 — Water rights: permits: extensions: requirements.
- leginfoId: `202720280AB230` · suggested id: `ab230` · session: 2027–28
- version: `20270AB23099INT`
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB230

> Existing law requires the State Water Resources Control Board to administer a water rights program pursuant to which the board grants and revokes permits and licenses to appropriate water. Existing law requires construction work for a project that will put appropriated water to beneficial use to be commenced within the time specified in the permit, not less than 60 days from the date of the permit, to be prosecuted with due diligence, and to be completed within the time period specified in the water right permit. Existing law authorizes the board to extend the deadline specified in the permit to commence or complete construction work and to put appropriated water to beneficial use for good cause shown. Existing state regulations adopted by the board implement these provisions.The Department of Water Resources operates the State Water Resources Development System, commonly referred to as the State Water Project.This bill would delete the requirement that construction work for a project be commenced not less than 60 days from the date of the permit. The bill would define “due diligence” for purposes of these provisions to mean a level of care a reasonable person would take to pursue projects and beneficial use and would require the board to extend a permit deadline upon a determination of due diligence. The bill would require a petition for extension of time to meet specified requirements and would provide that a petition for extension of time is not a petition for change. The bill would impose requirements on the board’s approval of a petition for extension of time, including deeming a petition approved for which the board has not made a determination within one year of notice, and would provide that an approval is not a project for purposes of the California Environmental Quality Act. The bill would require, if a petition for extension of time has been submitted before the board has commenced a proceeding on a proposed revocation, the board to issue an order on the petition before revoking the permit and would make related changes.The bill would extend all petitions for extension of time filed with the board on or before December 15, 2026, to the date requested in the petition, but no later than December 31, 2047. The bill would require the time periods for the application of water for beneficial use and for the completion of construction work for specific water right permits held by the department for the operation of the State Water Project to be December 31, 2047.The bill would require the board to revoke a specified state regulation establishing causes for permit extensions of time and to review and repeal or revise other related state regulations as necessary.

### AB 231 — Permanent amusement rides: safety inspections.
- leginfoId: `202720280AB231` · suggested id: `ab231` · session: 2027–28
- version: `20270AB23199INT`
- lead author: Asm. Ortega
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB231

> Existing law establishes the Permanent Amusement Ride Safety Inspection Program, a state system for the inspection of permanent amusement rides administered by the Division of Occupational Safety and Health within the Department of Industrial Relations.This bill would declare the intent of the Legislature to subsequently amend this bill to include provisions that would amend the Permanent Amusement Ride Safety Inspection Program to increase safety measures for riders and inspections of permanent amusement rides.

### AB 232 — Hate crimes.
- leginfoId: `202720280AB232` · suggested id: `ab232` · session: 2027–28
- version: `20270AB23299INT`
- lead author: Asm. Nguyen
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB232

> Existing law defines “hate crime” as a criminal act committed, in whole or in part, because of actual or perceived characteristics of the victim, including, among other things, race, religion, disability, and sexual orientation. Existing law defines, “in whole or in part because of” as meaning that the bias motivation must be a cause in fact of the offense and requires that the prohibited bias be a substantial factor when multiple concurrent motives exist. Under existing law, evidence of a person’s character, such as opinion or specific instances of conduct, is generally not admissible to prove a defendant’s conduct on a particular occasion, with specified exceptions. This bill would define “bias motivation” for this purpose as a preexisting negative attitude toward actual or perceived characteristics, including discriminatory selection, as defined. The bill would provide examples of acts that would demonstrate bias motivation, including posts on social media or other media, shortly before or after the crime, that blame the group that shares the victim’s actual or perceived characteristic for a societal problem, including, but not limited to, causing illness, crime, or economic harm. The bill would prohibit the exclusion of other forms of creative expression, as specified, if used to prove a prohibited motivation under these provisions. The bill would change the definition of “in whole or in part because of” to remove the requirement that the prohibited bias be a substantial factor in bringing about the particular result when multiple concurrent motives exist. By changing the definition of a crime by removing the requirement that the prohibited biases be a substantial factor in certain circumstances, the bill would impose a state-mandated local program.The bill would also authorize, in a criminal action against a defendant accused of a hate offense, the introduction of the defendant’s commission of another hate offense or other offense perpetrated against a victim with the same actual or perceived characteristic as the victim in the current criminal action, except as specified.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that no reimbursement is required by this act for a specified reason.

### AB 233 — Juveniles: transfer to court of criminal jurisdiction.
- leginfoId: `202720280AB233` · suggested id: `ab233` · session: 2027–28
- version: `20270AB23399INT`
- lead author: Asm. Nguyen
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB233

> Existing law, as amended by the Public Safety and Rehabilitation Act of 2016, enacted by Proposition 57 at the November 8, 2016, statewide general election, authorizes the district attorney or other prosecuting officer to make a motion to transfer a minor from juvenile court to a court of criminal jurisdiction in a case in which a minor is alleged to have committed a felony when the minor was 16 years of age or older, or in a case in which a specified serious offense is alleged to have been committed by a minor when the minor was 14 or 15 years of age, but the minor either was not apprehended prior to the end of juvenile court jurisdiction and jeopardy has not yet attached, or was previously convicted in a court of criminal jurisdiction and is now subject to resentencing in juvenile court pursuant to specified law. Under existing law, in order to find that the minor should be transferred to a court of criminal jurisdiction, the court is required to find by clear and convincing evidence that the minor is not amenable to rehabilitation while under the jurisdiction of the juvenile court. This bill would instead require that the court find by a preponderance of the evidence that the minor is not amenable to rehabilitation while under the jurisdiction of the juvenile court.

### AB 234 — GO-Biz: California Nuclear Energy Task Force.
- leginfoId: `202720280AB234` · suggested id: `ab234` · session: 2027–28
- version: `20270AB23499INT`
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB234

> Existing law establishes the Governor’s Office of Business and Economic Development (GO-Biz) to serve the Governor as the lead entity for economic strategy and the marketing of California on issues relating to business development, private sector investment, and economic growth. Existing law authorizes GO-Biz to make recommendations to the Governor and the Legislature on new state policies and to provide data, information, and assistance, as specified.Existing law requires the Energy Commission, on or before January 1, 2028, to prepare a comprehensive assessment of the potential role for advanced nuclear technologies in California. Existing law also requires the Energy Commission to develop a strategic plan for the development of fusion energy in California, as specified, and submit that plan to the Legislature by December 31, 2029.This bill would enact the California Nuclear Energy Task Force Act, which would establish the California Nuclear Energy Task Force within GO-Biz, comprised of 18 voting members and 2 nonvoting members, as specified, and would set forth its powers and duties, including preparing and maintaining an inventory of the nuclear energy industry in California and conducting an economic scenario analysis, as specified.This bill would require the task force to submit various reports to the Governor and the Legislature at specified deadlines and intervals. The bill would also require the Director of GO-Biz to designate an employee of GO-Biz to serve as nuclear energy industry liaison. The bill would established the California Nuclear Energy Task Force Fund, to be administered by GO-Biz, for the purposes of its provisions, would authorize GO-Biz to apply for and accept federal funds, and to accept grants and contributions from other public or private sources, for deposit within that fund. The bill would make implementation of its provisions contingent upon appropriation by the Legislature, as specified.The bill would repeal its provisions on January 1, 2033.

### AB 235 — Firearms: retail sales.
- leginfoId: `202720280AB235` · suggested id: `ab235` · session: 2027–28
- version: `20270AB23599INT`
- lead author: Asm. Hart
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB235

> Existing law authorizes the licensing authority of a city, county, or city and county to issue licenses to sell firearms at retail if certain criteria are met, and generally regulates the sale, lease, or transfer of firearms by persons so licensed. Existing law requires the Department of Justice to conduct inspections of certain firearm dealers every 3 years. Existing law defines “dealer,” “licensee,” or “person licensed” as a person who meets specified criteria.This bill would prohibit a dealer from establishing or operating a location to sell firearms within 1,000 feet of a daycare center or school building, but would authorize a city, county, or city and county to adopt an ordinance establishing a greater minimum distance. The bill would make these provisions inapplicable to locations established to sell firearms at retail prior to January 1, 2028, or locations established to sell firearms at retail on or after January 1, 2028, that, at the time they were established, were in compliance with these provisions.

### AB 237 — Data centers.
- leginfoId: `202720280AB237` · suggested id: `ab237` · session: 2027–28
- version: `20270AB23799INT`
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB237

> Existing law requires the State Energy Resources Conservation and Development Commission to establish a process for the owner or operator of a data center, as defined, to submit specified information to the commission, including, among other information, the data center’s location and size, the data center’s power usage effectiveness, as defined, and the quantity of fuel consumed by onsite generators or other fuel-based energy systems, as specified.This bill would state the intent of the Legislature to enact subsequent legislation to require regulatory and planning agencies operating in all 58 California counties to oversee the development and construction of data centers in California.

### AB 238 — Public corruption.
- leginfoId: `202720280AB238` · suggested id: `ab238` · session: 2027–28
- version: `20270AB23899INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB238

> Existing law makes it a crime for an executive or ministerial officer, employee, or appointee of the State of California, a county or city therein, or a political subdivision thereof, to seek or receive a bribe in exchange for influence over their official action.This bill would state the intent of the Legislature to enact legislation to strengthen anticorruption laws to cover unlawful conduct involving federal officials.

### AB 239 — Public officials: stock trading.
- leginfoId: `202720280AB239` · suggested id: `ab239` · session: 2027–28
- version: `20270AB23999INT`
- lead author: Asm. Gabriel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB239

> Existing law establishes various prohibitions on the actions of public officials, including that a public official shall not make, participate in, or attempt to influence a governmental decision in which the official knows or has reason to know the official has a financial interest.This bill would declare the intent of the Legislature to enact legislation to regulate the trading of stocks by public officials in order to prevent conflicts of interest and strengthen public trust in state government.

### AB 61 — Mobilehome parks.
- leginfoId: `202720280AB61` · suggested id: `ab61` · session: 2027–28
- version: `20270AB6199INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB61

> Existing law, the Mobilehome Parks Act, authorizes a person to file an application with the governing body of a city, city and county, or county for a conditional use permit for a manufactured home, mobilehome, or park and requires the governing body, or the planning commission if designated by the governing body, to hold a public hearing on the application, as prescribed.This bill would make nonsubstantive changes to those provisions.

### AB 62 — Income taxes.
- leginfoId: `202720280AB62` · suggested id: `ab62` · session: 2027–28
- version: `20270AB6299INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB62

> The Personal Income Tax Law imposes taxes on taxable income, as provided. This bill would state that it is the intent of the Legislature to enact legislation that would eliminate state income tax on the first $100,000 of income and eliminate income taxes on tips and overtime.

### AB 64 — Skilled nursing facilities.
- leginfoId: `202720280AB64` · suggested id: `ab64` · session: 2027–28
- version: `20270AB6499INT`
- lead author: Asm. Blanca Pacheco
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB64

> Existing law requires the State Department of Health Care Services to assess a uniform quality assurance fee on skilled nursing facilities, with certain exceptions, in accordance with a prescribed formula based on the determination of the projected net revenues of skilled nursing facilities. Existing law defines various terms for that purpose.This bill would make technical, nonsubstantive changes to that provision.

### AB 65 — Crimes: early release.
- leginfoId: `202720280AB65` · suggested id: `ab65` · session: 2027–28
- version: `20270AB6599INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB65

> The California Constitution, as amended by Proposition 57 at the November 8, 2016, statewide general election, makes a person sentenced to state prison for a conviction of a nonviolent felony offense eligible for parole consideration after completing the full term for their primary offense, as defined.Existing law provides for the civil commitment of a person who a court determines to be a sexually violent predator. Existing law establishes a procedure by which a person committed as a sexually violent predator may petition for conditional release and requires the court, if it makes a specified determination, to place the person on conditional release. Existing law generally requires that a person released on conditional release pursuant to these provisions be placed in the person’s county of domicile prior to their incarceration unless extraordinary circumstances exist requiring placement outside the county, as specified. This bill would state the intent of the Legislature to enact legislation to prohibit the early release of inmates by proposing the repeal of certain provisions of Proposition 57, and prohibiting the placement of sexually violent predators in residential communities.

### AB 67 — Digital games: ordinary use.
- leginfoId: `202720280AB67` · suggested id: `ab67` · session: 2027–28
- version: `20270AB6799INT`
- lead author: Asm. Ward
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB67

> Existing law requires every videogame retailer to post a sign, within the retail establishment in a prominent area, providing information to consumers about a videogame rating system or notifying consumers that a rating system is available to aid in the selection of a game and to make available to consumers, upon request, information that explains the videogame rating system.Existing law, subject to certain exceptions, prohibits a seller of a digital good, including a digital application or game, from advertising or offering for sale a digital good to a purchaser with the terms “buy,” “purchase,” or any other term that a reasonable person would understand to confer an unrestricted ownership interest in the digital good, or alongside an option for a time-limited rental, unless the seller receives at the time of each transaction an affirmative acknowledgment from the purchaser, or the seller provides to the consumer before executing each transaction a clear and conspicuous statement, as specified. Existing law defines “digital application or game” to mean any application or game that a person accesses and manipulates using a specialized electronic gaming device, computer, mobile device, tablet, or other device with a display screen, including any add-ons or additional content for that application or game.This bill, with regard to digital games first available for purchase or rereleased for purchase on or after January 1, 2028, and subject to certain exceptions, would require a digital game operator to communicate specified information to purchasers and prospective purchasers of a digital game 60 days before the operator ceases to provide services necessary for the ordinary use of the game. The bill would, beginning on the date an operator ceases to provide services necessary for the ordinary use of the game, require the operator to provide the purchaser with, among other things, an alternate version of, a patch or update to, or a refund for, the game, as provided, and prohibit the operator from selling, leasing, or otherwise distributing a version of the game that cannot be used by a purchaser independent of services controlled by the operator. The bill would authorize the Attorney General or a district attorney to bring a civil action for a violation of these provisions.

### AB 68 — Sellers of travel.
- leginfoId: `202720280AB68` · suggested id: `ab68` · session: 2027–28
- version: `20270AB6899INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB68

> Existing law regulates sellers of travel, as defined, and requires their registration with the Attorney General. Existing law includes legislative findings and declarations with regard to the public welfare considerations that require the regulation of sellers of travel. This bill would make nonsubstantive changes to these findings and declarations.

### AB 69 — Housing developments: discretionary approval.
- leginfoId: `202720280AB69` · suggested id: `ab69` · session: 2027–28
- version: `20270AB6999INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB69

> Existing law, the Planning and Zoning Law, requires a local agency to consider ministerially certain proposed housing developments and parcel maps meeting specified requirements, as provided. That law also authorizes a local government to adopt an ordinance to zone any parcel for up to 10 units of residential density per parcel, under specified circumstances, and makes a housing development project within a specified distance of a transit-oriented development (TOD) stop, as defined, an allowed use as a transit-oriented housing development, as specified.Existing law, the California Environmental Quality Act (CEQA), requires a lead agency, as defined, to prepare, or cause to be prepared, and certify completion of an environmental impact report on a project that it proposes to carry out or approve that may have a significant effect on the environment or to adopt a negative declaration if it finds that the project will not have that effect. Existing law, for purposes of CEQA, prohibits the environmental impacts that are associated with increased building height alone from being considered significant impacts on the environment if a project meets specified conditions, as provided.This bill would express the intent of the Legislature to enact legislation that would repeal the above-described provisions, restoring local authority over housing and land-use decisions, as provided.

### AB 70 — Homelessness.
- leginfoId: `202720280AB70` · suggested id: `ab70` · session: 2027–28
- version: `20270AB7099INT`
- lead author: Asm. Caloza
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB70

> Existing law establishes the California Interagency Council on Homelessness and requires the council to, among other things, identify mainstream resources, benefits, and services that can be accessed to prevent and end homelessness in California and create a data system, known as the Homeless Data Integration System, to collect local data through Homeless Management Information Systems with the ultimate goal of matching data on homelessness to programs impacting homeless recipients of state programs.This bill would state the Legislature’s intent to enact legislation relating to resources and support for service providers that serve people experiencing homelessness.

### AB 71 — Wages.
- leginfoId: `202720280AB71` · suggested id: `ab71` · session: 2027–28
- version: `20270AB7199INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB71

> Existing law defines the terms “labor” and “wages” for purposes of provisions regarding the payment of wages to employees in various occupations.This bill would make nonsubstantive changes to those definitions.

### AB 72 — Personal Income Tax Law: exclusions: real property.
- leginfoId: `202720280AB72` · suggested id: `ab72` · session: 2027–28
- version: `20270AB7299INT`
- lead author: Asm. Lee
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB72

> The Personal Income Tax Law, in conformity with federal income tax law, generally defines “gross income” as income from whatever source derived, except as specifically excluded, and provides various exclusions from gross income.This bill, for taxable years beginning on or after January 1, 2028, and before January 1, 2033, would exclude from gross income gain received by a qualified taxpayer, as defined, as a result of the sale or exchange of qualified real property, as defined. The bill would define “qualified taxpayer” to mean an individual who is 55 years of age or older on the date of the sale. The bill would define “qualified real property” to mean real property satisfying certain conditions, including the requirement that the property was used by the qualified taxpayer as their primary residence, as specified, and that the property is sold to a natural person.Existing law requires any bill authorizing a new tax expenditure to contain, among other things, specific goals that the tax expenditure will achieve, detailed performance indicators, and data collection requirements.This bill also would include additional information required for any bill authorizing a new tax expenditure.This bill would take effect immediately as a tax levy.

### AB 73 — Vehicles and fuel: taxes and fees.
- leginfoId: `202720280AB73` · suggested id: `ab73` · session: 2027–28
- version: `20270AB7399INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB73

> Existing law, the Motor Vehicle Fuel Tax Law, imposes a tax upon each gallon of motor vehicle fuel removed from a refinery or terminal rack in this state, entered into this state, or sold in this state, at a specified rate per gallon.Existing law regulates oil refineries, including the California Refinery and Chemical Plant Worker Safety Act of 1990 which requires among other things, every petroleum refinery employer to submit to the Division of Occupational Safety and Health a full schedule of planned turnarounds, as provided, and the Petroleum Industry Information Reporting Act of 1980 which requires refiners to report monthly to the State Energy Resources Conservation and Development Commission, for each of their refineries.Existing law requires a registration fee to be paid to the Department of Motor Vehicles for the registration of each vehicle or trailer coach of a type subject to registration under the Vehicle Code, except those vehicles that are expressly exempted from the payment of registration fees.This bill would state is the intent of the Legislature to enact legislation that would prohibit the imposition of a mileage tax on California drivers, suspend tax collection under the Motor Vehicle Fuel Tax Law and modify the allocation of those tax revenues, reduce personal vehicle registration fees, and ease regulations on oil refineries under certain conditions.

### AB 75 — Information technology: state agencies: modernization and efficiency.
- leginfoId: `202720280AB75` · suggested id: `ab75` · session: 2027–28
- version: `20270AB7599INT`
- lead author: Asm. Caloza
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB75

> Existing law establishes the Department of Technology and sets forth its powers and duties relating to the approval and oversight of information technology projects, including, but not limited to, establishing and maintaining a framework of policies, procedures, and requirements for the initiation, approval, implementation, management, oversight, and continuation of information technology projects. Existing law makes the Director of Technology the State Chief Information Officer and prescribes the director’s duties, which include, but are not limited to, establishing performance management and improvement processes to ensure that state information technology systems and services are efficient and effective.This bill would declare the intent of the Legislature to enact legislation relating to the modernization and efficiency of information technology across state agencies.

### AB 76 — Electricity.
- leginfoId: `202720280AB76` · suggested id: `ab76` · session: 2027–28
- version: `20270AB7699INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB76

> The Public Utilities Act vests the Public Utilities Commission with regulatory authority over public utilities, including electrical corporations. The act defines “electrical corporation” to include every corporation or person owning, controlling, operating, or managing an electric plant, as defined, for compensation within this state, except as specified.This bill would make nonsubstantive changes to the definition of “electrical corporation.”

### AB 77 — Elections: ballot measures: ballot titles. 
- leginfoId: `202720280AB77` · suggested id: `ab77` · session: 2027–28
- version: `20270AB7799INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB77

> Existing law establishes procedures and requirements for the preparation of ballot titles for statewide and local ballot measures. For statewide ballot measures, the ballot title is prepared by the Attorney General. For local ballot measures, the ballot title is prepared by specified local officials. Existing law specifies additional requirements for the form and content of the ballot title that appears on the ballot provided to voters.This bill states the intent of the Legislature to enact legislation that would 1) transfer responsibility for writing ballot titles from elected officials to the nonpartisan Legislative Analyst’s Office; 2) establish an independent review process for ballot titles that involves a retired judge selected at random and representatives from both major political parties; 3) require ballot titles for local ballot measures to be accurate and not argumentative; and 4) require any ballot measure that proposes a tax increase to begin with the words “TAX INCREASE.”

### AB 78 — Surveillance pricing.
- leginfoId: `202720280AB78` · suggested id: `ab78` · session: 2027–28
- version: `20270AB7899INT`
- lead author: Asm. Ward
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB78

> Existing law, the California Consumer Privacy Act of 2018 (CCPA), grants a consumer various rights with respect to personal information that is collected or sold by a business, as defined, including the right to direct a business that sells or shares personal information about the consumer to third parties not to sell or share the consumer’s personal information, as specified. Existing law, the California Privacy Rights Act of 2020, approved by the voters as Proposition 24 at the November 3, 2020, statewide general election, amended, added to, and reenacted the CCPA and established the California Privacy Protection Agency and vested the agency with full administrative power, authority, and jurisdiction to enforce those provisions.Existing law requires a retail grocery store or grocery department within a general retail merchandise store that uses a point-of-sale system to have a clearly readable price indicated on 85% of the total number of packaged consumer commodities offered for sale, subject to specified exemptions.This bill would state the intent of the Legislature to pass legislation to prohibit surveillance pricing and would make related findings and declarations.

### AB 80 — Political Reform Act of 1974: conflicts of interest.
- leginfoId: `202720280AB80` · suggested id: `ab80` · session: 2027–28
- version: `20270AB8099INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB80

> The Political Reform Act of 1974 generally prohibits a public official at any level of state or local government from making, participating in making, or in any way attempting to use the public official’s official position to influence a governmental decision in which the official knows or has reason to know the official has a financial interest. The act specifies additional procedures and requirements that implement this prohibition. This bill states the intent of the Legislature to enact legislation that would 1) prohibit conflicts of interest, financial dealings, and special privileges for elected officials, while strengthening government transparency, and 2) prevent elected officials from personally benefiting from their positions through activities such as trading stocks and participating in prediction markets.

### AB 81 — Civil law.
- leginfoId: `202720280AB81` · suggested id: `ab81` · session: 2027–28
- version: `20270AB8199INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB81

> Existing law, the Automobile Sales Finance Act, regulates the sale or bailment of an automobile between a buyer and seller under a conditional sales contract, as defined. Existing law requires that the conditional sales contract be signed by the buyer or the buyer’s authorized representative. This bill would make a nonsubstantive change to that provision.

### AB 84 — Elections: ballots.
- leginfoId: `202720280AB84` · suggested id: `ab84` · session: 2027–28
- version: `20270AB8499INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB84

> Existing law requires county elections officials to provide vote by mail voters with facsimile ballots in their requested language, upon request, if the voter lives in a precinct that requires a facsimile copy of the ballot in that language. County elections officials must also provide instructions on how to request facsimile copies of ballots in the county voter information guide and on the county elections internet website, and must prepare the requested facsimile copies no later than 10 days prior to election day.This bill would make nonsubstantive changes to this provision.

### AB 85 — Motor vehicle fuel.
- leginfoId: `202720280AB85` · suggested id: `ab85` · session: 2027–28
- version: `20270AB8599INT`
- lead author: Asm. Ransom
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB85

> Existing law requires the State Air Resources Board to adopt and implement motor vehicle fuel specifications for the control of air contaminants and sources of air pollution. Existing law prohibits the state board from adopting any regulation that establishes a specification for motor vehicle fuel unless that regulation, and a multimedia evaluation conducted by affected agencies and coordinated by the state board, are reviewed by the California Environmental Policy Council.This bill would state the intent of the Legislature to enact subsequent legislation that expands and expedites the ability to access more affordable motor vehicle fuel options, particularly lower-emission options like E85 fuel.

### AB 87 — Financial institutions.
- leginfoId: `202720280AB87` · suggested id: `ab87` · session: 2027–28
- version: `20270AB8799INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB87

> Existing law, the Financial Code, provides for the licensure and regulation of various types of financial institutions.This bill would make nonsubstantive changes to the provision that names that law.

### AB 88 — Crimes: corruption.
- leginfoId: `202720280AB88` · suggested id: `ab88` · session: 2027–28
- version: `20270AB8899INT`
- lead author: Asm. Krell
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB88

> Existing law makes it a misdemeanor to, by force or threat of force, willfully injure, intimidate, interfere with, oppress, or threaten another person in the free exercise or enjoyment of a right or privilege secured by the Constitution or laws of this state or by the Constitution or laws of the United States, in whole or in part, because of one or more of specified actual or perceived characteristics of the victim, including disability, gender, religion, race, or sexual orientation.This bill would make it a crime for an elected or appointed official, under color of authority, to retaliate or exert political retribution, as defined, against a person for exercising a constitutionally protected right. The bill would make a violation of this crime punishable by forfeiture of office. The bill would specify that these provisions do not apply to the hiring or personnel decisions of elected or appointed officials that are relative to an employee or prospective employee of that elected or appointed official. By creating a new crime, the bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that no reimbursement is required by this act for a specified reason.

### AB 89 — Earthquake insurance.
- leginfoId: `202720280AB89` · suggested id: `ab89` · session: 2027–28
- version: `20270AB8999INT`
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB89

> Existing law requires an insurer to offer the named insured coverage for loss or damage caused by the peril of earthquake on the issuance, delivery, or initial renewal of a policy of residential property insurance, and specifies that the earthquake coverage may be provided in the policy of residential property insurance itself. If the offer of earthquake coverage is not accepted, existing law requires the insurer or any affiliated insurer to, on an every other year basis, offer earthquake coverage in connection with any continuation, renewal, or reinstatement of the policy following a lapse, or with respect to any other policy that extends, changes, supersedes, or replaces the policy of residential property insurance.If the offer of earthquake coverage is not accepted, this bill would require the insurer or any affiliated insurer to instead annually offer the named insured earthquake coverage, as described above.

### AB 90 — Gold and silver mining: fees.
- leginfoId: `202720280AB90` · suggested id: `ab90` · session: 2027–28
- version: `20270AB9099INT`
- lead author: Asm. Aguiar-Curry
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB90

> Existing law requires the owner or operator of a mining operation within the state to, among other things, annually report specified information to the Supervisor of Mine Reclamation. Existing law requires the State Mining and Geology Board to collect $5 per ounce of gold and $0.10 per ounce of silver mined within the state, to be deposited into the Abandoned Mine Reclamation and Minerals Fund Subaccount in the Mine Reclamation Account to be expended, upon appropriation by the Legislature, for specified purposes regarding abandoned mines and historic abandoned mines and lands they impact.This bill would increase the fees collected for gold to $50 per ounce and $1 per ounce of silver. The bill would require the gold and silver fees to be adjusted upward, as provided. By increasing the amount of fees on gold and silver mined in the state, the bill would impose a tax.This bill would include a change in state statute that would result in a taxpayer paying a higher tax within the meaning of Section 3 of Article XIIIA of the California Constitution, and thus would require for passage the approval of 23 of the membership of each house of the Legislature.This bill would take effect immediately as a tax levy.

### AB 92 — Special education: services.
- leginfoId: `202720280AB92` · suggested id: `ab92` · session: 2027–28
- version: `20270AB9299INT`
- lead author: Asm. Caloza
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB92

> Existing law sets forth a method for providing special education and related services to individuals with exceptional needs, as defined.This bill would state the intent of the Legislature to enact subsequent legislation relating to eligibility for, and continuity of, special education services.

### AB 93 — Natural gas: appliances.
- leginfoId: `202720280AB93` · suggested id: `ab93` · session: 2027–28
- version: `20270AB9399INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB93

> Existing law requires the State Energy Resources Conservation and Development Commission to prescribe, by regulation, standards for minimum levels of operating efficiency, and authorizes the commission to prescribe other cost-effective measures, including incentive programs, fleet averaging, energy and water consumption labeling not preempted by federal labeling law, and consumer education programs, to promote the use of energy- and water-efficient appliances. Existing law prohibits a new appliance from being sold, rented, imported, distributed, or leased, or offered for sale, rental, importation, distribution, or lease, in the state, unless it is certified by the manufacturer of the appliance to be in compliance with those standards or other cost-effective measures.This bill would state the intent of the Legislature to enact subsequent legislation to prohibit state agencies from banning natural gas appliances and to require any future product bans imposed by state agencies to receive annual approval from both houses of the Legislature.

### AB 94 — Navigation rules.
- leginfoId: `202720280AB94` · suggested id: `ab94` · session: 2027–28
- version: `20270AB9499INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB94

> Existing law prescribes rules for navigating steam and sailing vessels through navigable waters of the state. Existing law provides that these provisions, in so far as they are not in conflict with the admiralty and maritime jurisdiction and laws of the United States, apply to navigation on the navigable waters of the United States and to navigation on the navigable waters of this state.This bill would make nonsubstantive changes to that provision.

### AB 95 — Homelessness services.
- leginfoId: `202720280AB95` · suggested id: `ab95` · session: 2027–28
- version: `20270AB9599INT`
- lead author: Asm. Caloza
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB95

> Existing law requires the Governor to create the Interagency Council on Homelessness to, among other things, identify mainstream resources, benefits, and services that can be accessed to prevent and end homelessness in California, to make policy and procedural recommendations to legislators and other governmental entities, and to serve as a statewide facilitator, coordinator, and policy development resource on ending homelessness in California.This bill would state the intent of the Legislature to enact legislation to improve the accessibility and delivery of homelessness services.

### AB 96 — Distressed Hospital Loan Program.
- leginfoId: `202720280AB96` · suggested id: `ab96` · session: 2027–28
- version: `20270AB9699INT`
- lead author: Asm. Bonta
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB96

> Existing law requires the Department of Health Care Access and Information to administer the Distressed Hospital Loan Program, until January 1, 2032 , which provides loans to not-for-profit hospitals and public hospitals in significant financial distress or to governmental entities representing a closed hospital to prevent the closure of, or facilitate the reopening of, those hospitals. Existing law requires the department, in consultation with the California Health Facilities Financing Authority, and upon approval of the Department of Finance, to develop an application and approval process for loan forgiveness or modification of the terms of the loan. Existing law requires the department to provide loan forgiveness or modification of loan terms to an applicant based upon criteria determined by the department and subject to the approval of the department and the authority. Existing law also requires the department to establish the terms and conditions associated with accepting loan forgiveness or modification of loan terms, subject to approval of the Department of Finance.Existing law requires the department, before any action on a request for forgiveness or modification of any loan that would result in the extension of the payback period by more than one year, and again not later than 60 days after final approval or denial of the forgiveness or modification, to submit to the Joint Legislative Budget Committee and relevant policy and fiscal committees of the Legislature notice of the request and the subsequent action, including a summary of the request and reason for the denial, approval, or modification. Existing law requires a hospital, unless the hospital received loan forgiveness or modification of the loan, to begin making monthly repayments of the loan after the first 18 months and to discharge the loan within 72 months of the date of the loan.This bill would require a hospital, unless loan forgiveness applies, to discharge the loan within 72 months from the date of their first payment. The bill would authorize a hospital loan recipient that has experienced continued financial distress to apply to the department for loan forgiveness for the 48-month period immediately succeeding the date of the department’s approval of the application. The bill would require the hospital loan recipient to satisfy at least one criteria to qualify for loan forgiveness, including, among others, a specified debt service coverage ratio. The bill would authorize a hospital loan recipient seeking loan forgiveness for an additional period beyond the initial 48-month forgiveness period to reapply to the department for additional loan forgiveness if the recipient continues to experience financial distress. The bill would authorize a hospital loan recipient whose application for loan forgiveness is denied by the department to appeal that determination for reconsideration, as specified.This bill would authorize a hospital loan recipient that has been granted loan forgiveness and that sells or transfers the hospital facility to a new operator during the 48-month forgiveness period to retain the benefit of the approved 48-month loan forgiveness for the duration of that period, as specified. The bill would require a hospital loan recipient that has been granted loan forgiveness and that enters into an operating agreement with a third-party operator to provide written notice to the department, as specified. The bill would delete the provisions requiring the department to submit notice to the Joint Legislative Budget Committee and relevant policy and fiscal committees of the Legislature.

### AB 97 — Business.
- leginfoId: `202720280AB97` · suggested id: `ab97` · session: 2027–28
- version: `20270AB9799INT`
- lead author: Asm. Ahrens
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB97

> The Uniform Commercial Code governs, among other things, transactions in goods, negotiable instruments, letters of credit, and funds transfers, and contains provisions applicable to all transactions governed by the code.This bill would make a nonsubstantive change to those provisions.

### AB 99 — CalWORKs: housing.
- leginfoId: `202720280AB99` · suggested id: `ab99` · session: 2027–28
- version: `20270AB9999INT`
- lead author: Asm. Caloza
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB99

> Existing law establishes the California Work Opportunity and Responsibility to Kids (CalWORKs) program, under which, through a combination of federal, state, and county funds, each county provides cash assistance and other benefits to qualified low-income families. Existing law requires the State Department of Social Services to award funds to counties for the purpose of providing CalWORKs housing supports to CalWORKs recipients who are experiencing homelessness or at risk of homelessness and for whom housing instability would be a barrier to self-sufficiency or child well-being.This bill would state the intent of the Legislature to enact legislation relating to housing stability and homeless assistance for CalWORKs recipients.

### SB 40 — Connected consumer products.
- leginfoId: `202720280SB40` · suggested id: `sb40` · session: 2027–28
- version: `20270SB4099INT`
- lead author: Sen. Weber Pierson
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB40

> Existing law generally regulates businesses, including by requiring a manufacturer of a connected device, as defined, to equip the device with a reasonable security feature or features, as specified.This bill would state the intent of the Legislature to enact subsequent legislation relating to connected consumer products.

### SB 41 — Unemployment: federal unemployment account advances: repayment.
- leginfoId: `202720280SB41` · suggested id: `sb41` · session: 2027–28
- version: `20270SB4199INT`
- lead author: Sen. Choi
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB41

> Existing law authorizes the Director of Employment Development to apply for an advance to the Unemployment Fund and accept the responsibility for the repayment of the advance in accordance with the conditions specified in Title XII of the Social Security Act, as amended, to secure the advantages available under the provisions of that title. Existing federal law requires the federal government to make advances to the states from the federal unemployment account in the federal Unemployment Trust Fund and requires repayment of those advances, with interest, as specified. Existing federal law authorizes the governor of any state to request that funds be transferred from a state account to the federal unemployment account in repayment of part or all of the balance of advances, as specified.This bill would appropriate to the Employment Department the sum necessary for the purpose of fully repaying, on or before September 30, 2027, all outstanding advances made to the state from the federal unemployment account, as specified. The bill would provide that the Director of Finance may augment that sum, as necessary.This bill would require, within 30 days of completing the repayment, the Director of Finance to submit a report with certain information to the chairpersons of the fiscal committees of each house of the Legislature and the Chairperson of the Joint Legislative Budget Committee, and would require the Director of Employment Development to notify California employers of the completion of the repayment, as specified.This bill would declare that it is to take effect immediately as an urgency statute.

### SB 42 — Public Resources: data centers.
- leginfoId: `202720280SB42` · suggested id: `sb42` · session: 2027–28
- version: `20270SB4299INT`
- lead author: Sen. Padilla
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB42

> Existing law generally regulates the activities of state and local entities, including the procedures and requirements relating to certain actions they wish to take.This bill, the AI Data Center Community Empowerment Act, would prohibit a public agency, as defined, from assisting or cooperating with, whether by loan, grant, license, permit, easement, or otherwise, any agency of the federal government or private developer in the planning, construction, or operation of a data center on covered federal land, as defined, unless the local government that the federal land is geographically located within has satisfied certain specified requirements. These requirements would include, among other things, making findings that the data center would not have an adverse effect on certain aspects of the environment or tribal cultural resources, as specified, and that the data center could be adequately served by all required utilities and public services with no cost shift to local residents. These requirements would also include a cost impact analysis, a payment in lieu of taxes agreement with the data center developer, a public hearing, and a vote by the local government’s legislative body. The bill would specify that these provisions create no obligation for a local government to satisfy these requirements, unless the local government chooses to do so. The bill would also prohibit a public agency from seeking to compel or obligate a local government to take any of the actions required to comply with the requirements in these provisions.This bill would also include related legislative findings and declarations.The bill would include findings that changes proposed by this bill address a matter of statewide concern rather than a municipal affair and, therefore, apply to all cities, including charter cities.This bill would declare the severability of its provisions.

### SB 43 — Data Centers: categorical exemptions.
- leginfoId: `202720280SB43` · suggested id: `sb43` · session: 2027–28
- version: `20270SB4399INT`
- lead author: Sen. Padilla
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB43

> (1)The California Environmental Quality Act (CEQA) requires a lead agency, as defined, to prepare, or cause to be prepared, and certify the completion of, an environmental impact report on a project that it proposes to carry out or approve that may have a significant effect on the environment or to adopt a negative declaration if it finds that the project will not have that effect. CEQA also requires a lead agency to prepare a mitigated negative declaration for a project that may have a significant effect on the environment if revisions in the project would avoid or mitigate that effect and there is no substantial evidence that the project, as revised, would have a significant effect on the environment.CEQA requires the Office of Land Use and Climate Innovation to prepare and develop proposed guidelines for the implementation of CEQA by public agencies and requires the Secretary of the Natural Resources Agency to certify and adopt the guidelines. CEQA requires the guidelines to include a list of classes of projects that have been determined not to have a significant effect on the environment and that are exempt from CEQA, commonly known as categorical exemptions. Existing law precludes a project proposed to be carried out or approved by a public agency in furtherance of the development and operation of a data center from being categorically exempted, and lists certain facilities that are not data centers for these purposes, including, among others, a public safety facility and a publicly funded national security facility.This bill would revise that list of facilities that are not data centers to include a state or local public safety facility, as determined by the Public Utilities Commission, and a facility identified by the commission as necessary for the operation of local emergency telephone systems consistent with specified provisions of law regarding local emergency telephone systems and financing of public facilities, as provided.(2)Existing law vests the commission with regulatory authority over public utilities, including electrical corporations. Existing law authorizes the commission to fix the rates and charges for every public utility and requires that those rates and charges be just and reasonable.Existing law, the California Technology Innovation and Ratepayer Protection Act, requires the commission, on or before January 1, 2028, to establish new tariffs or update existing electric rules for the interconnection of participating customer facilities and the provision of retail electric service, transmission, distribution, and generation services to participating customers, as specified. The act prohibits an adopted generation tariff from applying to certain types of facilities that otherwise meet the definition of a data center pursuant to the act, including, among others, a public safety facility, and a publicly funded national security facility, as identified by the commission. This bill would revise that prohibition to apply to, among others, a state or local public safety facility, as determined by the commission, and a facility identified by the commission as necessary for the operation of local emergency telephone systems consistent with specified provisions of law regarding local emergency telephone systems and financing of public facilities, as provided.(3)Under existing law, a violation of the Public Utilities Act or an order, decision, rule, direction, demand, or requirement of the commission is a crime.Because certain of the above provisions would be part of the act and a violation of a commission action implementing the bill’s requirements would be a crime, this bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that no reimbursement is required by this act for specified reasons.

### SB 44 — Charter county offices: term limits.
- leginfoId: `202720280SB44` · suggested id: `sb44` · session: 2027–28
- version: `20270SB4499INT`
- lead author: Sen. Pérez
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB44

> The California Constitution requires county charters to provide for, among other things, an elected sheriff, an elected district attorney, an elected assessor, other officers, their election or appointment, compensation, terms, and removal. Existing law authorizes the board of supervisors of any general law or charter county to adopt, or the residents of the county to propose, by initiative, a proposal to limit to no fewer than two terms or repeal a limit on the number of terms a member of the board of supervisors may serve on the board of supervisors, as specified. Existing law authorizes a city council of a general law or charter city to adopt, or the residents of the city to propose, by initiative, a proposal to limit or repeal a limit on the number of terms a member of the city council may serve on the city council, or the number of terms an elected mayor may serve, as specified.This bill would authorize the board of supervisors of a charter county to submit to the electors of the county, or the residents of the county to propose by initiative, a proposal to limit the number of terms a person may serve in an elective county office that is not any of certain offices, as specified.The bill would include findings that changes proposed by this bill address a matter of statewide concern and, therefore, apply to all counties, including charter counties.

### SB 45 — California Space Commission.
- leginfoId: `202720280SB45` · suggested id: `sb45` · session: 2027–28
- version: `20270SB4599INT`
- lead author: Sen. Gonzalez
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB45

> Existing law, the State Aeronautics Act, governs various matters relative to aviation in the state, and authorizes the Department of Transportation to adopt, administer, and enforce rules and regulations for the administration of the act.This bill would state the intent of the Legislature to enact future legislation to establish the California Space Commission to cultivate this growing industry and serve as a central point of contact for businesses engaging in the space industry in California.

### SB 46 — Energy efficiency: buildings.
- leginfoId: `202720280SB46` · suggested id: `sb46` · session: 2027–28
- version: `20270SB4699INT`
- lead author: Sen. Becker
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB46

> Existing law requires each utility to maintain records of the energy usage data of all buildings to which they provide service for at least the most recent 12 complete calendar months, and to deliver or otherwise provide that aggregated energy usage data for each covered building, as defined, to the owner, as specified. Existing law requires the State Energy Resources Conservation and Development Commission (Energy Commission) to adopt regulations providing for the delivery to the Energy Commission and public disclosure of benchmarking of energy use for covered buildings, as specified. Existing law requires the Energy Commission to prescribe, by regulation, lighting, insulation, climate control system, and other building design and construction standards, and energy and water conservation design standards, for new residential and new nonresidential buildings to reduce the wasteful, uneconomic, inefficient, or unnecessary consumption of energy, as specified.This bill would state the intent of the Legislature to enact legislation to establish building performance standards for large buildings in order to achieve improvements in energy efficiency and reductions of the emissions of greenhouse gases, including measures to ensure that making the necessary investments to improve these buildings will also improve equity and avoid displacement or increased utility burdens, especially in under-resourced communities.

