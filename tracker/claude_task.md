# Bill Watch tasks for 2026-12-08

Python has already applied every status, stage, hearing and final-action change from official records, and written today's readout skeleton. Your job is only the judgment work below.

## B. Candidate bills to triage (59 of 59 pending, highest-scoring first)

These were flagged by a keyword/code-section matcher built for recall, so many will be off-topic. For each, decide `include` or `exclude` using Bill Watch's scope: legislation affecting mental health, with clinical psychologists first and other mental health professionals second (practice, licensing, reimbursement/insurance, AI/telehealth, workforce, safety, forensic, crisis/SMI, youth, privacy, substance use). Include when a psychologist or their patients would plausibly want to know about it; exclude budget/omnibus bills unless a specific mental-health provision is substantial, and exclude bills that only mention mental health in passing.

For every `include`, add a full bill entry to data.json (all fields in the schema; status/stage as given below; `updatedAt` today; sources must include the official page) and add it to today's readout. Bills not yet heard can have short impact text; say what is known.

Record EVERY decision in tracker/decisions.json as a JSON list: [{"leginfoId": "...", "measure": "AB 1", "decision": "include"|"exclude", "reason": "short"}]. Anything you don't decide stays queued for the next run.

### AB 22 — Licensed Physicians from Mexico Program: license renewal. 
- leginfoId: `202720280AB22` · suggested id: `ab22` · session: 2027–28
- lead author: Asm. Alvarez
- status: Introduced (stage 1) · matcher score 4.0 (medium) · suggested topics: crisis
- why flagged: 'psychiatr(?:ist|y|ic)' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB22

> Existing law creates the Licensed Physicians from Mexico Program (program), pursuant to which the Medical Board of California is required to issue a nonrenewable 3-year physician’s and surgeon’s license to each physician from Mexico who meets specified criteria. The program extends the physician component of the Licensed Physicians and Dentists from Mexico Pilot Program (pilot program), which authorized up to 30 licensed physicians specializing in family practice, internal medicine, pediatrics, and obstetrics and gynecology from Mexico to practice medicine in California for a period not to exceed 3 years. This bill would instead make the physician’s and surgeon’s licenses issued under the program renewable. In this regard, the bill would authorize a physician who received a license from the board under the pilot program or the program to apply for a subsequent 3-year physician’s and surgeon’s license, as specified. The bill would make related conforming changes to these provisions.This bill would declare that it is to take effect immediately as an urgency statute.

### SB 4 —  Medi-Cal: eligibility: immigration status. 
- leginfoId: `202720280SB4` · suggested id: `sb4` · session: 2027–28
- lead author: Sen. Gonzalez
- status: Introduced (stage 1) · matcher score 1.5 (medium) · suggested topics: maternal mental health
- why flagged: 'postpartum|perinatal|maternal mental' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB4

> Existing law establishes the Medi-Cal program, which is administered by the State Department of Health Care Services and under which qualified low-income individuals receive health care services. The Medi-Cal program is, in part, governed and funded by federal Medicaid program provisions. Existing law sets a schedule of benefits that are covered by the Medi-Cal program.The federal Medicaid program prohibits payment to a state for medical assistance furnished to an alien who is not lawfully admitted for permanent residence or otherwise permanently residing in the United States under color of law. Existing state law extends Medi-Cal eligibility for the full scope of Medi-Cal benefits to individuals who do not have satisfactory immigration status if they are otherwise eligible for those benefits, with the exception of specified dental benefits for individuals who are 19 years of age or older. Existing law makes an individual who is 19 years of age or older, who does not have satisfactory immigration status, and who applies for Medi-Cal on or after January 1, 2026, or loses eligibility for full-scope Medi-Cal on or after January 1, 2026, eligible only for pregnancy-related services and emergency medical treatment. Existing law, beginning no sooner than July 1, 2027, as specified, requires individuals who do not have satisfactory immigration status, who are not pregnant, and who are 19 to 59 years of age, inclusive, to pay a monthly premium of $30, subject to certain exceptions.This bill would instead make an individual who is 19 years of age or older, who does not have satisfactory immigration status, eligible for the full scope of Medi-Cal benefits subject to certain limitations, such as the payment of premiums and certain dental benefits.Because counties are required to make Medi-Cal eligibility determinations and this bill would alter Medi-Cal eligibility, the bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that, if the Commission on State Mandates determines that the bill contains costs mandated by the state, reimbursement for those costs shall be made pursuant to the statutory provisions noted above.

### AB 37 — Commission on Middle Eastern and North African American Affairs.
- leginfoId: `202720280AB37` · suggested id: `ab37` · session: 2027–28
- lead author: Asm. Harabedian
- status: Introduced (stage 1) · matcher score 1.2 (medium) · suggested topics: -
- why flagged: 'mental health' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB37

> (1)Existing law establishes various advisory boards and commissions in state government with specified duties and responsibilities. Existing law, the Middle Eastern and North African Inclusion Act, requires state and local agencies to collect and report disaggregated demographic data for Middle Eastern and North African (MENA) groups, as specified.This bill would establish the Commission on Middle Eastern and North African American Affairs in state government, consisting of 15 members, including 13 voting public members appointed by the Senate Committee on Rules, the Speaker of the Assembly, and the Governor, and 2 nonvoting, ex officio Members of the Legislature, as specified. The bill would require public commission members to meet specified expertise and community representation criteria.This bill would prescribe the terms and appointment of commission members, require the commission to elect a chair, establish rules for conducting its business, meet at least 4 times per year, and host at least 4 regional community forums each year. The bill would authorize public members to be reimbursed for actual and necessary travel expenses and would authorize the commission to appoint an exempt executive director and staff, subject to appropriation.This bill would prescribe the duties and powers of the commission, including advising the Governor, the Legislature, and state agencies on issues affecting MENA American communities, monitoring the implementation of disaggregated MENA demographic data collection, conducting outreach, examining disparities and access to state services, and hosting programming for annual MENA American Heritage Month observances. The bill would require the commission to establish a youth advisory council consisting of 7 to 13 members between 16 to 26 years of age, inclusive.This bill would require the commission to submit an annual report on or before December 1 of each year, and an annual Statewide MENA Equity and Demographic Assessment on or before April 1 of each year, to the Governor and the Legislature. The bill would require executive branch state agencies to respond to commission recommendations within 90 days, provide requested information and aggregated demographic data within specified timeframes, consult with the commission on proposed regulations significantly affecting MENA American communities, and designate a MENA community liaison, as specified.This bill would specify that the commission is advisory only, would authorize th

### SB 20 — Sex Offender Registration Act.
- leginfoId: `202720280SB20` · suggested id: `sb20` · session: 2027–28
- lead author: Sen. Duarte
- status: Introduced (stage 1) · matcher score 1.2 (medium) · suggested topics: -
- why flagged: 'mental health' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB20

> Existing law, the Sex Offender Registration Act, requires a person convicted of specified crimes to register with law enforcement as a sex offender while residing in California or while attending school or working in California, as specified. Existing law establishes 3 tiers of registration based on specified criteria, for periods of at least 10 years, at least 20 years, and life, respectively, for a conviction of specified sex offenses. Existing law makes the registration provisions of the act applicable regardless of when the person’s crime was committed or when their duty to register pursuant to the act arose. A willful failure to register, as required by the act, is a misdemeanor or felony, depending on the underlying offense.This bill would require a person convicted of one of those specified crimes, if the victim of that crime was under 14 years of age at the time of the offense, to register for life. By expanding the scope of a crime, this bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that no reimbursement is required by this act for a specified reason.

### AB 10 — Electricity and natural gas: legislation imposing mandated programs and requirements: third-party review.
- leginfoId: `202720280AB10` · suggested id: `ab10` · session: 2027–28
- lead author: Asm. Blanca Pacheco
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB10

