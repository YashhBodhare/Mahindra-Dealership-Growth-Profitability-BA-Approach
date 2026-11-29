# Mahindra Dealership Project Initiation and Scope

## Business Analyst Step 1

Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.2

Official public car prices with illustrative sales volumes and dealer earnings

This case models 900 deliveries across four hypothetical Mumbai–Thane outlets over three months. Using the named variants and official ex-showroom prices, their vehicle value is ₹137.39 crore. The separate dealer earnings scenario gives ₹3.60 crore profit before tax. Volumes and earnings are assumptions, not reported Mahindra results.

For XUV 3XO AX5 Petrol, the listed car price is ₹9,99,900. The ₹65,000 used later is an assumed amount the dealer retains per sale after direct costs. It is not the car’s selling price. [P1]

### Problem statement

The example business delivers 900 vehicles against an assumed plan of 1,080, leaving a gap of 180 vehicles. Separately, the detailed enquiry sample shows missing follow-up, expired quotes and bookings past their promised dates. Management needs to understand which customer and process issues warrant action, and which changes could improve completed sales and profit.

The sales gap is a reason to investigate. The sample issues do not prove why the group missed its plan or that all 180 sales could be recovered.

### Business objective

Improve completed vehicle sales while protecting the amount earned from each sale and the profit remaining after dealership expenses.

### How to read the OPP codes

OPP means sales opportunity: one customer’s specific purchase enquiry. OPP005 identifies sample enquiry 005; OPP007 identifies sample enquiry 007. Repeated calls about the same purchase stay under the same code. A designated next action is the selected next task, with an owner and due date.

### BA objective for Step 1

Define the problem and scope, identify the people and records needed, and plan how to validate the causes. The first detailed investigation focuses on the XUV 3XO enquiry-to-delivery process.

### Decision needed from the business sponsor

Confirm the investigation boundary, process owner and access to evidence. System changes, spending and a pilot launch require later decisions.

## Official car prices and sample sales value

The car prices below were checked on Mahindra’s official Indian website on 28 November 2026. Each row names the priced variant. These are indicative ex-showroom prices, not a final Mumbai–Thane on-road quotation. Price sources P1 to P5 are listed at the end. [S9]

Only the volumes are simulated. For this calculation, every vehicle in a row uses that row’s benchmark variant and listed price. An actual dealership would sell a mix of configurations and invoice prices.

| Model and named variant | Price per car | Units | Value ₹ crore |
| --- | --- | --- | --- |
| XUV 3XO AX5 Petrol [P1] | ₹9,99,900 | 300 | 29.997 |
| Scorpio N Z8S Petrol 2WD [P2] | ₹17,78,834 | 240 | 42.692 |
| XUV 7XO AX7L Diesel AWD [P3] | ₹25,94,000 | 180 | 46.692 |
| Thar OG AXT Diesel 2WD MT [P4] | ₹10,32,000 | 120 | 12.384 |
| Bolero B6 Diesel [P5] | ₹9,37,000 | 60 | 5.622 |
| Total | - | 900 | 137.387 |

### Two different calculations

Car sales value: 300 XUV 3XO AX5 Petrol vehicles × ₹9,99,900 per car = ₹29,99,70,000, or ₹29.997 crore.

Dealer contribution example: 300 vehicles × ₹65,000 assumed retained amount per car = ₹1,95,00,000, or ₹1.95 crore. This is an assumption about dealer earnings after direct costs; it is not a selling price.

The ₹137.39 crore total is the value of the sample vehicles at public list prices. It is not verified dealer accounting revenue or profit. Tax treatment, discounts, rebates and recognized income require dealer finance records.

The premium SUV benchmark is now the currently listed XUV 7XO. The earlier BDM files retain their original historical model references. [P3]

## Illustrative dealer earnings and profit

Public car prices do not establish dealer profit. The retained amounts below are teaching assumptions after vehicle acquisition and direct selling costs, including any recognized related net income. Actual dealer purchase costs, incentives and margins have not been verified. [S7]

