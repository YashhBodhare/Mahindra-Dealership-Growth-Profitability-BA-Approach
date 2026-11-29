# Mahindra Dealership Business Requirements Document

**Sales Process and Delivery Controls**

Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0

Status  Proposed for business review

### Purpose and business decision

Define the business needs for improving XUV 3XO enquiry handling, follow-up, quotation control and delivery evidence in one pilot operating unit serving Mumbai–Thane. The document brings the proposed requirements, scope, operating rules and acceptance basis together for review by the sponsor and responsible process owners.

### Problem statement

The enquiry sample contains records with no recorded initial contact attempt, missing or overdue follow-up tasks, expired quotations and bookings past their promised delivery dates. These gaps make it harder to know which customer decision or commitment needs attention. The causes and actual business impact require confirmation.

### Business objectives

- Improve completed vehicle sales while protecting contribution per vehicle and dealership earnings.
- Give responsible teams a reliable view of customer decisions, delivery commitments and work needing attention.
- Evaluate any selected change using consistent populations, observation periods, delivered outcomes and additional costs.

### How to read the references

**BRD.** Business Requirements Document. It states what the business needs and the basis for reviewing the proposed change.
**OPP.** One customer purchase opportunity. OPP005 and OPP007 are enquiry IDs, not vehicle models. Repeat contact about the same intent remains under the same opportunity.
**Requirements.** BR identifies a business requirement, SR a stakeholder requirement, FR a functional requirement and NFR a nonfunctional requirement. All 14 remain candidates for review.
**Other references.** G identifies a gap, P a current-process activity, F a proposed future activity, ST a stakeholder role, RULE a working rule and E an evidence source.
**Acceptance and review.** BC identifies a proposed business acceptance condition, AC a draft acceptance example, M a measure, A a design assumption and Q an open question.

The proposed future-state process and candidate requirements are review inputs. Scope, implementation priorities, targets, budget and delivery schedule require agreement. [E17, E20, E23, E26]

## Business context and evidence baseline

The business scenario covers four hypothetical Mumbai–Thane outlets over an illustrative three-month period. It provides scale and an earnings context; it is separate from the 80-record XUV 3XO enquiry sample. [E01]

| Group scenario measure | Illustrative value | Basis |
|---|---|---|
| Delivered vehicles | 900 against a plan of 1,080 | 180-unit difference from the assumed plan. |
| Dealer contribution | ₹8.19 crore | Assumed contribution from the 900 deliveries. |
| Profit before tax | ₹3.60 crore | After assumed operating, depreciation and finance expenses. |

Vehicle selling price is different from dealer contribution. Contribution is deal earnings before shared expenses; profit before tax also deducts the stated operating, depreciation and finance costs. Actual dealer accounting revenue and purchase costs require validated inputs. Detailed model and cost comparison belongs to Data Analysis.

### Operational sample

The fixed sample cutoff is 28 November 2026 at 00:00 IST. Sixty of the 80 enquiries have a full 30-day observation window; 16 were delivered within that window. Delivered conversion is 16 ÷ 60 = 26.7%. The other 20 enquiries are too recent for that denominator. [E05, E07]

| Recorded gap | Cases | Business review needed |
|---|---|---|
| G01  Bookings past promise | 5 | Reconcile handover, order status and dependencies. |
| G02  No first attempt after proposed target | 4 | Check actual attempts, routing and response settings. |
| G03  Missing designated next action | 7 | Confirm a relevant task, owner and due date. |
| G04  Designated next action overdue | 12 | Review actual work and task history. |
| G05  Expired open current quotation | 5 | Confirm buying plans and applicable current terms. |

The five categories contain 33 issue flags across 26 distinct opportunities. They do not establish lost revenue, recoverable profit or the cause of the group plan gap. The 16 sample deliveries have ₹9.20 lakh contribution, averaging ₹57,500, on their separate sample basis. [E06, E07]

## Scope and workstream boundaries

### In scope

