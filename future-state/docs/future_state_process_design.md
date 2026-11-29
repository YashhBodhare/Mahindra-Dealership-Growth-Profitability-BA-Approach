# Mahindra Dealership Future State Process Design

**Proposed Enquiry to Delivery Process**

Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0

For dealership sales, finance, inventory and delivery stakeholders

The proposed process gives each purchase opportunity an accountable owner, a relevant next action and a clear evidence trail from first contact to delivery. It addresses the recorded gaps through defined responsibilities and controls. Business rules and implementation choices remain subject to review.

### Problem statement

The sample contains enquiries with no recorded first attempt, missing or overdue follow-up tasks, expired quotations and bookings past their promised delivery dates. These issues can leave customer decisions and delivery commitments unattended. Their causes require confirmation through records and stakeholder review.

### Business objective

Improve completed vehicle sales while protecting dealer contribution and earnings. The illustrative business context covers four Mumbai–Thane outlets, 900 deliveries against a plan of 1,080, and ₹3.60 crore profit before tax over three months. These group figures are separate from the detailed enquiry sample. [E01]

### Design objective and scope

Define the proposed XUV 3XO enquiry-to-delivery process for one pilot operating unit. Show the roles, decisions, evidence, exceptions and measurements needed to address the five recorded gaps. Detailed model and cost comparison belongs to Data Analysis; marketing proposals use validated findings.

### Reading the process references

**OPP.** A customer purchase opportunity. OPP007 identifies purchase enquiry 007; it is not a vehicle model or process activity.
**P and F.** P01 to P11 identify the current-process reference activities. F01 to F13 identify activities in this proposed future process.
**G and requirements.** G identifies a recorded gap. BR, SR, FR and NFR identify candidate business, stakeholder, functional and nonfunctional requirements.
**AC A and E.** AC identifies a draft acceptance example, A a design assumption for review and E an evidence source. AS IS means the current process; TO BE means the proposed future process.

Status: proposed for business review. The current-process reference and 14 candidate requirements remain unapproved. The maps are activity and decision flows with role labels. [E17, E20, E21]

## Process changes and their purpose

The fixed sample cutoff is 28 November 2026 at 00:00 IST. The five gap categories contain 33 issue flags across 26 distinct opportunities; a single case can carry several issues. The design keeps every issue visible while assigning one primary action. [E05, E06]

| Gap and sample cases | Proposed change | Main activities |
|---|---|---|
| G01  5 overdue bookings | Separate dependencies, promise history and actual handover; review apparently ready bookings. | F07 to F11 |
| G02  4 unattempted enquiries | Record actual first contact attempts and review ownership against an agreed response calendar. | F01, F02, F13 |
| G03  7 missing next actions | Maintain a designated open task with a clear purpose, owner and due date. | F05, F06, F13 |
| G04  12 overdue next actions | Review overdue work using actual contact and completion evidence; retain task changes. | F06, F13 |
| G05  5 expired open quotations | Check current matched terms independently of task status and retain quote history. | F04, F05, F13 |

### Process controls before tool selection

Sales maintains the customer record and next action. Finance and inventory provide their own readiness evidence. The sales manager reviews uncovered work and commitments. These responsibilities can be assessed using existing tools before selecting configuration changes or additional automation.

Reminders alone cannot establish customer intent, refresh quotation terms or prove handover. The proposed workflow combines recording controls with review by the people responsible for the work.

### Business rules requiring agreement

The response calendar, exception-review cadence, permission rules, test-drive exceptions and status-change authority require confirmation. The design also proposes separating actual handover from financial completeness; that change needs explicit finance and process-owner review. [A01 to A07]

## Enquiry and customer decision

Boxes show activities and diamonds show decisions. The principal path follows permitted contact, qualification, current quotation terms and the customer decision. F06 maintains the next action; F13 supports exception review throughout.

![future enquiry](../diagrams/future_enquiry.png)

Later timing or a decline can be recorded at any customer conversation. A missed drive requires its actual outcome; a skipped drive requires an agreed exception rule. Quote renewal is independent of the next task. Restricted contact resumes only after permission is validated. [A03, A04, A05]

## Booking and confirmed delivery

Finance and vehicle readiness are checked independently and reviewed together. Preparation may begin before booking. A customer cancellation can occur while the order is still open; retain its date, reason and history.

![future delivery](../diagrams/future_delivery.png)

A promise, approved finance and allocated stock do not establish actual delivery. The proposed separation of handover from financial completeness requires review of the reference Delivered entry rule. Missing finance inputs remain a separate reconciliation issue. [A05, A06]

## Customer decisions and exception handling