| Model or expense | Assumed per car | Total ₹ crore |
| --- | --- | --- |
| XUV 3XO contribution for 300 vehicles | ₹65,000 | 1.95 |
| Scorpio N contribution for 240 vehicles | ₹1,10,000 | 2.64 |
| XUV 7XO contribution for 180 vehicles | ₹1,20,000 | 2.16 |
| Thar OG contribution for 120 vehicles | ₹95,000 | 1.14 |
| Bolero contribution for 60 vehicles | ₹50,000 | 0.30 |
| Total contribution before shared expenses | - | 8.19 |
| Less operating overhead such as staff rent and administration | - | 3.90 |
| Less depreciation | - | 0.24 |
| Less finance cost | - | 0.45 |
| Illustrative profit before tax | - | 3.60 |

₹8.19 crore assumed contribution − ₹3.90 crore overhead − ₹0.24 crore depreciation − ₹0.45 crore finance cost = ₹3.60 crore illustrative profit before tax. Income tax is not modelled.

This earnings model is separate from the public price calculation. The earlier invented vehicle purchase costs have been removed; dealer accounting revenue and acquisition cost remain unverified until finance supplies them.

### What the sales gap means

The assumed quarterly plan is 1,080 deliveries. The scenario shows 900, leaving 180 fewer deliveries, or 16.7% below plan. The BA must validate the plan and examine customer demand, fit, follow-up, finance and stock constraints.

The gap does not establish 180 lost customers or a recoverable profit amount. A change must be supported by evidence about the affected opportunities and its additional costs.

## Evidence behind the proposed investigation

Two separate datasets support this case: the larger business scenario describes the group’s scale; the original 80-record enquiry sample demonstrates how the BA investigates individual cases. The 80 records are not the group’s total enquiries, and their 16 deliveries do not reconcile to the separate 900-unit scenario. [S3, S4, S7]

### What the 80 enquiry records represent

The constructed CRM sample, labelled SYNTHETIC_OPERATIONS, has a cutoff of 28 November 2026 at 00:00 IST. Sixty of its 80 purchase enquiries have a full 30-day observation window; 16 of those reached delivery within that window. The example rate is 16 ÷ 60 = 26.7%. The other 20 are too recent for that calculation. [S3]

| Observed record gap | Cases | What the BA must verify |
| --- | --- | --- |
| Booking past its promised delivery date | 5 | Actual handover, record accuracy and outstanding dependencies |
| No first attempt after the proposed response window | 4 | Routing, staff availability and whether a response was logged |
| Missing or overdue designated next action | 19 | Actual customer contact, task ownership and the next decision |
| Expired quote on an open Quote sent opportunity | 5 | Current terms, customer intent and quote version rules |
| Distinct opportunities affected across these gaps | 26 | One work item per opportunity, retaining all relevant issue flags |

The four gap categories overlap. Their counts total 33 issue flags across 26 distinct opportunities. Adding the category counts would overstate the number of customers requiring review. [S4]

### Example of a follow up gap

OPP007 has an expired quotation and no designated next action. Assigning a follow-up task would address one gap. Sales must also confirm the customer’s buying plans and establish current quotation terms. [S2, S4]

### Example of a delivery status gap

OPP005 shows approved finance and allocated stock but remains Booked after its promised date. The BA must check handover records and speak with the delivery owner before deciding whether delivery failed, another dependency remains or the status needs updating. [S2, S4]

## Scope of the BA work

The business overview covers the hypothetical four-outlet group and five model groups. The first detailed BA investigation is narrower: the XUV 3XO enquiry-to-delivery process in one pilot operating unit. It is the highest-volume model in the invented scenario, and the existing BDM records provide a starting case sample. The sponsor must validate this initial focus.

