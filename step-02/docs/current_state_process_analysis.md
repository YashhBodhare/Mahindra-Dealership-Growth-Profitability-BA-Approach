# Mahindra Dealership Current State Process Analysis

**Business Analyst Step 2**

Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0

For the proposed dealership sponsor, sales manager and process owners

We will establish how XUV 3XO purchase enquiries move through contact, qualification, quotation, booking and delivery in one pilot operating unit serving Mumbai–Thane. This document provides two process maps, the records to check and four worked cases for the review.

### Problem statement

The shared business scenario delivers 900 vehicles against an assumed three-month plan of 1,080. Separately, the enquiry sample shows missed follow-up, expired quotations and bookings past their promised dates. We need to understand what actually happens at each handoff before choosing a process or system change.

The 180-unit gap is a reason to investigate. The sample does not establish its cause or a recoverable sales or profit amount.

### Business objective

Improve completed sales while protecting contribution per vehicle and the profit remaining after dealership expenses.

### Objective of this BA step

Document the current journey, responsible roles, data and exception paths; identify which statements need evidence; and prepare a review that can establish an agreed current-process baseline. The maps are reference models derived from the BDM records. Staff confirmation remains pending.

### Codes and terms used in this document

**OPP.** A sales opportunity for one customer’s purchase intent. OPP005 and OPP007 are sample enquiry IDs. Repeat calls stay under the same opportunity.
**QUO and ORD.** Quotation and order record IDs. QUO007 means quotation 007; ORD005 means order 005. These records link back to the customer opportunity.
**P01 to P11.** Process step IDs used in the maps and process register. They identify work, not customers.
**AS IS.** How the business currently works. This draft becomes a validated AS IS baseline only after process owners check it against actual practice.
**Next action.** A specific task with an owner and due date. A task is separate from the quotation, booking and actual delivery evidence.

## Business and financial context

The group overview covers four hypothetical outlets over one illustrative three-month period. Prices below are official Mahindra Indian ex-showroom benchmarks for the named variants, checked on 28 November 2026. Units and dealer contribution remain teaching assumptions. [E01, E10]

| Named benchmark variant | Car price INR | Units | Contribution per car INR | Total contribution ₹ crore |
|---|---|---|---|---|
| XUV 3XO AX5 Petrol | ₹9,99,900 | 300 | ₹65,000 | 1.95 |
| Scorpio N Z8S Petrol 2WD | ₹17,78,834 | 240 | ₹1,10,000 | 2.64 |
| XUV 7XO AX7L Diesel AWD | ₹25,94,000 | 180 | ₹1,20,000 | 2.16 |
| Thar OG AXT Diesel 2WD MT | ₹10,32,000 | 120 | ₹95,000 | 1.14 |
| Bolero B6 Diesel | ₹9,37,000 | 60 | ₹50,000 | 0.30 |
| Total | — | 900 | — | 8.19 |

The 900 vehicles have ₹137.39 crore listed-price vehicle value. This is not tax-exclusive dealer accounting revenue. Actual revenue and vehicle acquisition costs require finance records.

### Contribution and profit are separate

For XUV 3XO AX5 Petrol, ₹9,99,900 is the car-price benchmark. The ₹65,000 is assumed dealer contribution after vehicle acquisition and direct costs, including recognized related net income. It is the amount used for the earnings example. Profit before tax below is the remainder after the stated expenses; income tax has not been deducted.

| Earnings calculation for the same three months | ₹ crore |
|---|---|
| Assumed transaction contribution | 8.19 |
| Less operating overhead | 3.90 |
| Less depreciation | 0.24 |
| Less finance cost | 0.45 |
| Illustrative profit before tax | 3.60 |

The separate 80-enquiry process example has 60 enquiries with a full 30-day window and 16 deliveries in that window: 16 ÷ 60 = 26.7%. Their contribution is ₹9,20,000, averaging ₹57,500. These sample results do not reconcile to the 900 group deliveries. [E05, E07]

## Reference process from enquiry to booking

Boxes show activities and diamonds show decisions. The roles inside the boxes are proposed responsibilities to validate. This map follows the BDM reference sequence, including the test-drive path. [E03, E04]

![Reference process map](../diagrams/map_enquiry.svg)

