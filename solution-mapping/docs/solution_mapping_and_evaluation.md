# Mahindra Dealership Solution Mapping and Evaluation

Proposed Changes Options Dependencies and Verification

Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0

Status  Proposed for solution and feasibility review

### Purpose and business problem

Show how the proposed process and system changes address the XUV 3XO enquiry-to-delivery needs in one pilot operating unit serving Mumbai–Thane. The sample contains missing actual contact attempts, missing or overdue next actions, expired quotations and bookings past promise. The mapping connects that evidence to a practical response and the conditions for evaluating it.

### What solution mapping means

A solution is a combination of process, people, information and system controls. Mapping explains which need each proposed change supports, what must be confirmed before it can work, and what reviewers should be able to observe. This document groups the existing requirements into eight proposed changes and compares four possible implementation approaches.

### How to read the references

**OPP.** One purchase opportunity. OPP005 and OPP007 are enquiry record IDs, not vehicle models. Repeat contact about the same buying intent retains the opportunity.

**SOL and OPT.** SOL identifies a proposed change; OPT identifies an implementation approach to assess. No option has been selected.

**G and DEP.** G identifies a recorded gap. DEP identifies an open dependency and the evidence needed to resolve it.

**Requirements.** BR means business requirement, SR stakeholder requirement, FR functional requirement and NFR nonfunctional requirement. FS identifies functional behavior; SYS and QUAL identify system behavior and quality requirements.

**Verification and review.** VER identifies a proposed verification condition; M a measure; SD a system decision; FC a functional clarification; A an assumption; QP a quality parameter; E a source.


The 14 source candidate requirements, 13 functional capabilities and 30 system requirements retain their existing IDs and status. Business review, feasibility, costs, priorities and acceptance execution remain open. [E17, E34, E40, E44, E45]

## Business context and recorded gaps

The original operational sample contains 80 distinct XUV 3XO enquiries. At the fixed cutoff of 28 November 2026 at 00:00 IST, 60 have a full 30-day window; 16 reached delivery within it. Conversion is 16 ÷ 60 = 26.7%. The other 20 enquiries are too recent for that denominator.

| Gap | Recorded condition | Cases |
|---|---|---|
| G01 | Bookings past the promised delivery date | 5 |
| G02 | No actual first attempt after the proposed response target | 4 |
| G03 | Missing designated next action | 7 |
| G04 | Designated next action overdue | 12 |
| G05 | Expired current quotation in an open Quote sent case | 5 |

The five categories contain 33 issue flags across 26 distinct opportunities. Missing and overdue next actions contain 19 distinct opportunities. These counts describe record conditions and do not establish root causes, lost sales, recoverable profit or an achieved improvement.

### Financial context and measurement basis

The separate illustrative group scenario covers four hypothetical outlets over three months: 900 deliveries against a plan of 1,080, ₹8.19 crore assumed dealer contribution and ₹3.60 crore profit before tax after stated expenses. This group scenario is independent of the 80-record operational sample.

The 16 sample deliveries have ₹9.20 lakh contribution, averaging ₹57,500 on their stated sample basis. Vehicle selling price is different from dealer contribution and dealership profit. Accounting revenue, acquisition costs and any future additional benefit require validated inputs.

Detailed vehicle-model, pricing and cost comparison belongs to Data Analysis. Marketing proposals depend on validated customer and analytical findings. No campaign or forecast benefit is prepared here. [E01, E05, E06, E07, E33]

## Proposed change coverage

The eight changes combine operating practice and system support. Gaps are linked where the sample provides direct evidence. Supporting controls preserve identity, interpretation and measurement without asserting another observed defect.

| ID | Proposed change | Evidence relationship |
|---|---|---|
| SOL01 | Identity ownership permission and history | Supporting control |
| SOL02 | Actual contact and qualification evidence | G02 |
| SOL03 | Relevant next action and task history | G03, G04 |
| SOL04 | Current matched quotation terms | G05 |
| SOL05 | Booking readiness and actual handover | G01 |
| SOL06 | Financial completeness and outcome history | Supporting control |
| SOL07 | All exceptions and one accountable assignment | G01, G02, G03, G04, G05 |
| SOL08 | Defined reporting and operational quality | Supporting control |