The process starts when an enquiry is received and its original time is recorded. It ends with confirmed vehicle handover or a recorded lost or cancelled outcome. Test drives, quotations, booking, finance and stock handoffs fall within this boundary.

| Process area | Work included in the BA investigation |
| --- | --- |
| Enquiry receipt and assignment | Validate duplicate handling, the first-response clock, owner assignment and absence cover. |
| Qualification and test drive | Understand customer needs, purchase timing, appointment outcomes and rescheduling. |
| Follow up | Validate the designated next action, due date, completion outcome and escalation. |
| Quotation and booking | Validate current quote versions, validity, booking evidence and cancellation handling. |
| Finance stock and delivery | Confirm dependency ownership, promised dates, actual handover and status updates. |
| Records and measurement | Agree record keys, event evidence and consistent definitions for delivery and contribution. |

### Work outside the current scope

- Running paid campaigns, setting vehicle prices or authorizing broad discounts.
- Purchasing stock, approving customer credit or changing the manufacturer’s production processes.
- Replacing the full CRM, building integrations or rolling changes out across a dealer network.
- Launching the reminder pilot or claiming a measured sales or profit improvement.

### What is produced at this step

Step 1 produces this document, the illustrative business baseline and initial stakeholder, question, decision and source registers. Detailed current and future process maps, the Business Requirements Document and testing assets follow after scope confirmation. HubSpot remains a BDM reference; the current CRM and solution choice need validation. [S1]

## People and responsibilities

The roles below are proposed for validation. Yash Bodhare prepared this artifact. Dealership representatives have not yet been named or recorded as having approved the scope.

| Role | Responsibility in this investigation |
| --- | --- |
| Dealer commercial lead or sponsor | Confirm the business need, scope, process owner, resources and eventual success targets. |
| Sales manager | Validate day-to-day enquiry handling, owner cover, follow-up rules and escalation. Proposed process owner. |
| Sales consultants | Explain actual customer conversations, task recording, test drives, quotes and workload. |
| Finance coordinator | Explain customer finance documents, approval stages and the handoff back to sales. |
| Finance controller | Validate transaction contribution, discounts, costs, cancellations and reversals. |
| Inventory and delivery coordinator | Verify allocation, readiness, promised dates, actual handover and order status. |
| CRM administrator or IT representative | Confirm the system in use, available records, permissions, logging and change constraints. |
| Data analyst | Check record links, event timing, denominators and the proposed measurement definitions. |
| Customer representative and marketing lead | Validate buying and communication needs through research authorized by the business. |
| Business Analyst Yash Bodhare | Organize validation, document scope and findings, maintain questions and record review decisions. |

### How responsibility will be confirmed

The sponsor should nominate one process owner. Each function should identify a representative who can confirm its facts and rules. Sales retains an accountable owner for each customer opportunity while finance, inventory and delivery own their specific dependencies.

The stakeholder register records the proposed roles, evidence they should provide and their current confirmation status. Functional review confirms the accuracy of the relevant process facts; the sponsor confirms the investigation boundary.

## Documents needed and how the BA will use them

The sales overview shows the size of the business. The BA then needs records that connect those totals to customer decisions and operational work. Each source below answers a different question.

| Document or record | What the BA needs to establish |
| --- | --- |
| Sales summary by model and outlet | How many vehicles were delivered, in which period, and how the total compares with the agreed plan. |
| Finance statement and transaction costs | How revenue, direct costs, contribution, overhead and profit reconcile. Which values are missing or assumed. |
| CRM enquiries activities and tasks | Who owns each purchase case, what contact took place and which next action is due. |
| Quotations and booking records | Which offer was current, when it expired and what the customer accepted or cancelled. |
| Finance stock and handover records | Which dependency held up a booking and when the vehicle was actually handed over. |
| Staff calendar and operating rules | When staff are available, how responsibilities transfer and which response or escalation rules apply. |

### How the investigation becomes BA documentation