> Existing law vests the Public Utilities Commission with regulatory authority over public utilities, including electrical corporations and gas corporations.Existing law finds and declares that the California Council on Science and Technology (CCST) was organized as a nonprofit corporation at the request of the Legislature for the specific purpose of offering expert advice to the state government on public policy issues significantly related to science and technology. Existing law requests the CCST, every 3 years, to assess the infrastructure project types, scale, and pace necessary to achieve the state’s energy, climate change, and air quality goals, as specified.This bill would require the CCST to establish, on or before March 1, 2028, upon appropriation by the Legislature, a program to, upon request of the Legislature, analyze legislation that would establish a mandated requirement or program, as defined, or otherwise affect electrical corporation or gas corporation ratepayers, as specified. The bill would require the analysis to include, among other things, whether the legislation will increase electricity or natural gas utility rates and, if so, an assessment of specified financial impacts. The bill would require the CCST to develop and implement conflict-of-interest provisions to prohibit a person from participating in an analysis for which the person knows or has reasons to know that the person has a material financial interest. The bill would repeal these provisions on January 1, 2033.

### AB 11 — California Consumer Privacy Act of 2018: personal information.
- leginfoId: `202720280AB11` · suggested id: `ab11` · session: 2027–28
- lead author: Asm. Ward
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB11

> The California Consumer Privacy Act of 2018 (CCPA) grants a consumer various rights with respect to personal information, as defined, that is collected or sold by a business, as defined, including the right to direct a business that collects sensitive personal information about the consumer to limit its use, as prescribed.This bill would express the intent of the Legislature to enact legislation that would close a dangerous loophole in the CCPA by banning businesses from selling or sharing personal information to a third party.

### AB 12 — Data centers: moratorium.
- leginfoId: `202720280AB12` · suggested id: `ab12` · session: 2027–28
- lead author: Asm. Elward
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB12

> Existing law, the Planning and Zoning Law, requires each city, county, and city and county to prepare and adopt a general plan that contains certain mandatory elements. Existing law provides for the adoption and administration of zoning laws, ordinances, rules, and regulations by cities and counties and for the implementation of a city’s or county’s general plan, including by authorizing cities and counties to adopt regulations governing the location and use of land and buildings.This bill would state the intent of the Legislature to subsequently amend this bill to include provisions that would establish a statewide moratorium on new data center projects and on the approval, issuance, or processing of permits for those projects within California.

### AB 17 — Sex offenses: registration.
- leginfoId: `202720280AB17` · suggested id: `ab17` · session: 2027–28
- lead author: Asm. Alanis
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB17

> Existing law, the Sex Offender Registration Act, requires a person convicted of one of certain crimes, as specified, to register with law enforcement as a sex offender while residing in California or while attending school or working in California, as specified. Existing law, on and after July 1, 2021, authorizes a person to file a petition in the superior court in the county in which they are registered for termination from the sex offender registry on or after their next birthday following the expiration of the mandated minimum registration period.If the district attorney requests a hearing regarding the above-described petition, under existing law, the district attorney is entitled to present evidence regarding whether community safety would be significantly enhanced by requiring continued registration. Existing law requires the court, in determining whether to order continued registration pursuant to the hearing, to consider specified information, including the person’s current risk of reoffense as indicated on the State-Authorized Risk Assessment Tool for Sex Offenders (SARATSO), as specified.This bill would authorize the court to order the petitioner to be present at the hearing described above, as specified. The bill would require the hearing to be heard in the county in which the person is registered. The bill would additionally require the court to consider whether the offender was in a position of trust or authority in relation to the victim and proof of participation in or successful completion of sex offender-specific treatment by the offender in the above-described determination. The bill would authorize the court to verify, as specified, participation in or completion of treatment. The bill would make other clarifying changes.

### AB 18 — Child support: compromise of arrears program. 
- leginfoId: `202720280AB18` · suggested id: `ab18` · session: 2027–28
- lead author: Asm. Sharp-Collins
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB18

> Existing law establishes a statewide compromise of arrears program pursuant to which the Department of Child Support Services may accept offers in compromise of child support arrears and interest accrued thereon owed to the state for reimbursement of aid paid pursuant to the California Work Opportunity and Responsibility to Kids Act. Existing law provides that if an obligor owes current child support, the offer in compromise shall require the obligor to be in compliance with the current support order for a set period of time before any arrears and interest accrued thereon may be compromised. Existing law grants the administrator of a local child support agency the authority to compromise an amount of child support arrears of up to $5,000. Existing law makes a determination that it would not be in the best interest of the state to accept or rescind an offer in compromise in satisfaction of child support arrears final and not subject to specified complaint resolution processes or subject to judicial review.This bill would instead provide that the offer in compromise may require the obligor to be in compliance with the current support order for a set period of time before any arrears and interest accrued thereon may be compromised. This bill would increase the existing authority to compromise an amount of child support arrears to $10,000. The bill would delete the above-described provision related to final determinations.The bill would, beginning July 1, 2028, require the department, in consultation with stakeholders, to promulgate regulations to implement uniform forms, standards, procedures, and notice and reporting requirements to ensure the uniform operation of the compromise of arrears program, as specified. Among other things, the bill would prohibit the uniform application from requiring the applicant to make an offer of repayment and would require the application to notify the applicant of their right to use a complaint resolution and state hearing process, as specified. The bill would require each local child support agency to include information about the compromise of arrears program on its internet website, as specified, and require the department to include in its regulations timeframes for program notices and procedures that ensure that the total time in between when an applicant submits an application and receives a final determination is no more than 180 days. The bill would require uniform eligibility and repayment standards and would require

### AB 19 — California Indian Freedom Act.
- leginfoId: `202720280AB19` · suggested id: `ab19` · session: 2027–28
- lead author: Asm. Ramos
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB19

> Existing law establishes various protections for California Native American tribes, including prohibiting a public agency or private party using or occupying public property or operating on public property from interfering with the free expression or exercise of Native American religion as provided in the United States Constitution and the California Constitution. Existing law also requires a local government to provide formal notification to each California Native American tribe that is traditionally and culturally affiliated with the project site as an invitation to consult on the proposed project, as provided. Existing law requires the local government, during the consultation, to give deference to the tribal information, tribal knowledge and customs, and the significance of the resource to the California Native American tribe. Existing law prohibits any information, as described, that is submitted by a California Native American tribe during the environmental review process from being included in the environmental document or otherwise disclosed by the lead agency or any other public agency to the public, as specified, without the prior consent of the tribe that provided the information.Existing law, the California Public Records Act, requires each state and local agency, as defined, to make its records open to public inspection at all times during office hours, except as specifically exempted from disclosure by law. The act specifically exempts from disclosure records that are exempted or prohibited from disclosure by federal or state law and lists records subject to that exemption, specifying that the listed exemptions are not inclusive of all exemptions under the act.This bill, the California Indian Freedom Act, would, commencing January 1, 2028, prohibit a governmental agency from substantially burdening a California Indian or California Native American tribe’s exercise of religious beliefs or spiritual practices on state lands, except as necessary to protect public safety and security, including their access to and use of sacred sites and objects, and their ability to perform religious ceremonies and rites, even if the burden results from a rule of general applicability, unless the governmental agency demonstrates that application of the burden is in furtherance of a compelling governmental interest and is in the least restrictive means of furthering that interest. The bill would provide that a California Native American tribe has exclusive standi

### AB 23 — Counties: Los Angeles County Department of Public Health.
- leginfoId: `202720280AB23` · suggested id: `ab23` · session: 2027–28
- lead author: Asm. Schiavo
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB23

> The California Constitution establishes counties as legal subdivisions of the state and authorizes a city or county to make and enforce within its limits all local, police, sanitary, and other ordinances and regulations not in conflict with general laws.This bill would state the intent of the Legislature to enact legislation to require the Los Angeles County Department of Public Health to implement the recommendations of the California State Auditor published September 29, 2026.