- One pilot operating unit and the XUV 3XO journey from purchase enquiry through booking and confirmed handover. The named unit and operating boundary require sponsor confirmation.
- Purchase-intent identity, original source and enquiry time, accountable sales ownership, actual contact and a relevant designated next action.
- Current matched quotation terms, booking records, promise history, finance or payment dependencies, allocation and actual handover evidence.
- Exception visibility, financial completeness, retained booking and cancellation history, business measurement definitions and access needs.

### Separate analytical and marketing work

Data Analysis covers detailed model-performance, pricing, cost and profitability comparison. It must compare consistent periods, outlets, exact variants and observation windows. The single-model enquiry sample cannot establish other models’ conversion or causes.

Marketing develops audience, message or offer proposals from validated customer and analytical findings. Low sales volume alone does not establish a marketing problem or authorize a campaign.

### Detailed design and implementation

Vendor selection, screen layouts, physical database design, configuration, deployment and executed User Acceptance Testing are outside this BRD. Functional and technical specifications will define the agreed behavior in detail after the business scope, rules and feasibility are reviewed.

### Process boundary

The proposed process covers F01 to F13: ownership and permitted contact, qualification, current terms, the customer decision, next actions, booking, readiness checks, handover, financial completeness and exception review. The two future-state maps provide the detailed activity and decision context. [E22, E26]

All scope boundaries remain proposed. Delivery budget, staffing capacity, implementation priorities and schedule require review before a delivery commitment.

## Stakeholders and review responsibilities

The roles below are proposed review participants. Named representatives and decision authority require confirmation; the Business Analyst prepares and coordinates the requirements review. [E11]

| ID | Role | Business review responsibility |
|---|---|---|
| ST01 | Commercial lead or sponsor | Confirm scope, resources, process ownership, success targets and review authority. |
| ST02 | Sales manager | Validate routing, ownership, staffing, follow-up, exception review and escalation. |
| ST03 | Sales consultants | Validate actual customer conversations, activities, tasks, quotes, appointments and workload. |
| ST04 | Finance coordinator | Validate customer funding or payment states, handoffs and pending documents. |
| ST05 | Finance controller | Validate contribution definitions, required costs, reversals and financial completeness. |
| ST06 | Inventory and delivery | Validate allocation, readiness, promise feasibility and actual handover evidence. |
| ST07 | CRM or IT representative | Assess access, record links, logging, change history and implementation feasibility. |
| ST08 | Data analyst | Validate chronology, denominators, cohort maturity and measure definitions. |
| ST09 | Customer representative and marketing | Validate buying needs, customer language, contact permission and marketing communication needs. |
| ST10 | Business Analyst | Prepare requirements, maintain traceability, organize review and record decisions and conditions. |

### Authority and ownership

The sponsor confirms who may agree business scope and requirements. Sales, finance and delivery owners review the rules affecting their work. CRM or IT assesses feasibility; the data analyst reviews measurement. Role participation does not by itself establish approval authority.

Record reviewer names, authority, dates, requirement versions and outcomes in the requirements review record.

## Business and stakeholder requirements

Business requirements state the intended organizational outcome. Stakeholder requirements describe what the people involved need to accomplish. The following statements retain their existing IDs and wording. They remain proposed for business review. [E17]

| ID | Requirement | Proposed review role |
|---|---|---|
| BR01 | Improve completed vehicle sales while protecting contribution per sale and dealership earnings. | Sponsor |
| BR02 | Give process owners a reliable view of which customer decisions and delivery commitments need attention. | Sponsor and sales manager |
| BR03 | Evaluate any selected change with defined populations, observation windows, delivered outcomes and attributable additional costs. | Sponsor, finance controller and data analyst |
| SR01 | Sales consultants need to know the current customer intent, permitted next action and applicable quotation terms. | Sales consultants and manager |
| SR02 | Sales managers need to review all applicable exceptions while assigning one accountable primary action to each opportunity. | Sales manager |
| SR03 | Finance, inventory and delivery owners need to distinguish outstanding dependencies, actual handover and financial completeness. | Finance, inventory and delivery owners |

### Business value and success definition