Confirm permission rules, no-response handling, whether test drives are mandatory, and how missed appointments are managed. The current stage is a snapshot; it does not prove every prior step was completed.

## Reference process from booking to delivery

Finance and stock checks have different owners. Their actual timing may overlap or start before booking. Recorded readiness still requires actual handover evidence before the opportunity is treated as Delivered. [E03, E04, E08]

![Reference process map](../diagrams/map_delivery.svg)

The cancellation path applies while a booking is open. Confirm any further documentation or preparation checks with the owners. Missing financial inputs are a separate economics issue; preserve the actual handover date.

## Activities roles and handoffs to validate

Each row links the reference activity to the person who should explain it and the evidence that demonstrates its outcome. The full register also records triggers, inputs, exceptions and open-question IDs.

| Step | Activity | Proposed role | Output to check |
|---|---|---|---|
| P01 | Record enquiry and intent | Sales consultant | Customer and opportunity IDs, original timestamp, owner and permission |
| P02 | Attempt contact | Sales consultant | Attempt outcome and separate two-way conversation |
| P03 | Qualify needs and timing | Sales and customer | Budget, usage, needs and purchase horizon |
| P04 | Arrange and record test drive | Sales and drive coordinator | Appointment, attendance and customer feedback |
| P05 | Maintain quotation terms | Sales consultant | Dated quote, validity and current quote ID |
| P06 | Record buying decision | Customer and sales | Proceed, later timing or a recorded loss reason |
| P07 | Create booking and promise | Sales consultant | Order linked to quote with promised date |
| P08 | Confirm funding | Finance coordinator | Approval or payment evidence and pending items |
| P09 | Confirm vehicle readiness | Inventory and delivery | Allocation and preparation evidence |
| P10 | Confirm handover | Delivery coordinator | Actual date and handover evidence |
| P11 | Reconcile delivery and earnings | Sales and finance | Delivered record and complete contribution or explicit missing inputs |

### Validate every handoff

Ask what is sent to the next role, which record links it to the same opportunity, who accepts responsibility and how completion is evidenced. An owner code or status label alone cannot answer those questions. H01 to H08 in the handoff register organize these checks.

## Sample findings and worked cases

These findings are reproduced from the original synthetic sample at 28 November 2026, 00:00 IST. They establish record patterns for the exercise, not confirmed causes in a real dealership. [E05, E06]

| Record pattern | Cases | What must be checked |
|---|---|---|
| Bookings past promised delivery | 5 | Actual handover status and the specific remaining dependency |
| No first attempt after proposed target | 4 | Routing staff availability and whether a contact was logged |
| Missing or overdue next actions | 19 | Seven missing plus 12 overdue tasks; confirm actual contact and next decision |
| Expired quotes in open Quote sent stage | 5 | Current offer version terms and customer buying plans |
| Distinct opportunities across the gaps | 26 | The categories overlap; 33 flags do not mean 33 customers |

### OPP005 has readiness statuses but no recorded handover

Finance is Approved and stock Allocated. Order ORD005 is still Booked, with a promised date of 23 October and no actual delivery date. Its next task is scheduled for 30 November. Check handover evidence, documentation and customer availability; do not infer a stock or finance shortage from this record.

### OPP007 has two separate gaps

Quote QUO007 expired on 19 October and there is no designated next action. Confirm the customer’s buying plans, establish current quotation terms and agree the next task. Adding a task does not renew the quote.

### OPP004 and OPP016 show different checks

OPP004 has finance documents and allocation pending; its promised date is 21 October. OPP016 remains New without a first attempt, even though a task exists for 28 November at 11:00. A future task does not resolve a missed initial response. The full source joins are supplied in the case walkthrough JSON.

## Validation plan and required documents

Reviews VR01 to VR05 below are planned activities. Names, actual dates, statements and decisions remain blank until a review occurs. The sponsor first needs to confirm the unit, participants and authorized records. [E02, E09, E11]