### AB 26 — Crimes: parties to a crime.
- leginfoId: `202720280AB26` · suggested id: `ab26` · session: 2027–28
- lead author: Asm. Krell
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB26

> Existing law classifies the parties to crimes as principals and accessories. Under existing law, a person who harbors, conceals, or aids a principal in the commission of a felony with the intent that the principal avoid or escape arrest, trial, conviction, or punishment is an accessory to that felony.This bill would authorize the prosecution and punishment of a person who knowingly uses artificial intelligence, as defined, to engage in conduct that is a criminal offense and who acts with intent to promote or assist in the commission of that offense. By expanding who may be prosecuted and punished for a criminal offense, this bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that no reimbursement is required by this act for a specified reason.

### AB 27 — Groundwater recharge: floodflows: diversion.
- leginfoId: `202720280AB27` · suggested id: `ab27` · session: 2027–28
- lead author: Asm. Aguiar-Curry
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB27

> Existing law declares that all water within the state is the property of the people of the state, but the right to the use of the water may be acquired by appropriation in the manner provided by law. Existing law requires the appropriation to be for some useful or beneficial purpose. Existing law provides that the diversion of floodflows for groundwater recharge, commenced before January 1, 2029, does not require an appropriative water right if certain conditions are met, including that the person or entity making the diversion files specified notices and reports to the State Water Resources Control Board. Existing law defines floodflow and includes in that definition surface water, for a waterbody that is not subject to a defined flood stage, that has escaped or is likely to imminently escape from a channel or waterbody. Existing law defines “imminent” for these purposes to mean a high degree of confidence that a condition will begin in the immediate future.This bill would redefine “imminent” to mean a high degree of confidence that flooding and inundation will occur if flood management actions are not immediately implemented.

### AB 29 — Chiquita Canyon Landfill disaster.
- leginfoId: `202720280AB29` · suggested id: `ab29` · session: 2027–28
- lead author: Asm. Schiavo
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB29

> Existing law establishes the Department of Housing and Community Development in the California Housing and Homelessness Agency. Existing law authorizes the department, subject to appropriation by the Legislature, to grant funds for the purpose of providing relocation benefits to persons and families of low or moderate income who are displaced, or who may be displaced if not assisted, as a result of certain circumstances, including a disaster for which a state of emergency has been proclaimed by the Governor.This bill would state the intent of the Legislature to enact subsequent legislation to support the relocation of residents who have been affected by the Chiquita Canyon Landfill disaster in the County of Los Angeles.

### AB 3 — The Social Housing Act.
- leginfoId: `202720280AB3` · suggested id: `ab3` · session: 2027–28
- lead author: Asm. Lee
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB3

> Existing law creates a housing authority in each county or city, which functions upon the adoption of a specified resolution by the relevant governing body. Existing law authorizes these housing authorities, within their jurisdictions, to construct, reconstruct, improve, alter, or repair all or part of any housing project. Existing law establishes various programs that provide housing assistance.This bill would enact the Social Housing Act and would create the California Housing Authority as an independent state body, the mission of which would be to ensure that social housing developments that are produced and acquired align with the goals of eliminating the gap between housing production and regional housing needs assessment targets and preserving affordable housing. The bill would prescribe a definition of social housing that would describe, in addition to housing owned by the authority, housing owned by other entities, as specified, provided that all social housing developed or authorized by the authority would be owned by the authority.

### AB 31 — Misdemeanor diversion.
- leginfoId: `202720280AB31` · suggested id: `ab31` · session: 2027–28
- lead author: Asm. Wilson
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB31

> Existing law authorizes a judge in a case where a misdemeanor is being prosecuted, over the objection of the prosecuting attorney, to offer diversion to the defendant. Existing law prohibits this type of diversion when, among other things, the current charged offense is willfully, maliciously, and repeatedly following or willfully and maliciously harassing another person while making a credible threat toward that person, as specified.Existing law requires the clerk of a court, in which a person was convicted of a violation of the Vehicle Code or other specified provisions, to prepare within 5 days after conviction and immediately forward to the Department of Motor Vehicles an abstract of the record of the court covering the case in which the person was convicted.This bill would require the court, if the court grants diversion to a defendant who, if they had been convicted, would have had an abstract of record forwarded to the department pursuant to the above provisions, to instead direct that the prosecuting attorney ensure notice of the arrest or incident is provided to the department, as specified. By increasing the duties on local officials, this bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that, if the Commission on State Mandates determines that the bill contains costs mandated by the state, reimbursement for those costs shall be made pursuant to the statutory provisions noted above.

### AB 32 — Chiquita Canyon Landfill disaster.
- leginfoId: `202720280AB32` · suggested id: `ab32` · session: 2027–28
- lead author: Asm. Schiavo
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB32

> Existing law establishes the Office of Emergency Services, which is under the supervision of the Director of Emergency Services, and charges the director with, among other things, overseeing the administration of disaster assistance under the California Disaster Assistance Act. This bill would express the intent of the Legislature to enact legislation to support the Los Angeles County local emergency proclamation relating to the Chiquita Canyon Landfill disaster and to support residents affected by the Chiquita Canyon Landfill disaster.

### AB 33 — Elections officials: disqualification.
- leginfoId: `202720280AB33` · suggested id: `ab33` · session: 2027–28
- lead author: Asm. Pellerin
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB33

> Under existing law, elections officials and other election workers are charged with various duties relating to the administration of elections.This bill would prohibit any person with a disqualifying conviction from being appointed, employed, or retained as an independent contractor or consultant, in a position in which a material part of the person’s assigned duties is the administration, operation, security, or oversight of an election. For these purposes, “disqualifying conviction” would mean a conviction of a felony under the laws of this state or any other state arising from conduct that involved the use or attempted use of the person’s election-related authority, position, or access to commit an offense involving the administration, operation, security, or oversight of an election, election materials, or election equipment.

### AB 34 — Electricity: public safety power shutoffs.
- leginfoId: `202720280AB34` · suggested id: `ab34` · session: 2027–28
- lead author: Asm. Addis
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB34

> Existing law vests the Public Utilities Commission with regulatory authority over public utilities, including electrical corporations. Existing law requires electrical corporations to construct, maintain, and operate their electrical lines and equipment in a manner that will minimize the risk of catastrophic wildfire, as specified. Existing law requires electrical corporations to annually prepare and submit wildfire mitigation plans to the Office of Energy Infrastructure Safety for review and approval. Existing law requires that those plans include, among other things, a description of the electrical corporation’s appropriate and feasible procedures for notifying a customer who may be impacted by the deenergizing of electrical lines and notifying all public safety offices, critical first responders, health care facilities, and operators of telecommunications infrastructure with premises within the footprint of potential deenergization for a given event.This bill would express the intent of the Legislature to enact legislation to streamline and improve coordination for public safety power shutoffs.

### AB 35 — Coastal resources: revolving loan program.
- leginfoId: `202720280AB35` · suggested id: `ab35` · session: 2027–28
- lead author: Asm. Berman
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB35

> Existing law provides various sources of funding for coastal resource purposes, including funding for projects that enhance and protect coastal and ocean resources.This bill would provide that it is the intent of the Legislature to enact subsequent legislation that would (1) protect public and coastal resources from the threat of sea level rise and increased storm surge brought forth by climate change and (2) create a revolving loan program to allow local governments to purchase threatened coastal properties for leasing purposes.

### AB 36 — Minors: willful misconduct: civil damages: parents or guardians.
- leginfoId: `202720280AB36` · suggested id: `ab36` · session: 2027–28
- lead author: Asm. Lowenthal
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB36

> Existing law imputes to a parent or guardian having custody and control of a minor the willful misconduct of the minor that results in injury or death to another person or injury to the property of another, and imposes liability for the resulting civil damages, as specified.This bill would make nonsubstantive changes to those provisions.

### AB 38 — Residential property insurance images. 
- leginfoId: `202720280AB38` · suggested id: `ab38` · session: 2027–28
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB38