1. **Confirm the business need.** Use the sales and finance summaries to validate the problem and scope. Record agreed objectives, assumptions and the people responsible.
2. **Understand the current process.** Interview staff and walk through actual cases. Produce the current process map and a gap analysis supported by records.
3. **Agree an improvement and its requirements.** Compare feasible changes, describe the future process and prepare the Business Requirements Document. Add functional or system requirements when a selected change needs them.
4. **Define how the change will be accepted.** Link requirements to acceptance criteria and user testing. Measure sales, contribution, total change costs and profit after implementation.

These are planned stages. This Step 1 document does not claim that interviews, requirements approval, testing or a pilot have already taken place.

## Success measures and operating limits

The measures below are proposals for review. Live baselines and numerical improvement targets must be agreed after checking actual records. The inherited 30-minute response target and staffed calendar are BDM assumptions awaiting confirmation. [S3]

| Measure | Proposed definition | Validation owner |
| --- | --- | --- |
| Timely first attempt | Among enquiries whose response window has elapsed, the percentage with a first attempt within the agreed staffed-time limit. | Sales manager |
| Next action coverage | Open contactable opportunities with a valid designated next task and due time ÷ all open contactable opportunities. | Sales manager |
| Delivery on promise | Among eligible orders due in the review period, the percentage handed over by the original agreed date. Retain original dates and agree cancellation treatment. | Delivery owner |
| Delivery within 30 days | Among enquiries with a complete 30-day observation window, the percentage delivered within 30 days of original receipt. | Data analyst |
| Contribution and profit | Track delivered transaction contribution and profit before tax separately. Include the cost of a proposed change once, and use equivalent periods and populations for comparisons. | Finance controller |

Transaction contribution is the amount left from a vehicle sale and related net income after the vehicle purchase cost and direct selling and delivery costs. Finance must validate incentives, discounts and reversals. Fixed overhead is excluded, so contribution is not net profit. Missing financial inputs remain missing. [S3]

### Main assumptions and risks

- The sample may differ from daily practice. Validate the process against authorized records and staff walkthroughs.
- Old statuses or incomplete activity logs may create apparent service failures. Reconcile records before assigning a cause.
- Extra reminders may add work without solving capacity or handoff problems. Review staff capacity and escalation before proposing automation.
- Access to people, operational records and customer contact permission is a dependency. The sponsor must arrange it before validation can be completed.

### Budget and timing

No implementation budget or delivery schedule is approved in this step. The BDM pilot contains planning assumptions that require separate review. The business must confirm available effort, cost limits and timing before committing to a change. [S6]

## Completion and review decision

The document and initial registers are prepared. Step 1 remains open for business validation. Preparing the artifacts does not record stakeholder agreement.

| Completion check | Current status |
| --- | --- |
| Problem statement and proposed scope are documented | Prepared for review |
| Sponsor process owner and functional representatives are named | Awaiting confirmation |
| Evidence access and validation responsibilities are agreed | Awaiting confirmation |
| Measures and the method for setting targets are reviewed | Awaiting confirmation |
| Scope decision conditions and unresolved items are recorded | Awaiting business review |

### Decision record

The sponsor’s review should record one outcome: agree the investigation scope, agree it with stated conditions, or request revision. Include the reviewer, date, rationale and owner for every condition. No sponsor approval has been recorded.

After confirmation, the next BA task is to validate and map the current enquiry-to-delivery process, including exception paths and handoffs, before designing a future process.

### Terms used in this document

- **Opportunity.** One distinct customer purchase intent. Repeated contact about that intent remains part of the same opportunity.
- **Designated next action.** The selected next task for an open opportunity, with an owner and due time.
- **CRM.** Customer relationship management system, used to record customers, sales work and outcomes.
- **BRD and UAT.** Business Requirements Document and User Acceptance Testing. These are later BA deliverables.

### Project sources

[S1] BDM Step 4 role handoff. Proposed BA responsibilities and acceptance examples.

