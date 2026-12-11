# Bill Watch tasks for 2026-12-11

Python has already applied every status, stage, hearing and final-action change from official records, and written today's readout skeleton. Your job is only the judgment work below.

## B. Candidate bills to triage (17 of 17 pending, highest-scoring first)

Every new bill is listed here, so many will be off-topic. For each, decide `include` or `exclude` by following tracker/inclusion_rules.md exactly. Read it first, including its calibration examples: they are the site owner's own decisions. Mental health is read broadly there (care, AI and technology, the legal system, and people's safety, rights, belonging and basic security). When unsure, include and rate Low.

For every `include`, add a full bill entry to data.json, or verify/update the existing entry without duplicating it (all fields in the schema; status/stage as given below; `updatedAt` today; sources must include the official page) and add it to today's readout. Bills not yet heard can have short impact text; say what is known.

Record EVERY decision in tracker/decisions.json as a JSON list: [{"leginfoId": "...", "version": "exact version below", "measure": "AB 1", "decision": "include"|"exclude", "reason": "short"}]. Anything you don't decide stays queued for the next run.

### AB 66 — Public assistance.
- leginfoId: `202720280AB66` · suggested id: `ab66` · session: 2027–28
- version: `20270AB6699INT`
- lead author: Asm. DeMaio
- status: Introduced (stage 1) · matcher score 9.0 (medium) · suggested topics: -
- why flagged: 'mental health' in digest; 'homeless' in digest
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB66

> Existing law establishes various public assistance programs to provide protection, care, and assistance to the people of the state who are in need of those services.This bill would state the intent of the Legislature to enact legislation that would impose mandatory work requirements for public assistance recipients and require citizenship for welfare eligibility, as provided. The bill would state that the measure would also allow homelessness programs to establish substance abuse and mental health requirements.

### AB 74 — Pupil instruction: democracy.
- leginfoId: `202720280AB74` · suggested id: `ab74` · session: 2027–28
- version: `20270AB7499INT`
- lead author: Asm. Jackson
- status: Introduced (stage 1) · matcher score 1.5 (medium) · suggested topics: screening
- why flagged: 'depression|anxiety disorder' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB74

> Existing law establishes the Instructional Quality Commission and requires the commission to, among other things, recommend curriculum frameworks to the State Board of Education.This bill would require the commission, when the state board next revises the history-social science curriculum framework on or after January 1, 2028, to consider including in that framework recommendations for school districts, county offices of education, and charter schools to provide annual, developmentally appropriate lessons that include an emphasis on civic engagement, civic discord, and the key components of preserving democracy and its vital institutions, as provided, for each grade level served.

### AB 63 — Black Health and Human Services Navigator.
- leginfoId: `202720280AB63` · suggested id: `ab63` · session: 2027–28
- version: `20270AB6399INT`
- lead author: Asm. Jackson
- status: Introduced (stage 1) · matcher score 1.0 (medium) · suggested topics: crisis
- why flagged: 'crisis (?:stabilization|intervention|lin' in body
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB63

> Existing law establishes the Department of Health Care Access and Information and requires the department to, among other things, maintain a Health Professions Career Opportunity Program that implements programs at colleges and universities selected by the department and includes pipeline programs that provide comprehensive academic enrichment, career development, mentorship, and advising to support students from underrepresented regions and backgrounds to pursue health careers.This bill would require the department to develop criteria for a specialty certificate program and specialized training requirements for a Black Health and Human Services Navigator certification, as specified. The bill would require the department to collect and regularly publish data, not less than annually, including, but not limited to, the number and corresponding demographic information of individuals certified as, and the number of individuals who are actively employed as, a Black Health and Human Services Navigator. The bill would make these provisions subject to an appropriation by the Legislature.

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

### SB 40 — Connected consumer products.
- leginfoId: `202720280SB40` · suggested id: `sb40` · session: 2027–28
- version: `20270SB4099INT`
- lead author: Sen. Weber Pierson
- status: Introduced (stage 1) · matcher score 0.0 (medium) · suggested topics: -
- why flagged: 
- official page: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB40

> Existing law generally regulates businesses, including by requiring a manufacturer of a connected device, as defined, to equip the device with a reasonable security feature or features, as specified.This bill would state the intent of the Legislature to enact subsequent legislation relating to connected consumer products.