> Existing law generally regulates classes of insurance, including residential property insurance. Existing law requires an insurer to send various notices to a policyholder at specified intervals.This bill would require an admitted insurer to notify a residential property insurance policyholder that aerial images may be taken or obtained of the insured property, as specified, unless a claim has been submitted or is pending on the property and the images will be used only for evaluating the claim. The bill would require the insurer to provide the aerial images upon request, as specified, and would require the notice to include instructions regarding how a policyholder may make that request.This bill would prohibit an admitted insurer from basing a decision to terminate insurance coverage, as defined, on an aerial image of the insured property taken more than 180 days prior to sending notice of that decision to the policyholder, except as specified. The bill would require an admitted insurer that bases a decision to terminate insurance coverage on an aerial image to provide the policyholder with that aerial image, notice of that decision, and the opportunity to dispute the accuracy of the image, and to verify remediation, before the effective date of the decision to terminate insurance coverage.This bill would make the above-described provisions operative on July 1, 2028.

### AB 39 — The Public Safety Data Integrity and Accountability Act.
- leginfoId: `202720280AB39` · suggested id: `ab39` · session: 2027–28
- lead author: Asm. Haney
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB39

> Existing law authorizes the Department of the California Highway Patrol to retain license plate data captured by license plate reader technology, also referred to as an automated license plate recognition (ALPR) system, for not more than 60 days unless the data is being used as evidence or for the investigation of a felony. Existing law authorizes the department, as an ALPR operator, to share that data with law enforcement agencies for specified purposes and requires both an ALPR operator and an ALPR end user, as those terms are defined, to implement a usage and privacy policy regarding that ALPR information, as specified. Existing law requires that the usage and privacy policy implemented by an ALPR operator or an ALPR end user include the length of time ALPR information will be retained and the process the ALPR operator and ALPR end user will utilize to determine if and when to destroy retained ALPR information.Existing law requires an ALPR operator who accesses or provides access to ALPR information to maintain a record of that access and require that ALPR information only be used for the authorized purposes described in the usage and privacy policy. Existing law prohibits a public agency from selling, sharing, or transferring ALPR information, except to another public agency, and only as otherwise permitted by law.This bill, the Public Safety Data Integrity and Accountability Act, would require a governmental entity that maintains, contracts with a provider for access to, or accesses ALPR data to provide annual training to all ALPR end users regarding the use of the ALPR system, as specified. The bill would prohibit an ALPR end user from being permitted to access an ALPR system or ALPR data if they have not completed that annual training within the preceding year. The bill would require a search of ALPR data to be made only with a legitimate reason, as defined, and would make a violation of that prohibition a misdemeanor. The bill would make it a misdemeanor for an ALPR end user employed by a governmental entity to knowingly furnish a record of ALPR data to a person not authorized by law to receive it. The bill would also make it a misdemeanor for a person to knowingly buy, receive, or possess ALPR data if they know they are not authorized by law to receive that data, except as specified. By creating new crimes, this bill would impose a state-mandated local program.The bill would require a governmental entity that uses or contracts for access to an ALP

### AB 4 — California motion picture tax credit.
- leginfoId: `202720280AB4` · suggested id: `ab4` · session: 2027–28
- lead author: Asm. Zbur
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB4

> The Personal Income Tax Law and the Corporation Tax Law authorize various credits against the taxes imposed by those laws, including various motion picture credits, commonly referred to as motion picture credit 1.0, 2.0, 3.0, and 4.0, and the certified studio credit, to be allocated by the California Film Commission in differing amounts equal to specified percentages of the qualified expenditures of a qualified motion picture in this state.This bill would state the intent of the Legislature to expand both the scope and magnitude of the tax credits described above to restore California’s national and international competitiveness and to effectively complement pending federal production incentive legislation.

### AB 40 — Disaster assistance: nonprofit organizations. 
- leginfoId: `202720280AB40` · suggested id: `ab40` · session: 2027–28
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB40

> Under existing law, if a state of emergency is proclaimed, an eligible private nonprofit organization is authorized to receive state assistance for distribution of supplies and other disaster or emergency assistance activities resulting in extraordinary cost. Existing law specifies that a private nonprofit organization is eligible for assistance if they are eligible under specified federal law. Existing law requires the Office of Emergency Services to adopt regulations for this purpose.This bill would delete the above-described eligibility provision related to federal law and would instead specify that eligible private nonprofit organizations include food banks and community-based organizations. The bill would specify that the Office of Emergency Services may adopt emergency regulations, as provided.

### AB 41 — Countering Unmanned Aircraft Systems Task Force.
- leginfoId: `202720280AB41` · suggested id: `ab41` · session: 2027–28
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB41

> Existing law, the California Emergency Services Act, establishes the Office of Emergency Services within the office of the Governor under the supervision of the Director of Emergency Services. The act charges the office with responsibility for the state’s emergency and disaster response services for natural, technological, or man-made disasters and emergencies. The act specifies that its provisions do not prevent the Governor or the office from formally recognizing committees or boards established by or with segments of the private sector, public agencies, or both, that control facilities, resources, or the provision of services essential to the mitigation of the effects of an emergency or recovery therefrom.This bill would require the Office of Emergency Services, on or before January 1, 2028, to establish and lead the Countering Unmanned Aircraft Systems Task Force to develop a statewide strategy to protect mass gatherings, critical infrastructure, and other soft targets from attacks by unmanned aircraft systems. The bill would require the Director of Emergency Services to seek to compose a membership of the task force that includes representatives of specific public and private entities, including, among others, the State Threat Assessment Center. The bill would authorize the task force to achieve its specific purpose, primary objective, and goals by developing or updating response plans specific to unmanned aircraft systems that integrate detection systems into existing emergency operation plans or incident command systems, among other things.This bill would declare that it is to take effect immediately as an urgency statute.

### AB 42 — Accessory dwelling units.
- leginfoId: `202720280AB42` · suggested id: `ab42` · session: 2027–28
- lead author: Asm. Schiavo
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB42

> Existing law, the Planning and Zoning Law, provides for the creation of accessory dwelling units (ADUs) by ordinance, or by ministerial approval if the local agency has not adopted an ordinance. Existing law requires that ordinance to meet certain criteria, including, that the ordinance impose objective standards on ADUs that include parking, height, setback, and maximum size of a unit. Existing law requires a local agency to ministerially approve an application for a building permit within a residential or mixed-use zone to create specified ADUs. In this regard, existing law requires a local agency to ministerially approve an application for a building permit for two detached, new construction, accessory dwelling units on a lot with a proposed or existing single-family dwelling subject to specified limitations. Existing law authorizes a local government to impose a total floor area limitation of not more than 800 square feet of livable space on those ADUs.This bill would increase the allowable total floor area limitation to 1,200 square feet of livable space on those ADUs.Existing law requires a local agency to ministerially approve an application for a building permit for multiple detached ADUs that are located on a lot that has an existing or proposed multifamily dwelling, subject to specified limitations.This bill would additionally authorize a local agency to impose specified limitations on the total floor area and height of the detached ADUs subject to the above-described ministerial approval process.

### AB 43 — Data centers.
- leginfoId: `202720280AB43` · suggested id: `ab43` · session: 2027–28
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB43

> Existing law, the Personal Income Tax Law and the Corporation Tax Law, allows various credits against the taxes imposed by those laws in modified conformity with federal tax laws.This bill would state the intent of the Legislature to enact legislation that would examine methods for the state to eliminate or reduce tax incentives or credits for data centers that are constructed or maintained without community benefit, input, or consent.

### AB 45 — Office of Advanced Nuclear Energy.
- leginfoId: `202720280AB45` · suggested id: `ab45` · session: 2027–28
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB45