Record the outcome supported by the customer interaction or operating evidence. The same purchase intent retains its original enquiry timestamp and source. Repeated contact does not create an additional enquiry.

| Condition | Proposed response | Record effect |
|---|---|---|
| Permission unclear or restricted | Verify the permission basis and assign an internal review where needed. Suppress routine contact while restricted. | Retain the record; no automatic loss. |
| Attempt made but no answer | Log the actual attempt and its outcome; agree the next permitted attempt. | Remain New until substantive conversation. |
| Customer plans to buy later | Record the buying horizon and permitted next contact. Review whether the configuration remains relevant. | Nurture with an appropriate next action. |
| Customer declines or no suitable fit | Record the loss date, reason and supporting explanation. | Lost; routine chasing stops. |
| Drive missed or not required | Record attendance or no-show accurately. Rebook when appropriate; apply a skip only under an agreed rule. | No false completed-drive event. |
| Current quote expired or changed | Reconfirm buying plans and obtain current authorized terms for the exact configuration. | Retain quote history and other issues. |

### Booking and cancellation

A booking links the same opportunity to the accepted quote and order evidence. Finance and allocation may still be pending. Record the basis and feasibility of the delivery commitment with dependency owners. A cancellation before handover retains the booking event and original enquiry cohort, and records the order as Cancelled and opportunity as Lost.

The detailed decision register contains DT01 to DT09, including readiness, missing financial inputs and cancellation. All operating rules remain proposed for review.

## Follow up and quotation controls

### Maintain a meaningful next action

The designated task identifies the next customer decision or delivery action, its owner and due date. When a task is completed, record the outcome and agree a replacement for an eligible open opportunity, or record the justified terminal outcome. An unrelated task does not provide follow-up coverage.

Keep the original due date and later changes reviewable. A rescheduled task may change the current workload, but it must not erase an earlier missed commitment. Contact restrictions require an internal review route rather than an automatic sales-contact task.

### Keep quote validity independent

Retain the current quote reference, exact configuration, terms, validity and authorized changes. A new task does not renew an expired offer. Before a booking decision, confirm that the applicable quote still matches the requested vehicle and buying terms.

| Record | Evidence needed | Independent check |
|---|---|---|
| Contact | Actual attempt timestamp and outcome; conversation evidence when it occurs. | Future task is not an attempt. |
| Next action | Task ID, purpose, owner, due date, status and completion history. | Task completion does not close the sale. |
| Quotation | Current version, configuration, itemized terms, validity and authority. | Task changes do not renew terms. |

### OPP007 and OPP016

OPP007 has no designated task and an expired quote. Under the proposal, adding a valid task can resolve the missing-action issue while the expired-quote issue remains. Sales must still establish current terms and confirm buying plans.

OPP016 has a future task but no recorded first attempt at the cutoff. A later actual attempt can resolve the unanswered work; its timestamp still shows whether the original response target was missed. Neither example changes the source sample. [AC02, AC03, AC10]

## Delivery evidence and financial reconciliation

### Review every delivery dependency

Finance confirms the applicable funding or payment requirements. Inventory and delivery confirm allocation, preparation and required documentation. The sales owner coordinates the customer commitment. Record each outstanding dependency with its responsible function and next review date.

If the promise is past due or feasibility changes, review the cause and communicate a supported commitment. Retain the original promise, revisions and communication history. A future task or revised date does not make the original promise satisfied.

### OPP004 and OPP005

OPP004 has finance documents and vehicle allocation pending. Both dependencies remain visible; each function supplies its evidence. The review must also consider any other outstanding work and customer availability.

OPP005 has Approved finance and Allocated stock but no actual handover date. Verify the handover record, preparation, documentation and customer position. Keep Booked until actual handover is established. Readiness alone cannot create a delivered outcome. [AC04, AC05]

### Confirm physical delivery separately from financial completeness

The reference stage rules combine delivery evidence and complete finance inputs at Delivered entry. The proposed design records confirmed physical handover and its actual date independently, while finance reconciles missing inputs through a separate completeness flag. This is a proposed control change requiring agreement under A06; the reference rules are preserved.

An unknown financial amount remains missing; a legitimate zero stays numeric. Reconcile complete delivered contribution on its stated basis and disclose incomplete coverage. Preserve booking, cancellation and reversal history without silently changing the original enquiry cohort. [AC07, AC08]

Vehicle selling price, dealer contribution and dealership profit are different measures. Detailed cost and earnings comparison remains in Data Analysis; this design does not estimate an achieved financial benefit.

## Ownership and handoff evidence

One sales owner remains accountable for the customer opportunity. Finance, inventory and delivery own the evidence for their work. A manager review assigns a primary action without hiding other unresolved issues. Named owners and substitutes require confirmation.