### Requirements and verification coverage

The requirement register keeps all 14 source rows and their existing links, then adds the proposed changes. The system coverage register preserves the statements of all 24 system behaviors and six quality requirements and links each to one or more changes and its verification condition.

Some requirements support more than one change. Shared links make dependencies visible; they do not create additional requirements, count extra customers or imply separate benefits. All 30 verification conditions remain unexecuted.

SOL01 and SOL08 include access, history and quality needs. SOL06 preserves financial completeness and outcome interpretation. These are supporting controls, not additional sample gap categories. [E34, E39, E40, E43, E45, E47]

## Contact next actions and current quotations

### SOL02 Actual contact and qualification evidence

Evidence G02  |  System SYS05, SYS06, SYS07

Separate actual contact attempts, substantive conversations and future tasks; retain needs, drive outcomes and buying decisions.

**Process and people.** Record actual activity and evidence. Confirm the staffed calendar, target, permission exceptions and drive skip rule before relying on response measures.

**Proposed check.** A future task does not satisfy an attempt, and a no-answer attempt or missed drive does not create a conversation or completed drive.


### SOL03 Relevant next action and task history

Evidence G03, G04  |  System SYS08

Maintain one designated relevant open task with owner, purpose and due timestamp, with visible missing and overdue work.

**Process and people.** Agree eligibility, reassignment, completion evidence, replacement or valid closure, review cadence and escalation. Retain original due dates and ownership changes.

**Proposed check.** The next customer decision has accountable work. A task change can alter current work status without erasing an earlier overdue condition.


### SOL04 Current matched quotation terms

Evidence G05  |  System SYS09, SYS10

Retain exact configuration, itemized terms, quote versions, authority and validity independently of task status.

**Process and people.** Reconfirm buying plans and applicable current authorized terms when a quote expires or configuration changes. Preserve prior offers and distinguish a public price benchmark from a customer quote.

**Proposed check.** OPP007 can have a valid new task while its quotation remains expired; a task change does not renew the offer.


The 30-staffed-minute response target, Monday–Saturday 10:00–19:00 calendar, task rules and quote validity convention remain proposals to confirm. OPP016 and OPP007 illustrate separate event, task and quotation meanings. [E04, E05, E23, E35, E38]

## Delivery commitments and financial completeness

### SOL05 Booking readiness and actual handover

Evidence G01  |  System SYS11, SYS12, SYS13, SYS14, SYS15, SYS16

Link booking evidence, preserve original and revised promises, keep readiness dependencies separate and record delivery only from actual handover evidence.

**Process and people.** Reconcile finance or payment, allocation, preparation, customer availability and actual handover. Resolve the Booked gate and A06 delivery rule before related status changes.

**Proposed check.** Ready finance and stock do not prove delivery. Promise revisions retain the original commitment and the reason for change.


### SOL06 Financial completeness and outcome history

Evidence Supporting control  |  System SYS16, SYS17, SYS18, SYS19, SYS23

Preserve factual delivery, financial completeness, contribution basis, original cohort membership and cancellation or reversal events as distinct evidence.

**Process and people.** Finance confirms required inputs, unknown-versus-zero handling and recognition basis. Record pre-handover cancellation and post-handover reversal without erasing original events.

**Proposed check.** Incomplete delivered finance is disclosed separately; missing values are not zero-filled and cancelled enquiries remain in their original cohort.


### Stage rules requiring a decision

The reference Booked gate requires a promised date. SD01 and DEP05 retain the decision about a booking whose delivery date is not yet supportable. The reference Delivered gate combines physical handover and complete financial inputs. A06, SD02 and DEP06 retain the proposed separation of factual handover from financial completeness.

For OPP005, Approved finance and Allocated stock are readiness evidence, not actual handover. For OPP004, pending finance documents and allocation need their own owners and review. A new task does not satisfy an earlier delivery promise. Actual causes require record and customer review.