> Existing law establishes the Governor’s Office of Business and Economic Development, also known as “GO-Biz,” to, among other duties, serve the Governor as the lead entity for economic strategy and the marketing of California on issues relating to business development, private sector investment, and economic growth.Existing law creates the Energy Unit within GO-Biz to accelerate the planning, financing, and execution of critical energy infrastructure projects that are necessary for the state to reach its climate, energy, and sustainability policy goals, including by identifying barriers, making recommendations, creating a working group, coordinating between the state’s climate and energy agencies, and cooperating with local, regional, federal, and California public and private businesses and investors, as specified.This bill would state the intent of the Legislature to enact legislation to establish the Office of Advanced Nuclear Energy within the Governor’s Office of Business and Economic Development.

### AB 46 — County and city health officers: private detention facilities.
- leginfoId: `202720280AB46` · suggested id: `ab46-2027` · session: 2027–28
- lead author: Asm. Carrillo
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB46

> Existing law requires a county or city health officer to annually investigate health and sanitary conditions in specified detention facilities in the county, and private work furlough facilities, as specified. Existing law authorizes a county or city health officer to make additional investigations of a county jail, private detention facility, or other detention facility of the county as they determine necessary.Existing law requires a private detention facility operator to comply with the standards of care and confinement established in their contracts for operations.This bill would require an investigating officer inspecting a private detention facility pursuant to the authority described above to consider the facility’s contract, applicable standards of care and confinement, and relevant federal, state, and local public health and safety standards in conducting the inspection and would require the inspection to be guided by objective criteria appropriate to the facility’s operations and the health and sanitary conditions being evaluated.The bill would make related findings and declarations.

### AB 47 — Outdoor Advertising Act.
- leginfoId: `202720280AB47` · suggested id: `ab47` · session: 2027–28
- lead author: Asm. McKinnor
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB47

> The Outdoor Advertising Act provides for the regulation by the Department of Transportation of advertising displays, as defined, within view of public highways.This bill would state the intent of the Legislature to enact subsequent legislation related to the act.

### AB 48 — Emergency alerts.
- leginfoId: `202720280AB48` · suggested id: `ab48` · session: 2027–28
- lead author: Asm. Calderon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB48

> Existing law, the California Emergency Services Act, establishes, within the office of the Governor, the Office of Emergency Services (OES) under the supervision of the Director of Emergency Services. Existing law makes OES responsible for addressing natural, technological, or manmade disasters and emergencies, including activities necessary to prevent, respond to, recover from, and mitigate the effects of emergencies and disasters to people and property.Existing law, on or before July 1, 2022, requires OES, in consultation with specified groups and entities, to develop guidelines for alerting and warning the public of an emergency, as specified, and to provide each city and county with a copy of the guidelines.This bill would express the intent of the Legislature to enact legislation to enhance emergency alerts and warnings to vulnerable populations to reduce harm and suffering during extreme heat incidents.

### AB 49 — Vehicles: driver’s license suspension and revocation.
- leginfoId: `202720280AB49` · suggested id: `ab49` · session: 2027–28
- lead author: Asm. Wilson
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB49

> Existing law requires the Department of Motor Vehicles to immediately revoke the driving privilege of a person upon receipt of a duly certified abstract of the record of a court showing that the person has been convicted of, among other things, certain types of manslaughter. Existing law prohibits the department from reinstating that driving privilege until 3 years after the date of revocation.This bill would additionally prohibit the department from reinstating the driving privilege of a person convicted of those specified crimes and sentenced to incarceration in the state prison or county jail until 3 years after the date of release.

### AB 50 — Housing Accountability Act.
- leginfoId: `202720280AB50` · suggested id: `ab50` · session: 2027–28
- lead author: Asm. Pellerin
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB50

> Existing law, the Housing Accountability Act, which is part of the Planning and Zoning Law, prohibits, among other things, a local agency from disapproving a housing development project or emergency shelter, or condition approval in a manner that renders the housing or emergency shelter infeasible, as specified, for a housing development project for very low, low-, or moderate-income households, or an emergency shelter, unless the local agency makes specified written findings supported by a preponderance of the evidence in the record.This bill would state the intent of the Legislature to amend the Housing Accountability Act.

### AB 51 — Child welfare services.
- leginfoId: `202720280AB51` · suggested id: `ab51` · session: 2027–28
- lead author: Asm. Perea
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB51

> Existing law requires the state, through the State Department of Social Services and county welfare departments, to establish and support a public system of statewide child welfare services to be available in each county of the state, and requires all counties to establish and maintain specialized organizational entities within the county welfare department, which have sole responsibility for the operation of the child welfare services program.This bill would state the intent of the Legislature to enact legislation to address the concerning findings detailed in the report from the State Department of Social Services on their visit and review of Fresno County Child Welfare Services in order to strengthen accountability measures for county child welfare services to better protect children.

### AB 52 — Water quality and water supply projects: financing.
- leginfoId: `202720280AB52` · suggested id: `ab52` · session: 2027–28
- lead author: Asm. Papan
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB52

> Existing law, the Water Quality, Supply, and Infrastructure Improvement Act of 2014, approved by the voters as Proposition 1 at the November 4, 2014, statewide general election, authorizes the issuance of general obligation bonds in the amount of $7,545,000,000 to finance a water quality, supply, and infrastructure improvement program. This bill would provide that it is the intent of the Legislature to enact subsequent legislation to create a California Water Fund to finance water quality and water supply projects.

### AB 6 — Housing: the California Housing Security Act.
- leginfoId: `202720280AB6` · suggested id: `ab6` · session: 2027–28
- lead author: Asm. Zbur
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB6

> (1)Existing law establishes various programs, including, among others, the Emergency Housing and Assistance Program and the homeless youth emergency service pilot projects to provide assistance to homeless persons.This bill would, upon appropriation of the Legislature, establish the California Housing Security Program to provide counties with funding to administer a housing subsidy to eligible persons, as specified, to reduce housing insecurity and help Californians meet their basic housing needs. To create the program, the bill would require the Department of Housing and Community Development, by January 1, 2028, to establish a 2-year pilot program, as specified, and to issue suggested guidelines to establish the program that include, among other things, criteria for program eligibility. The bill would specify that the subsidy would not be considered income for purposes of determining eligibility or benefits for any other public assistance program, nor would participation in other benefits exclude a person from eligibility for the subsidy. Under the bill, an undocumented person, as specified, who otherwise qualifies for the subsidy would be eligible for the subsidy. The bill would require the department, by January 1, 2028, to also provide each county selected to participate in the pilot program with a specified amount of funding for purposes of administering the housing subsidies.The bill would require, by July 1, 2028, a county participating in the pilot program, in consultation with specified entities, to perform prescribed duties, including reviewing the department’s suggested guidelines and developing final guidelines to administer the housing subsidies based on the needs of the county. The bill would require participating counties, by January 1, 2029, to administer housing subsidies through the county and 2 or more grantees that are selected by the county to eligible persons, subject to specified requirements, including that the county is required to consider the final guidelines described above in selecting the grantees. The bill would provide that any resident of a county participating in the pilot program who meets specified eligibility requirements is eligible to apply for housing subsidies from the county or at least one of the selected grantees. Among other things, the bill would require a participating county to enter into a written agreement with the department to use program funds in a manner consistent with the bill’s provisions, as specif

### AB 8 — Demographic data: separate collection categories.
- leginfoId: `202720280AB8` · suggested id: `ab8` · session: 2027–28
- lead author: Asm. Patel
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB8

> Existing law requires a state agency, board, or commission that directly or by contract collects demographic data as to the ancestry or ethnic origin of Californians to use separate collection categories and tabulations for specified groups.This bill would make a nonsubstantive change to those provisions.

### SB 10 — Elections: reporting election results: polling places.
- leginfoId: `202720280SB10` · suggested id: `sb10` · session: 2027–28
- lead author: Sen. Cervantes
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB10