| Role | Proposed responsibility | Handoff evidence |
|---|---|---|
| Sales consultant | Maintain intent, actual contact, quote, next action and customer commitment. | Linked records, dated outcomes and communication. |
| Sales manager | Assign coverage and review all exceptions and competing work. | Primary assignment and review outcome. |
| Finance roles | Confirm funding or payment; reconcile financial completeness and reversals. | Dependency evidence and required inputs. |
| Inventory and delivery | Confirm allocation, readiness and actual handover. | Readiness record and dated handover evidence. |
| CRM administrator | Assess records, role permissions, change history and exception views. | Feasibility and configuration review. |
| Sponsor and process owners | Review scope, rules, authority, resources and acceptance. | Recorded review outcome and conditions. |
| Data analyst and marketing | Validate measures and model findings; develop evidence-based proposals. | Comparable analysis and campaign rationale. |

### Record controls

Use stable links between customer, purchase opportunity, activities, designated task, current quote and order. Retain original timestamps and reviewable changes to ownership, due dates, quote terms, promises, handover and financial inputs. Limit sensitive changes to the agreed roles.

The data register describes logical information needs. It is not an implemented database schema or a completed CRM configuration. Access roles, retention, audit detail and implementation feasibility remain review topics. [NFR01, A07]

## Requirements coverage and measurement

The design maps all 14 candidate requirements to proposed activities. BR and SR needs express the business outcome and stakeholder work; the functional and quality controls below support them. Requirements and implementation priorities remain under review.

| ID | Proposed coverage | Review example |
|---|---|---|
| FR01 | F01, F03, F05  Stable intent and original record links. | AC01 |
| FR02 | F02, F13  Actual attempt, conversation and response clock. | AC02, AC10 |
| FR03 | F02, F03, F05, F06, F10, F13  Relevant next task and exceptions. | AC03, AC06 |
| FR04 | F04, F05, F13  Current matched quote and independent validity. | AC03 |
| FR05 | F07 to F12  Commitments, readiness, handover and cancellation. | AC04, AC05, AC08 |
| FR06 | F06, F10, F13  Every issue visible; one primary assignment. | AC03, AC09 |
| FR07 | F11, F12  Financial completeness and retained event history. | AC07, AC08 |
| NFR01 | Role access and reviewable changes across sensitive records. | Parameters pending. |

### Measure the same population and time basis

Track first-attempt exceptions, missing and overdue tasks, expired quotes, overdue delivery promises and mature-cohort delivered conversion. The source baseline is 16 deliveries from 60 enquiries observed for a complete 30 days: 26.7%. Twenty recent enquiries are excluded from that denominator.

The 16 sample deliveries have ₹9.20 lakh contribution, averaging ₹57,500. This is separate from the group scenario and any future intervention cost. Keep current work counts separate from historical breaches, and disclose missing financial coverage. Targets require agreement; post-change results have not been measured.

The coverage register links all 14 needs to activities and draft acceptance examples. The measurement plan defines six measures and their interpretation. Acceptance examples remain Not executed; no improvement result is recorded.

## Design assumptions and transition requirements

The following points require resolution before the proposal becomes an operating baseline. Seven design assumptions link the proposed operating choices to the 20 open validation questions.

| ID | Review topic | Proposed review owner |
|---|---|---|
| A01 | Pilot scope, role coverage and review authority. | Sponsor and sales manager |
| A02 | Response calendar, review cadence and escalation settings. | Sales manager and CRM administrator |
| A03 | Contact permission and open-task eligibility. | Sales manager and permission owner |
| A04 | Test-drive and qualification exceptions. | Sales manager and drive coordinator |
| A05 | Quote, booking, promise and handover evidence. | Sales, finance and delivery owners |
| A06 | Separate physical delivery from financial completeness. | Finance and process owners |
| A07 | Access, change history and implementation feasibility. | CRM administrator and process owners |

### Controlled transition

- Review the current process and proposed maps with the responsible roles. Record evidence, corrections, the selected scope and review authority.
- Assess the existing tool, record links, owner coverage and changes needed. Reconcile original IDs, timestamps, tasks, quotes, bookings and promises before migration or configuration.
- Walk through normal and exception cases, including restricted contact, missing tasks, expired quotes, cancelled bookings and missing financial inputs. Agree acceptance evidence before testing.
- After design agreement, prepare proportionate formal requirements, role training and a controlled trial. Define observation periods, additional costs and evaluation rules before measuring results.

### Review outcome

Record agreement, requested changes or unresolved conditions with the authorized reviewers. Update affected requirements, rules, process references and acceptance examples together. Business review, implementation, User Acceptance Testing and benefit evaluation remain pending.