The intended value is clearer ownership of work, more reliable customer commitments and a defensible basis for evaluating completed sales and earnings. The 180-unit scenario difference is business context; it is not a committed recovery target or a forecast benefit.

The sponsor, finance controller and data analyst must agree a feasible target, baseline, observation period and additional-cost basis before evaluating a selected change. The success-measure register defines the current measurement basis and leaves targets open.

## Required business capabilities

These functional requirements describe the behavior needed from the selected process or system at a business level. They do not select a CRM vendor, a particular screen or an automation design. Detailed exceptions and specifications will follow the agreed business rules. [E17, E22]

| ID | Candidate requirement | Evidence to review |
|---|---|---|
| FR01 | Retain stable customer and purchase-opportunity IDs, original enquiry time and source; link repeat contacts about the same intent to that opportunity. | Stable IDs and original record links. |
| FR02 | Record the first contact attempt and its outcome separately from a future task and a substantive conversation, using the agreed staffing calendar and target for response reporting. | Actual attempt and outcome; separate conversation and task. |
| FR03 | Link the designated open next task to its opportunity, owner and due date; expose missing or overdue actions for eligible open opportunities. | Relevant task, owner, due date and status. |
| FR04 | Retain the current quote reference, exact configuration and validity; keep expiry visible for an open Quote sent opportunity independently of changes to its tasks. | Current quote version, configuration and validity. |
| FR05 | Keep booking, promised delivery, funding status, allocation, actual handover and cancellation evidence distinct; base Delivered status on confirmed handover. | Readiness, promise history and actual handover evidence. |
| FR06 | Retain every applicable issue flag for an opportunity and support a separately agreed primary work assignment without double-counting the opportunity. | All flags and one accountable primary action. |
| FR07 | Reconcile the required financial inputs for delivered transactions, distinguish missing amounts from genuine zero values, and retain cancellation and reversal history. | Financial completeness and retained event history. |

### Supporting controls and observed gaps

FR01 preserves purchase-intent identity and FR07 preserves financial interpretation and history. They are supporting controls from the handoff; they do not imply that an additional duplicate-record or missing-finance defect was observed in the original sample. The five recorded gaps retain G01 to G05.

## Information and quality requirements

### NFR01 Access and change history

Protect sensitive sales, quotation, handover and finance records through an agreed access model and reviewable change history.

Agree who may view and change customer, quotation, commitment, handover and financial records. Keep the relevant before-and-after values, actor, date and supporting reason reviewable. The exact access model, retention and audit detail require business and IT review. [E17, A07]

| Record group | Business information needed | Key control |
|---|---|---|
| Customer and opportunity | Stable IDs, original enquiry time and source, owner and contact permission. | One purchase intent with retained history. |
| Contact and next action | Actual attempt, conversation outcome, designated task, purpose, owner and due date. | Distinguish activity performed from work scheduled. |
| Quotation | Current quote reference, exact configuration, itemized terms, version and validity. | Keep offer validity independent of tasks. |
| Order and readiness | Booking evidence, promise history, funding or payment, allocation and pending work. | Keep each dependency visible with its owner. |
| Handover and finance | Actual handover date and evidence, required financial inputs, completeness and reversals. | Separate factual delivery and financial completeness under the agreed rule. |
| Exception review | All applicable flags, primary assignment, accountable owner and review outcome. | One workload count per opportunity. |

### Quality parameters for detailed specification

Define the required usability, availability, system response, retention and recovery expectations with the relevant owners. Confirm measurable criteria where they are needed before implementation. No numerical service target has been agreed. These topics remain open under Q14 and Q16.

The information requirements are logical business needs. The selected tool, physical schema and interfaces require a separate feasibility and design review. [E27, A07]

## Business rules and operating conditions

### Purchase intent and contact

**RULE01.** One opportunity represents one purchase intent. Repeat contact remains an activity under that opportunity; retain the original enquiry time and source.
**RULE03.** Routine follow-up depends on the opportunity status and validated contact permission. Enquiry contact permission and marketing opt-in have separate purposes.
**RULE04.** Measure the first actual attempt separately from substantive conversation and next-task status. The staffed-time target and operating calendar require confirmation.