> Existing law requires an elections official, beginning no later than the Thursday following an election, to post updated election results on their internet website at least two times by the following Thursday and at least twice a week thereafter until publication of the certified statement of results or until the only ballots left to count are vote by mail ballots for which a voter has the opportunity either to verify or provide their signature.This bill would instead require an elections official to post updated election results on the Thursday following the election, at least two additional times by the following Thursday, and at least three times a week thereafter, until publication of the certified statement of results or until the only ballots left to count are vote by mail ballots for which a voter has the opportunity either to verify or provide their signature. By increasing the duties on local elections officials, this bill would impose a state-mandated local program.With certain exceptions, it is a felony for a person in possession of a firearm, peace officer, private guard, or security personnel, or any person wearing the uniform of a peace officer, guard, or security personnel, to be stationed in the immediate vicinity of a polling place. It is also a felony for a person to hire or arrange for such a person to be stationed in the immediate vicinity of a polling place.This bill would also make it a felony for a person wearing body armor or a facial covering, as defined, to be stationed in the immediate vicinity of a polling place and for another person to hire or arrange for a person wearing body armor or a facial covering to be stationed in the immediate vicinity of a polling place. By creating new crimes, this bill would impose a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that with regard to certain mandates no reimbursement is required by this act for a specified reason.With regard to any other mandates, this bill would provide that, if the Commission on State Mandates determines that the bill contains costs so mandated by the state, reimbursement for those costs shall be made pursuant to the statutory provisions noted above.

### SB 14 — Water: general obligation bond.
- leginfoId: `202720280SB14` · suggested id: `sb14` · session: 2027–28
- lead author: Sen. McNerney
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB14

> Existing law, the Water Quality, Supply, and Infrastructure Improvement Act of 2014, approved by the voters as Proposition 1 at the November 4, 2014, statewide general election, authorizes the issuance of general obligation bonds in the amount of $7,545,000,000 to finance a water quality, supply, and infrastructure improvement program. This bill would state the intent of the Legislature to enact subsequent legislation to authorize the issuance of general obligation bonds to finance water infrastructure projects.

### SB 15 — Domestic Violence Prevention Act.
- leginfoId: `202720280SB15` · suggested id: `sb15` · session: 2027–28
- lead author: Sen. Rubio
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB15

> Existing law establishes the Domestic Violence Prevention Act for the purpose of preventing acts of domestic violence, abuse, and sexual abuse and providing for a separation of the persons involved in the domestic violence for a period sufficient to enable those persons to seek a resolution of the causes of the violence.This bill would establish a continuous electronic monitoring system, as defined, and would require the court to administer the system pursuant to written contracts with public or private agencies or entities, as specified. The bill would also require that each county or municipality enter into a written agreement with qualified contract service providers and designate an agency to respond to monitoring violations, as specified. By imposing additional duties on counties and municipalities, this bill would create a state-mandated local program.The bill would require the court to order continuous electronic monitoring, as specified, for a person who is alleged to have committed various acts of domestic violence, including, among others, domestic violence involving strangulation or suffocation. The bill would also require the court to charge the person accused of domestic violence for the costs of any form of supervision that utilizes continuous electronic monitoring, except as specified.The bill would require the entity that operates the continuous electronic monitoring system to notify the appropriate law enforcement employee and emergency communications dispatch center if an offender violates a condition of a court order.The bill would make legislative findings and declarations related to the prevention of domestic violence.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that, if the Commission on State Mandates determines that the bill contains costs mandated by the state, reimbursement for those costs shall be made pursuant to the statutory provisions noted above.

### SB 16 — Sustainable Insurance Account. 
- leginfoId: `202720280SB16` · suggested id: `sb16` · session: 2027–28
- lead author: Sen. Padilla
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB16

> (1)Existing law creates the Department of Insurance, headed by the Insurance Commissioner, and prescribes the department’s powers and duties. Existing law establishes the California Safe Homes grant program to be developed and administered by the department to reduce local and statewide wildfire losses, among other things, and requires the department to publish and submit to the Legislature a report on the grant program on or before January 1, 2027, and every 2 years thereafter. Existing law requires an insurer doing business in this state to pay an annual tax based on the amount of gross premiums the insurer received during that year.Beginning with the collection of the 2027 gross premiums tax, this bill would require 100% of the amount of the gross premiums tax collected from property and casualty insurance above the amount collected from those insurers in the previous year to be deposited into the Sustainable Insurance Account. The bill would continuously appropriate 50% of those tax moneys to fund the California Safe Homes grant program, thus making an appropriation. The bill would additionally require the department to submit the above-described program report to the Governor.(2)Existing law establishes the California Alternative Energy and Advanced Transportation Financing Authority to provide alternative methods of financing in providing and promoting the establishment of facilities using alternative methods and sources of energy and facilities needed for the development and commercialization of advanced transportation technologies, as provided. Existing law establishes the California Wildfire Resilience Loan Program and requires the authority, upon appropriation by the Legislature, to administer the program to provide financial assistance for projects and activities to reduce wildfire-related risks and losses, including home hardening and defensible space improvements.This bill would continuously appropriate 50% of the above-described gross premiums tax moneys deposited into the Sustainable Insurance Account to fund the California Wildfire Resilience Loan Program, thus making an appropriation.(3)This bill would require the department and authority to coordinate and develop a plan to harden, at a minimum, 100,000 homes by January 1, 2033, between the California Safe Homes grant program and the California Wildfire Resilience Loan Program, utilizing those funds. The bill would require the plan to consider, among other things, prioritization of the hig

### SB 17 — Mathematics: teacher preparation, professional learning, and coaching: tutoring.
- leginfoId: `202720280SB17` · suggested id: `sb17` · session: 2027–28
- lead author: Sen. Weber Pierson
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB17

> Existing law requires the adopted course of study for grades 1 to 6, inclusive, to include instruction in specified areas of study, including, among others, mathematics, including concepts, operational skills, and problem solving.Existing law requires the Commission on Teacher Credentialing to establish standards for the issuance and renewal of credentials, certificates, and permits. Existing law prohibits the commission from issuing initially a credential, permit, certificate, or renewal of an emergency credential to a person to serve in the public schools unless the person has demonstrated proficiency in basic reading, writing, and mathematics skills in the English language by passing the state basic skills proficiency test, except for specified persons who are exempt from the basic skills proficiency test requirement.Existing law appropriates various amounts for allocation to the Kern County Superintendent of Schools for the Mathematics Professional Learning Partnership to support educator training, including mathematics coaches, teachers, and school administrators for implementation of the new mathematics curriculum framework in local educational agencies, as provided.This bill would state the intent of the Legislature to enact future legislation to improve elementary pupil achievement in mathematics, close equity gaps, and support teachers by strengthening elementary teacher preparation in mathematics, investing in mathematics professional learning and coaching, and providing high-impact mathematics tutoring to elementary pupils.

### SB 18 — Pupil discipline: expulsion agreements.
- leginfoId: `202720280SB18` · suggested id: `sb18` · session: 2027–28
- lead author: Sen. Arreguín
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB18

> Existing law prohibits a pupil from being suspended from school or recommended for expulsion, unless the superintendent of the school district or the principal of the school in which the pupil is enrolled determines that the pupil has committed a specified act and the act is related to a school activity or school attendance occurring within a school, including while on school grounds or during, or while going to or coming from, a school-sponsored activity. Existing law requires the principal or superintendent of schools to recommend the expulsion of a pupil for certain acts committed at school or at a school activity off school grounds, except as provided. Existing law requires the governing board of each school district to establish rules and regulations governing procedures for pupil expulsions, and requires those procedures to include, among other things, a hearing to determine whether the pupil should be expelled. Existing law also requires, if a pupil is expelled from school, the right to an appeal to the county board of education and an appeal hearing, as provided.This bill would define “expulsion agreement” as a written agreement in which a pupil and the pupil’s parent or education rights holder agree to an expulsion and relinquish the pupil’s right to an administrative hearing, a hearing before the school district governing board, or both. The bill would require a school district that uses an expulsion agreement to provide the pupil and the pupil’s parent or education rights holder with information regarding local free legal services and a draft of the proposed agreement in their preferred language, as provided. The bill would also require the school district to (1) provide a licensed interpreter upon request, (2) permit an advocate or attorney to related meetings, and (3) provide notice of specified terms of the agreement, as provided. The bill would preserve the pupil’s right, for no more than 30 days after signing the agreement, to appeal the agreement to the county board of education on the ground that the district failed to follow the required procedures. The bill would prohibit penalizing a pupil or parent or education rights holder for declining to sign an agreement. The bill would require a governing board that chooses to use expulsion agreements to adopt conforming policies. The bill would provide that an expulsion agreement is considered an expulsion for purposes of rehabilitation plans and expulsion outcome data.