The proposed mapping does not change the source stage gates or mark an order delivered. Finance, sales, delivery and measurement roles must resolve the affected definitions before configuration or reporting changes. [E03, E05, E23, E28, E35, E44]

## Shared controls and management visibility

### SOL01 Identity ownership permission and history

Evidence Supporting control  |  System SYS01, SYS02, SYS03, SYS04, QUAL01, QUAL05

Retain one purchase intent, an accountable owner and a reviewable permission basis; preserve material changes and agreed access scope.

**Process and people.** Agree matching and correction evidence, assignment cover, permitted contact and authorized access. Keep unresolved assignment and permission review visible.

**Proposed check.** Stable records, original enquiry provenance, authorized actions and history can be reviewed; no duplicate enquiry is created for repeat contact.


### SOL07 All exceptions and one accountable assignment

Evidence G01, G02, G03, G04, G05  |  System SYS20, SYS21

Evaluate each applicable issue independently, retain remaining flags and count each opportunity once in the primary work view.

**Process and people.** Agree primary-action assignment and escalation with the manager. Keep current actionable work separate from historical breaches and missing-data review.

**Proposed check.** The fixed sample reconciles 33 flags across 26 distinct opportunities. Resolving one issue does not clear an unrelated issue.


### SOL08 Defined reporting and operational quality

Evidence Supporting control  |  System SYS22, SYS23, SYS24, QUAL01, QUAL02, QUAL03, QUAL04, QUAL05, QUAL06

Use consistent snapshots, cohorts, financial bases and authorized exports, with measurable access, response, recovery, capacity, history and usability criteria.

**Process and people.** Agree the measure population, rule version, report revisions, role scope and quality parameters. Evaluate business results only against comparable outcomes and attributable additional costs.

**Proposed check.** Reports disclose their population, cutoff, definitions and completeness; unagreed quality values and unmeasured benefits remain visible.


Operational quality covers access, response, recovery, capacity, retained history and usability. QP01 to QP06 remain unagreed, with results Not measured. Workload assignment is not a profit score. [E06, E25, E34, E40, E43]

## Implementation approaches and feasibility

The approaches below are alternatives for assessment. They describe possible delivery routes, not verified product capability. Each must satisfy the same agreed requirements, access, source evidence and quality criteria.

| ID | Approach | Evidence needed before selection |
|---|---|---|
| OPT01 | Strengthen process controls in existing tools | Demonstrate stable links, evidence, controlled history, authorized access and sustainable review capacity. |
| OPT02 | Configure the existing CRM | Verify actual product and license capability against each required behavior and quality criterion; record configuration gaps. |
| OPT03 | Configure CRM with confirmed interfaces | Confirm separate source ownership, event keys, mapping, reconciliation, replay and failure handling. |
| OPT04 | Evaluate another product or a tailored build | Use a reviewed fit-gap record and compare transition effort, full costs, support and maintainability. |

### Comparison method

Use the SRS and solution mapping as the common assessment basis. Record demonstrated fit, unsupported needs, source and quality constraints, process adoption, full cost basis, implementation effort and ongoing support for each approach. Confirm what can be achieved in current tools before assuming replacement is necessary.

### Cost and decision evidence

Costs and effort remain Not estimated, and no option is selected. Obtain the relevant license, configuration, integration, migration, training, support and operating inputs before comparing costs on consistent periods and scope. No weighted score, budget, delivery date or quantified uplift has been assigned.

All four alternatives cover the same proposed change set. Vendor choice, architecture and product capability require actual system and feasibility evidence. [E35, E40, E41, E42, E43, E44]

## Dependencies and logical preparation order

The dependency register identifies the evidence needed to make the proposed changes feasible. All eight dependencies remain Open. Their grouping expresses logical preparation, not an approved delivery priority, milestone or schedule.