### Next actions and quotations

**RULE05.** The designated next action refers to the relevant open task with an owner and due date. Task completion does not itself close the opportunity.
**RULE06.** An expired current quote remains expired after an unrelated task change. Obtain current authorized terms for the exact configuration before relying on them for a buying decision.
**RULE07.** Retain every applicable issue flag and count each opportunity once in the workload view. Confirm the primary assignment and escalation rules with the sales manager.

### Delivery and financial interpretation

**RULE02.** Booked remains an open state. Finance and allocation readiness are separate from confirmed physical handover. The required handover evidence and status-change authority need agreement.
**RULE08.** Keep delivered contribution, expense-based profit, bookings and cancellations on their stated bases. Preserve missing financial inputs, genuine zero values and original cohort membership.

The working settings are a first attempt within 30 staffed minutes, Monday–Saturday 10:00–19:00, and a seven-day stage review. Validate actual staffing, holidays and review arrangements before applying them. [E18, A02]

### A06 Delivery and financial rule decision

The reference Delivered entry rule combines physical delivery and complete financial inputs. The future-state proposal records confirmed handover and its actual date independently, with a separate financial-completeness flag. Finance, sales and delivery owners must agree the resulting status, event and reporting definitions before implementation. This rule decision remains open. [E03, E23]

## Success measures and benefit evaluation

Agree a target, owner, measurement period and eligible population before evaluating a selected change. The current baseline is a fixed sample snapshot; post-change actuals have not been measured. The six measures below retain the existing measurement plan. [E25]

| Measure | Source baseline | Interpretation |
|---|---|---|
| M01  Unattempted response exceptions | 4 enquiries | Use an actual first-attempt record and the agreed staffed-time target. |
| M02  Next-action exceptions | 7 missing; 12 overdue | Report missing and overdue work separately; retain task changes and earlier breaches. |
| M03  Expired quotations | 5 open Quote sent cases | Use the current quote and stated validity cutoff; a task update does not renew it. |
| M04  Bookings past promise | 5 open bookings | Keep original and revised promises and confirm actual handover. |
| M05  Mature delivered conversion | 16 / 60 = 26.7% | Require a full 30-day window after original enquiry; exclude the 20 recent enquiries. |
| M06  Delivered contribution and financial completeness | ₹9.20 lakh total; ₹57,500 mean | The 16 sample deliveries have complete inputs. Disclose any later incomplete financial coverage. |

### Comparable populations

A cohort is a group of enquiries measured from their original enquiry dates. Keep lost and cancelled cases in that original group when calculating delivered conversion. A booking count, delivered count and contribution total require their own stated bases.

### Benefit evaluation

Compare equivalent populations and observation windows. Keep current actionable work separate from historical response or promise breaches. Include attributable additional intervention costs and explain uncertainty before claiming a business benefit.

Dealer contribution is different from dealership profit. The group scenario, historical sample contribution and any future incremental benefit must remain distinct. The BRD establishes the evaluation basis; it makes no quantified improvement commitment.

## Business acceptance and requirements traceability

The conditions below define the proposed business acceptance basis. They require review before implementation and User Acceptance Testing. They are distinct from an executed test result or a signed business baseline.

| ID | Proposed acceptance condition | Main requirement links |
|---|---|---|
| BC01 | Agree the outcome, baseline, target, observation period and additional-cost basis. | BR01, BR03 |
| BC02 | Preserve purchase-intent identity and all issue flags with one accountable primary action. | BR02, SR02, FR01, FR06 |
| BC03 | Distinguish actual attempted contact from conversation and future tasks using agreed response settings. | SR01, FR02 |
| BC04 | Retain a relevant designated task and independently establish current quotation terms. | SR01, FR03, FR04 |
| BC05 | Retain readiness and promise evidence; establish actual handover before a delivered outcome. | SR03, FR05 |
| BC06 | Preserve financial completeness, missing-versus-zero distinctions and booking or cancellation history under the agreed rule. | BR03, SR03, FR05, FR07 |
| BC07 | Agree role access and change-history controls for sensitive records. | NFR01 |