### SB 19 — Homelessness prevention.
- leginfoId: `202720280SB19` · suggested id: `sb19` · session: 2027–28
- lead author: Sen. Arreguín
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB19

> Existing law generally provides for services for individuals experiencing homelessness, including the Homeless Emergency Aid program, which provides localities with one-time flexible block grant funds to address their immediate homelessness challenges, the Emergency Housing and Assistance Program, which provides moneys for the provision of shelter to homeless persons, and authorization for a county to establish a homeless adult and family multidisciplinary personnel team with the goal of facilitating the expedited identification, assessment, and linkage of homeless individuals to housing and supportive services within that county.This bill would state the intent of the Legislature to enact legislation related to homelessness prevention.

### SB 2 — Plastic Pollution Prevention and Packaging Producer Responsibility Act.
- leginfoId: `202720280SB2` · suggested id: `sb2` · session: 2027–28
- lead author: Sen. Blakespear
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB2

> Existing law, the Plastic Pollution Prevention and Packaging Producer Responsibility Act, regulates certain single-use packaging and plastic single-use food service ware, as provided.This bill would state the intent of the Legislature to enact subsequent legislation to update and strengthen the act, as specified.

### SB 22 — Residential property insurance. 
- leginfoId: `202720280SB22` · suggested id: `sb22` · session: 2027–28
- lead author: Sen. Pérez
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB22

> Existing law generally regulates classes of insurance, including fire and residential property insurance. Existing Department of Insurance regulations prescribe specified deadlines by which an insurer is required to, among other things, respond to a notice of claim, accept or deny a claim in whole or in part, and, upon acceptance of a claim in whole or in part, tender payment or otherwise take action to perform its obligation.This bill would codify specified department regulations prescribing deadlines with respect to a claim under a residential property insurance policy.Existing law specifies the measure of indemnity under an open fire insurance policy that requires payment of actual cash value or replacement cost. Under existing law, the measure of the actual cash value recovery is the amount it would cost the insured to repair, rebuild, or replace the thing lost or injured less a fair and reasonable deduction for physical depreciation based upon its condition at the time of the injury or the policy limit, whichever is less. If an open policy requires the insured to repair, rebuild, or replace the damaged property to collect the full replacement cost, existing law requires the insurer to pay the actual cash value of the damaged property until the damaged property is repaired, rebuilt, or replaced, at which time the insurer is required to pay the difference between the actual cash value payment made and the full replacement cost reasonably paid to replace the damaged property, up to the limits stated in the policy.If there is a total loss to the insured structure, this bill would require, except under specified circumstances, an insurer to pay the actual cash value associated with the primary structure and other insured structures within 30 calendar days from the date the property is determined to be a total loss. After this payment is made, and after the insurer has received adequate proof of loss and documentation reasonably sufficient to determine the amount payable, the bill would require an insurer to pay the undisputed amount of replacement cost associated with the primary structure and other insured structures, up to the limits in the policy, within 30 calendar days from the occurrence of a specified event.This bill would require interest to accrue if payments are not made within 30 calendar days, as specified.Existing law prescribes the standard form for fire insurance policies covering property and requires the form to include specified statement

### SB 24 — State Action for Facilitation on Encampments (SAFE) Task Force.
- leginfoId: `202720280SB24` · suggested id: `sb24` · session: 2027–28
- lead author: Sen. Goldsmith
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB24

> Existing law generally provides for services for individuals experiencing homelessness, including the Homeless Emergency Aid program, which provides localities with one-time flexible block grant funds to address their immediate homelessness challenges, the Emergency Housing and Assistance Program, which provides moneys for the provision of shelter to homeless persons, and authorization for a county to establish a homeless adult and family multidisciplinary personnel team with the goal of facilitating the expedited identification, assessment, and linkage of homeless individuals to housing and supportive services within that county.This bill would establish the State Action for Facilitation on Encampments (SAFE) Task Force. The bill would specify agencies and departments to provide appropriate support to the task force.

### SB 25 — Cybersecurity: critical infrastructure.
- leginfoId: `202720280SB25` · suggested id: `sb25` · session: 2027–28
- lead author: Sen. Cabaldon
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB25

> Existing law requires the Office of Emergency Services to establish and lead the California Cybersecurity Integration Center. Existing law states that the center’s mission is to reduce the likelihood and severity of cyber incidents that could damage California’s economy, its critical infrastructure, or public and private sector computer networks in the state. Existing law requires the center to serve as the central organizing hub of state government’s cybersecurity activities and coordinate information sharing with specified entities, including local, state, and federal agencies. Existing law requires the center to develop, on or before January 1, 2027, in consultation with the Office of Information Security and the Government Operations Agency, a California AI Cybersecurity Collaboration Playbook, as specified, to facilitate information sharing across the cyber and artificial intelligence communities and to strengthen collective cyber defenses against emerging threats.This bill would declare the intent of the Legislature to enact legislation that would require reasonable cybersecurity measures to be employed to protect connected critical infrastructure.

### SB 26 — Privacy: wearable recording devices.
- leginfoId: `202720280SB26` · suggested id: `sb26` · session: 2027–28
- lead author: Sen. Reyes
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB26

> Existing law establishes various rights that a consumer, as defined, has with respect to personal information, including biometric information, a business collected from the consumer. Existing law requires a manufacturer of a connected device, as defined, to equip the device with a reasonable security feature or features that are appropriate to the nature and function of the device, appropriate to the information it may collect, contain, or transmit, and designed to protect the device and any information contained in the device from unauthorized access, destruction, use, modification, or disclosure, as prescribed, subject to certain exceptions.This bill would state the intent of the Legislature to enact legislation to regulate wearable recording devices, including, but not limited to, a wearable recording device’s capability to collect biometric information.

### SB 3 — Digital financial asset transaction kiosks.
- leginfoId: `202720280SB3` · suggested id: `sb3` · session: 2027–28
- lead author: Sen. Blakespear
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB3

> The Digital Financial Assets Law generally regulates digital financial assets and related business activity. The law provides for the regulation of digital financial asset transaction kiosks, as defined, including by prohibiting an operator of a kiosk from accepting or dispensing more than $1,000 in a day from or to a customer via a kiosk, as specified.This bill would repeal those provisions. The bill would instead prohibit a person from, among other things, owning or operating a digital financial asset transaction kiosk in this state. The bill would require the Department of Financial Protection and Innovation to enforce these provisions, as specified, and would authorize the department to impose a civil penalty under certain circumstances.

### SB 31 — Vehicle lien sales: proceeds.
- leginfoId: `202720280SB31` · suggested id: `sb31` · session: 2027–28
- lead author: Sen. Seyarto
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB31