| ID | Dependency | Evidence needed to close |
|---|---|---|
| DEP01 | Scope and accountable roles | Named unit, role coverage and decision authority. |
| DEP02 | Identity and permission | Matching, original-source, permission and correction rules. |
| DEP03 | Contact and task rules | Actual attempt, calendar, target, task history and escalation. |
| DEP04 | Quotation terms | Authority, configuration match, version and validity convention. |
| DEP05 | Booked gate | Decision on unsupported dates and commitment evidence. |
| DEP06 | Delivery and finance | A06, cancellation, reversal, contribution and cohort decisions. |
| DEP07 | Actual tools and sources | Demonstrated capability, source ownership, interfaces and event keys. |
| DEP08 | Quality and measurement | Agreed fit criteria, capacity, measurement and attributable costs. |

### Foundations before configuration

Confirm scope, identity, permissions, source ownership and the selected operating rules before a configuration or interface baseline. Resolve the Booked and Delivered gate decisions before relying on related statuses or reports.

### Evidence before a pilot outcome claim

Agree comparable populations, time windows, additional costs, quality criteria, roles and expected evidence before executing a pilot or acceptance review. Configuration, interface work and process adoption may depend on one another; assess that sequence with the actual operating teams.

DEP01 to DEP08 link to the existing SD and FC topics. They do not resolve those topics or imply a committed resource plan. [E23, E35, E41, E43, E44]

## Worked cases and observable checks

These four cases connect source observations to a proposed response and an expected check. They are review examples. No intervention or acceptance condition has been executed, and no case is reported as fixed.

| Record | Source observation | Expected check if the response is applied |
|---|---|---|
| OPP007 | Missing designated task and expired quote | A valid task can resolve missing action; quotation expiry remains until applicable current terms are established. |
| OPP005 | Booked with ready finance and stock; no recorded handover | Keep the handover question open; readiness alone does not establish delivery or its delay cause. |
| OPP004 | Booked with pending finance documents and allocation | Retain both dependencies and original promise history; a future task does not satisfy the past promise. |
| OPP016 | Future task without actual first attempt at cutoff | A scheduled task does not remove the unattempted condition; record actual permitted activity separately. |

### Verification handoff

The worked-case register links these examples to VER conditions. The system coverage register links all 30 system requirements to their existing verification evidence. Before execution, agree the selected baseline, rule decisions, quality values, system version, role grants, representative data and expected results.

Record actual outcomes, defects, retests and acceptance decisions separately. Documentation consistency checks verify source relationships and artifact integrity; they do not configure the dealership system or establish that a business acceptance test has passed.

Existing AC01 to AC10, SCN01 to SCN16 and VER01 to VER30 remain unchanged and unexecuted. [E05, E19, E37, E45]

## Measurement and solution review

The six existing measures remain the evaluation basis. Confirm their definitions, source completeness and comparison windows before interpreting a change. A cleaner work queue is an operational observation; increased deliveries or earnings requires its own outcome and cost evidence.

| Measure | Review basis |
|---|---|
| M01 Actual response | Use an actual first attempt and the agreed staffed-time rule. |
| M02 Next actions | Keep missing, overdue and historical task breaches distinct. |
| M03 Quotation validity | Evaluate the current matched quotation independently of task status. |
| M04 Delivery promises | Retain original and revised promises and actual handover evidence. |
| M05 Delivered conversion | Use mature cohorts and retain lost and cancelled enquiries in their original denominator. |
| M06 Contribution completeness | Disclose complete and incomplete financial coverage on the stated basis. |

### Selection and review record

Record the assessed option, demonstrated requirement fit, unresolved gaps and dependencies, cost and effort basis, affected roles, conditions and follow-up ownership. Capture reviewer name, authority, date, document version and affected solution IDs. The review template is blank and no option is selected.

### Change and outcome control

When scope or a rule changes, update the solution mapping, requirement traceability, affected process and specifications, interface and access needs, measures and verification evidence together. Retain the earlier version. Implementation priorities, budget and schedule remain unagreed; implementation and measured benefits remain unrecorded.

Data Analysis owns detailed model and financial comparison. Marketing proposals follow validated findings. The combined project overview remains separate from this BA deliverable. [E25, E29, E32, E33, E43, E44, E47]