| Review | Participants to confirm | Documents or examples | Expected result |
|---|---|---|---|
| VR01 Scope and baseline | Sponsor and data analyst | Sales plan, actual outlet/model deliveries and access rules | Confirm the boundary and genuine business gap |
| VR02 Enquiry through quote | Sales manager, consultants and CRM administrator | A normal journey plus missed-response, task and expired-quote cases | Correct map one and the contact, task and quote rules |
| VR03 Booking and handover | Finance coordinator; inventory and delivery coordinator | A pending booking and a ready booking plus actual handover evidence | Correct map two and identify dependency ownership |
| VR04 Finance reconciliation | Finance controller and data analyst | Delivered costs, reversals and a same-period expense statement | Agree contribution, profit and missing-input treatment |
| VR05 Combined review | Sponsor, process owners and BA | Updated maps, answers and unresolved differences | Record the review decision with conditions and owners |

### Questions carry forward from Step 1

Q01 to Q12 retain their original IDs and remain open. The Step 2 question register adds the process walkthrough needed for each answer. No invented interview response has been used to close a question.

### Use evidence before selecting a cause

A missing task can reflect missed work, unrecorded contact, workload or an inactive purchase. An overdue booking can reflect a dependency or a stale delivery status. Capture the participant’s explanation, check the linked record and retain competing explanations until the evidence resolves them.

The evidence request register ER01 to ER10 specifies each record, provider and question. The walkthrough and review-decision templates are ready for use. No live meeting or customer contact is recorded.

## Measurement and review decision

| Measure | Definition for this review | Owner to confirm |
|---|---|---|
| Delivered units | Count actual handovers in a stated delivery period by outlet and model. Compare with the same-period agreed plan. | Delivery owner and data analyst |
| Delivered conversion | Delivered within 30 days of original enquiry divided by all enquiries with a full 30-day window. Keep the 20 recent sample enquiries outside the denominator. | Sales manager and data analyst |
| Response and next action | Measure the first attempt separately from the conversation. Review missing tasks, overdue tasks and current quote validity separately. | Sales manager |
| Contribution | Reconcile delivered realization less vehicle cost plus recognized incentives and net ancillary income less variable selling and delivery costs. | Finance controller |
| Profit before tax | Deduct same-period overhead, depreciation and finance cost from contribution. Preserve unknown actual inputs. | Finance controller |

The 30-minute target, Monday–Saturday 10:00–19:00 calendar and seven-day stage review are inherited proposals. Confirm the actual roster, holidays, response definition and escalation rule before treating these as dealership policy. [E04, E07]

### Completion criteria

- The sponsor confirms the unit, process owner and evidence access.
- Process owners check the normal route, exceptions and handoffs against records.
- The analyst records map corrections, answered questions and unresolved differences.
- Finance and the data analyst confirm definitions, periods and missing-input treatment.
- An authorized reviewer records agreement, agreement with conditions, or revision required.

### Current decision status

The Step 2 document, maps and supporting registers are prepared. The current-process business baseline remains open for validation; no stakeholder sign-off is recorded. After the review, use the agreed gaps to analyze causes and feasible changes before preparing the future process and detailed requirements.

## Sources and supporting files

The evidence classes matter: public prices support price references; teaching assumptions support the group example; synthetic records support the case calculations; and BDM rules supply a reference flow. Actual practice still requires process-owner confirmation.

| Source | Project record | Use |
|---|---|---|
| E01 | Shared business context | Four outlets, 900 units, earnings and the separate original sample |
| E02 | BA Step 1 initiation and scope | Boundary, objectives and the current-process next action |
| E03 and E04 | BDM stage rules and playbook | Reference stages, responsibilities and exception handling |
| E05 and E06 | Original CRM sample and diagnosis | Reproducible case facts, counts and linked records |
| E07 and E08 | Metric contract and role handoff | Denominators, financial definitions and behavior to validate |
| E09 and E11 | Step 1 questions and stakeholders | Open questions, proposed roles and evidence providers |
| E10 | Official Mahindra price register | Named variants, URLs and the 28 November 2026 check date |

### What is supplied in the Step 2 folder

- Two editable process maps in one diagrams.net file, with SVG copies for review.
- Process and handoff registers linked to source IDs and Step 1 questions.
- Evidence requests, validation questions, gap hypotheses and review-status registers.
- Four source-linked case walkthroughs and blank stakeholder review templates.
- A readable analysis and reproducible checks; exact source paths and statuses are in source_register.csv.

### How to use this step

Start with the problem and definitions, then follow the two maps and compare the worked cases. Use the registers to plan actual walkthroughs. Save the reviewer’s corrections and decision before calling the process validated. Detailed requirements, CRM configuration and pilot execution are later activities.