[S2] BDM Step 4 recommendation. Gap interpretation and worked opportunity cases.

[S3] BDM Step 3 metric definitions and source metrics. Sample counts, timing and contribution basis.

[S4] BDM Step 4 diagnosis. Gap counts, overlap and opportunity identifiers.

[S5] BDM Step 3 data dictionary. Initial record and field definitions.

[S6] BDM Step 4 pilot brief. Proposed trial and unapproved planning assumptions.

[S7] Mixed evidence baseline. Public-price vehicle values and separate assumed dealer earnings; volumes remain simulated.

[S8] Earlier showroom presentation. Reference for a clear model-by-model sales and contribution structure; its numbers are not reused.

[S9] Official Mahindra price register. Named variants, listed ex-showroom prices, source URLs and verification date.

Exact project paths and evidence status are recorded in source_register.csv.

## Verified Indian price sources

The following public manufacturer pages were checked on 28 November 2026. The document uses the exact named variants and displayed prices below. Final invoice prices remain subject to the applicable configuration, location and the manufacturer’s price terms.

### P1 XUV 3XO AX5 Petrol

Listed ex-showroom price ₹9,99,900. Source Mahindra XUV 3XO variant selection.

[Open official Mahindra source](https://auto.mahindra.com/own-online/variant-selection?isUpdate=true&pid=X3XOM104818095849)

### P2 Scorpio N Z8S Petrol 2WD

Listed ex-showroom price ₹17,78,834. Source Mahindra Scorpio N variant selection.

[Open official Mahindra source](https://auto.mahindra.com/own-online/variant-selection?pid=SCNM098718082261)

### P3 XUV 7XO AX7L Diesel AWD

Listed ex-showroom price ₹25,94,000. Source Mahindra XUV 7XO variant selection.

[Open official Mahindra source](https://auto.mahindra.com/own-online/variant-selection?pid=X7XO)

### P4 Thar OG AXT Diesel 2WD MT

Listed ex-showroom price ₹10,32,000. Source Mahindra Thar prices and variants explained.

[Open official Mahindra source](https://auto.mahindra.com/blog/mahindra-thar-prices-and-variants-explained.html)

### P5 Bolero B6 Diesel

Listed ex-showroom price ₹9,37,000. Source Mahindra Bolero variant selection.

[Open official Mahindra source](https://auto.mahindra.com/own-online/variant-selection?pid=BOL)

### What still requires a dealer quote

These benchmarks are not final Mumbai–Thane on-road offers. Obtain a dated written quote for the exact configuration, registration, insurance, accessories and discounts before using an actual customer price.

## Source navigation

- [S1 BDM role handoff](../../../bdm/step-04/docs/role_handoff.md)
- [S2 BDM recommendation](../../../bdm/step-04/docs/bdm_recommendation.md)
- [S3 Metric definitions and source metrics part 1](../../../bdm/step-03/docs/metric_definitions.md)
- [S3 Metric definitions and source metrics part 2](../../../bdm/step-03/validation/source_metrics.json)
- [S4 BDM diagnosis](../../../bdm/step-04/data/diagnosis.json)
- [S5 CRM field dictionary](../../../bdm/step-03/docs/data_dictionary.csv)
- [S6 BDM pilot brief](../../../bdm/step-04/docs/pilot_brief.md)
- [S7 Mixed public price and illustrative operations baseline part 1](../../../ba/step-01/data/illustrative_business_scenario.json)
- [S7 Mixed public price and illustrative operations baseline part 2](../../../ba/step-01/data/model_sales_and_contribution.csv)
- [S7 Mixed public price and illustrative operations baseline part 3](../../../ba/step-01/data/profit_calculation.csv)
- [S8 Earlier showroom presentation reference](../../../ba/step-01/docs/reference_structure.md)
- [S9 Official Mahindra Indian price sources](../../../ba/step-01/data/official_price_register.csv)