> Existing law establishes the Motor Vehicle Account in the State Transportation Fund and requires moneys in the account, upon appropriation by the Legislature, be expended by the Department of Motor Vehicles and the Department of the California Highway Patrol for the purposes of enforcing laws related to vehicles or the use of highways. Existing law requires a lienholder to comply with specified procedures to conduct a vehicle lien sale. With regards to those procedures, existing law requires that the proceeds of a vehicle lien sale be paid to the lienholder in the amount necessary to discharge the lien and to cover the cost of processing the vehicle, among other requirements. Existing law requires that the balance be forwarded to the Department of Motor Vehicles and requires the balance to be deposited in the Motor Vehicle Account in the State Transportation Fund, as provided. Existing law authorizes any person claiming an interest in the vehicle to file a claim with the Department of Motor Vehicles for any portion of the funds from the lien sale that was forwarded to the department, as provided. Existing law prohibits the Department of Motor Vehicles from honoring any claim unless the claim has been filed within 3 years of the date the funds were deposited in the Motor Vehicle Account.Existing law, the Unclaimed Property Law (UPL), prescribes the circumstances under which certain personal property escheats to the state and governs the disposition of the escheated property. Existing law requires all money received under the UPL to be deposited into the Abandoned Property Account of the Unclaimed Property Fund, which is continuously appropriated for specified purposes. This bill would delete the above-described prohibition against the Department of Motor Vehicles from honoring any claim. The bill would, instead, 3 years after the date the funds were deposited in the Motor Vehicle Account, require the Department of Motor Vehicles to transfer the funds deposited in the Motor Vehicle Account to the Controller and would require the funds to be treated as escheated property in accordance with the UPL. The bill would make the bill’s provisions operative on January 1, 2030. Because this bill would require the balance to be treated as escheated property in accordance with the UPL, and thereby deposited in the Abandoned Property Account of the Unclaimed Property Fund, which is a continuously appropriated fund, the bill would make an appropriation.

### SB 32 — Legislature: constitutional course.
- leginfoId: `202720280SB32` · suggested id: `sb32` · session: 2027–28
- lead author: Sen. Ochoa Bogh
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB32

> Existing law provides for the administration of the constitutional oath of office and seating of Members of the Legislature at the beginning of any regular session of the Legislature. Existing law requires each Member of the Legislature and each designated employee of the Legislature to attend certain orientation courses conducted by the appropriate legislative ethics committees at least once in each biennial session.This bill would require Members and designated employees of the Legislature to attend an orientation course regarding the United States Constitution and the California Constitution, as specified. The bill would require the Legislative Counsel Bureau, in consultation with the Joint Rules Committee, to develop and teach the course, as specified. The bill would authorize Members and designated employees of the legislature to opt out of the course if they are able to demonstrate proficient knowledge of specified topics or if they are licensed to practice law in California.

### SB 33 — Civil Rights Council: membership.
- leginfoId: `202720280SB33` · suggested id: `sb33` · session: 2027–28
- lead author: Sen. Smallwood-Cuevas
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB33

> Existing law, the California Fair Employment and Housing Act (act), establishes the Civil Rights Department (department) under the direction of the Director of Civil Rights, to enforce civil rights laws with respect to housing and employment and to protect and safeguard the right of all persons to obtain and hold employment without discrimination based on specified characteristics or status. Existing law prescribes various functions, duties, and powers of the department, including, among others, to adopt, promulgate, amend, and rescind suitable procedural rules and regulations to carry out the investigation, prosecution, and dispute resolution functions and duties of the department.The act also establishes the Civil Rights Council (council) in the department. Existing law prescribes various functions, powers, and duties of the council, including, among others, to adopt, promulgate, amend, and rescind suitable rules, regulations, and standards relating to specified matters and to create or provide technical assistance to any advisory agencies and conciliation councils that in its judgment will aid in effectuating the purposes of the act and in empowering these entities to study the problems of discrimination and other specified matters. Existing law requires the Governor to appoint the members of the council, subject to confirmation by the Senate.This bill would require the Governor, in making appointments to the council, to make reasonable efforts to ensure that, collectively, the council reflects the racial and ethnic diversity of California and individuals of diverse gender identities. The bill would define “racial and ethnic diversity” to include representation of specified communities. The bill would also require the Governor to strive to appoint members with specified experience or expertise relevant to the mission of the Civil Rights Department.This bill would remove the authority of the council to adopt, promulgate, amend, and rescind suitable rules, regulations and standards, as described above, and would instead assign such authority to the department, as modified. The bill would also revise the council’s authority to instead permit technical assistance to be provided where, in its judgment, the assistance will aid in effectuating the purposes of the act or any law enforced by the department. The bill would authorize the council to meet, upon request, with an employer, employment agency, labor organization, and local governments to identify gaps i

### SB 34 — Crimes: restitution.
- leginfoId: `202720280SB34` · suggested id: `sb34` · session: 2027–28
- lead author: Sen. Ashby
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB34

> The California Constitution entitles the victim of a crime to restitution. Existing law requires the court in each criminal case to order a convicted defendant to pay full restitution to the victim and a separate restitution fine, as specified.This bill would state the intent of the Legislature to enact legislation to provide restitution reform.

### SB 35 — University of California: branch campus of a school of medicine in the County of Kern: feasibility study.
- leginfoId: `202720280SB35` · suggested id: `sb35` · session: 2027–28
- lead author: Sen. Hurtado
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB35

> Existing law establishes the University of California Kern County Medical Education Endowment Fund. Upon appropriation by the Legislature, existing law requires moneys in the endowment fund to be allocated to the University of California to support the annual operating costs for the development, operation, and maintenance of a branch campus of an existing University of California School of Medicine in the County of Kern, and to conduct a feasibility study related to that campus.This bill would require the University of California, on or before January 1, 2029, to complete a feasibility study, and reasonably attempt to consult with local stakeholders, to determine the steps necessary to establish a branch campus of an existing University of California medical school in the County of Kern, and to submit the feasibility study, including detailed findings, recommendations, and an implementation timeline, to the Governor and the Legislature, as provided. The bill would require the feasibility study to include a comprehensive analysis of the requirements, challenges, and opportunities related to establishing a branch campus of an existing University of California medical school in the County of Kern, as provided.

### SB 5 — Vehicles: driving under the influence.
- leginfoId: `202720280SB5` · suggested id: `sb5` · session: 2027–28
- lead author: Sen. Menjivar
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB5

> Existing law prohibits a person from driving a motor vehicle when the person has 0.08% or more, by weight, of alcohol in their blood.This bill would instead prohibit a person from driving a motor vehicle when the person has 0.05% or more, by weight, of alcohol in their blood.The bill would also make other conforming changes.By expanding the scope of an existing crime, this bill would create a state-mandated local program.The California Constitution requires the state to reimburse local agencies and school districts for certain costs mandated by the state. Statutory provisions establish procedures for making that reimbursement.This bill would provide that no reimbursement is required by this act for a specified reason.

### SB 7 — Coastal flooding and erosion.
- leginfoId: `202720280SB7` · suggested id: `sb7` · session: 2027–28
- lead author: Sen. Duncan
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB7

> Existing law establishes the State Coastal Conservancy with prescribed powers and responsibilities for implementing and administering various programs intended to preserve, protect, and restore the state’s coastal areas. This bill would provide that it is the intent of the Legislature to enact subsequent legislation to address coastal flooding and erosion in California.

### SB 9 — Automated license plate recognition systems: oversight.
- leginfoId: `202720280SB9` · suggested id: `sb9` · session: 2027–28
- lead author: Sen. Cervantes
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB9

> Existing law authorizes the Department of the California Highway Patrol to retain license plate data captured by license plate reader technology, also referred to as an automated license plate recognition (ALPR) system, for not more than 60 days unless the data is being used as evidence or for the investigation of felonies. Existing law authorizes the department to share that data with law enforcement agencies for specified purposes and requires both an ALPR operator and an ALPR end user, as those terms are defined, to implement a usage and privacy policy regarding that ALPR information, as specified.This bill would declare the intent of the Legislature to enact legislation to regulate and create guardrails for safety on ALPR surveillance technology and impose oversight of surveillance technology, including, but not limited to, prohibiting the acquisition, possession, and access, or use of, ALPR systems by state and local entities without explicit statutory authorization.