### Use the existing acceptance examples

AC01 to AC10 cover repeated contact, an unanswered enquiry with a future task, missing next actions, quote expiry, delivery readiness, cancellation, financial completeness, overlapping flags and response settings. Their execution status remains Not executed.

For OPP007, a valid next task can resolve the missing-action issue while quote expiry remains. For OPP005, Approved finance and Allocated stock do not establish handover. These cases make BC04 and BC05 observable without assuming a cause or completed intervention.

### Traceability

The traceability register links all 14 requirements to sources, parent needs, gaps, current and proposed activities, working rules, review roles, business acceptance conditions and existing draft examples. Scope or rule changes must identify the affected links before a new version is baselined.

## Assumptions risks and delivery dependencies

### Design assumptions

A01 to A07 remain open. They cover pilot scope and authority, response and escalation settings, contact permission, test-drive exceptions, quotation and handover evidence, delivery and financial-completeness separation, and implementation feasibility. The linked 20 validation questions remain open. [E20, E23]

### Risks requiring review

**RK01 Operating causes.** The sample may not explain actual causes. Review normal and exception cases with sales and delivery roles before selecting a change.
**RK02 Record completeness.** Unlogged contact or handover can resemble missed work. Reconcile source evidence and retain record history before comparing performance.
**RK03 Capacity and ownership.** Recorded tasks may remain unattended if owner coverage and review capacity are insufficient. Confirm substitutes, workload and escalation arrangements.
**RK04 Delivery and finance definitions.** Inconsistent rules could misclassify delivered outcomes or contribution coverage. Resolve A06 with finance, delivery and measurement owners.
**RK05 Feasibility and resources.** Tool capability, access, migration effort, budget and schedule remain unconfirmed. Assess feasibility and resource needs before delivery commitments.

### Dependencies before implementation

- Confirm the pilot operating unit, accountable roles and authorized evidence access.
- Agree the selected requirements, working rules, acceptance conditions and measurement definitions.
- Assess current tool capability and the effect of changes on record links, historical data and reporting.
- Agree resources, implementation priorities, budget, schedule and the acceptance approach.

Likelihood and impact ratings remain for assessment with the relevant roles. The risk register identifies proposed responses and reviewers; it does not represent an agreed delivery estimate or an implemented mitigation.

## Review approval and change control

### Business review

- The sponsor confirms the pilot boundary, decision authority and review participants.
- Sales, finance and delivery owners review the requirements against actual records, customer decisions, dependencies and the proposed process.
- CRM or IT and the data analyst review feasibility, access, record history and measurement. Resolve A06 explicitly before accepting the relevant delivery and finance rules.
- Record agreement, requested changes, unresolved conditions and their owners against the document version and affected requirement IDs.

### Prioritization

Discovery urgency in the source register describes what needs investigation first. Implementation priority remains Not agreed. Review priorities using customer commitments, business value, record integrity, dependencies, effort and available resources. Record the agreed method and rationale with the selected scope.

### Change control

For a proposed change, identify the business reason, source and affected requirement IDs. Assess scope, process, data, rules, access, measures, cost, schedule and acceptance impact. Route the decision to the confirmed authority, record any conditions, and update the BRD and traceability together. Retain the earlier version.

### Approval record

The requirements review record captures the reviewer name and role, confirmed authority, date, document version, requirement IDs, evidence, decision and conditions. Approval names and dates are unrecorded. Requirements and business acceptance conditions remain proposed for review.

### After agreement

Use the agreed business scope and rules to prepare proportionate functional and technical specifications, delivery planning and a controlled acceptance approach. Implementation, executed User Acceptance Testing and benefit evaluation require their own evidence and review outcomes.

Current status: proposed for business review. Fourteen candidate requirements, seven business acceptance conditions, seven open design assumptions and 20 open validation questions are recorded. No implementation priority, budget or delivery schedule has been approved.
