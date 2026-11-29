# Mahindra Dealership Gap Analysis and Requirements Discovery

**Business Analysis Report**

Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.1

For the proposed dealership sponsor, sales manager and process owners

This analysis defines the business needs arising from the current enquiry-to-delivery process. It links recorded gaps to candidate requirements, questions for process owners and observable acceptance examples.

### Problem statement

The sample contains bookings past their promised delivery date, enquiries with no recorded contact attempt, missing or overdue follow-up tasks and expired quotations. These records show where the workflow needs review. The causes and suitable changes still need investigation.

### Business objective

Improve completed sales while protecting contribution per vehicle and dealership earnings. The illustrative business scenario covers four outlets, 900 deliveries against a plan of 1,080, and ₹3.60 crore profit before tax over an illustrative three-month period. [E01]

### Objective of the analysis

Link each gap to evidence, a proposed owner, a candidate requirement and an observable acceptance example. Requirements and implementation priorities await stakeholder validation.

### Scope

The detailed BA focus remains the XUV 3XO enquiry-to-delivery process in one pilot unit serving Mumbai–Thane. Detailed model comparison, pricing and cost calculations belong to Data Analysis. Marketing proposals will use validated findings. Campaign design and future-process design are outside the scope of this analysis. [E16]

### Understand the codes before reading the registers

**OPP and P.** OPP007 is customer purchase opportunity 007. P01 is a process step.
**G and requirement codes.** G01 identifies a gap. BR means business requirement, SR stakeholder requirement, FR functional requirement and NFR nonfunctional requirement. All are candidates for review.
**AC, Q and RULE.** AC identifies a proposed acceptance example, Q an unanswered question and RULE a working rule to confirm. TO-BE means the future process after a change.
**E and DA.** E identifies an evidence source; DA identifies a Data Analysis request.

## Evidence and process gaps

The fixed sample cutoff is 28 November 2026 at 00:00 IST. The original 80 enquiries include 60 with a full 30-day observation window and 16 deliveries in that window: 16 ÷ 60 = 26.7%. The other 20 are too recent for that denominator. This sample is independent of the 900-delivery group scenario. [E05, E07]

| Gap | Recorded pattern | Cases | Process steps to review |
|---|---|---|---|
| G01 | Booking past promised delivery | 5 | P07 to P10 |
| G02 | No first attempt after the proposed target | 4 | P01 and P02 |
| G03 | No designated next action | 7 | P02, P03, P05, P06 |
| G04 | Designated next action overdue | 12 | P02, P03, P05, P06 |
| G05 | Expired current quote in open Quote sent stage | 5 | P05 and P06 |

The five categories contain 33 issue flags across 26 distinct opportunities. G03 and G04 together represent 19 opportunities. A customer case can have more than one issue; each issue must remain visible even when one primary work item is assigned. [E06, E13]

### Observations and hypotheses

**Recorded observation.** OPP007 has no designated next task and its quotation is expired in the source snapshot.
**Possible explanation.** The owner may have missed the work, failed to log contact, or encountered changed buying plans. None of these causes is confirmed.
**Candidate need.** Sales needs a clear next decision and current quotation terms. A particular automation or CRM feature has not been selected.

### Evidence limitations

The sample identifies records that require review. Staff walkthroughs and supporting records are needed to establish causes and business impact. The sample counts alone cannot quantify lost revenue or recoverable profit.

## Gap analysis and discovery priorities

The proposed capabilities address gaps G01 to G05. The gap register links each gap to its source evidence, evidence requests and open questions. [E12, E13, E14]

| Gap | Capability to validate | Proposed review owner |
|---|---|---|
| G01 | Confirm actual handover and reconcile status; distinguish funding, stock and other dependencies. | Sales, finance, inventory and delivery owners |
| G02 | Record the first attempt separately from a task and a conversation; agree the response clock. | Sales manager and CRM administrator |
| G03 | Identify a specific next customer decision with one accountable owner and due date. | Sales manager and consultants |
| G04 | Review overdue work against actual contact, task completion and customer timing. | Sales manager and consultants |
| G05 | Retain current offer terms and validity independently of the next task. | Sales manager and finance controller |

### Investigate competing explanations

For G01, compare a pending finance/allocation case with a case that already looks ready. For G02, inspect routing, staff availability and logging. For G03 and G04, check whether contact occurred and whether the customer is still in market. For G05, examine quote versions, current terms and customer timing.

### Validation priorities

High means resolve the interpretation before selecting a future process or making a business commitment. Implementation priority, effort and budget remain open. G01 to G04 have High discovery priority; G05 has Medium discovery priority. Current quote terms are still required for an informed buying decision.

Identity, financial completeness and access are supporting control requirements from the handoff. Their purpose and scope require review alongside the recorded process gaps.

## Worked examples of requirements discovery

### OPP007 needs a next decision and current terms

The case is Quote sent, its current quote expired on 19 October, and there is no designated next task. These are two recorded gaps. Ask the sales owner what happened, which customer contact exists and whether the buyer is still considering the purchase. [E05, E06]

FR03 proposes a linked next task with an owner and due date. FR04 proposes a current quote reference and independent validity. AC03 checks that adding a task clears the missing-task issue while the expired-quote issue remains. The original sample is not changed by this example.

### OPP005 needs actual handover evidence

Finance is Approved and stock Allocated, but the order remains Booked after its promised date and has no actual handover date. Check the handover record, preparation, documentation and customer position. Do not conclude that stock or finance caused this delay. [E05, E06, E15]

FR05 keeps readiness and actual delivery separate. AC04 checks that those two readiness statuses alone cannot mark the vehicle Delivered. The evidence that proves handover and the authority to correct status remain questions for the delivery owner.

### OPP004 needs dependency confirmation

Finance documents and allocation are both pending. FR05 and AC05 keep those dependencies visible. A future task does not satisfy an old delivery promise; the owners must confirm the actual outstanding work and feasible commitment.

### OPP016 needs a first attempt rather than a task label

The case is New without a logged first attempt, while a task exists for 28 November at 11:00. FR02 and AC02 distinguish that future task from contact that actually occurred. The response target and staffing calendar still need business confirmation.

### How to record what is discovered

Capture the participant’s statement with speaker, date and source. Keep the analyst’s interpretation separate. If explanations conflict, leave the related question open and identify the record or owner needed to resolve it. Record findings in the stakeholder findings register.

## Candidate business and stakeholder needs

Business requirements describe the outcome the organization needs. Stakeholder requirements describe what the people involved need to accomplish. The statements below are proposed interpretations of the project objective and BDM handoff; they are not confirmed interview findings. [E01, E04, E08]

Contribution means deal earnings before shared overhead. It is separate from the vehicle selling price. Profit before tax also deducts the stated operating, depreciation and finance expenses. [E01]

| ID | Candidate need | Proposed review owner |
|---|---|---|
| BR01 | Improve completed sales while protecting contribution and dealership earnings. | Dealer sponsor |
| BR02 | Provide a reliable view of customer decisions and delivery commitments needing attention. | Sponsor and sales manager |
| BR03 | Evaluate a selected change with consistent outcomes, populations, observation windows and attributable costs. | Sponsor, finance controller and data analyst |
| SR01 | Sales needs current customer intent, a permitted next action and applicable quote terms. | Sales consultants and manager |
| SR02 | Management needs all exceptions visible with one accountable primary action per opportunity. | Sales manager |
| SR03 | Delivery and finance owners need dependencies, handover and financial completeness distinguished. | Finance, inventory and delivery owners |

### Success measure definition

The sponsor, finance controller and data analyst need to define the measurement period, baseline, feasible improvement target and success measure. The 180-unit scenario gap is business context; it is not a committed recovery target.

### How these needs will be reviewed

Ask each proposed owner whether the need reflects actual work, whether it is within the pilot boundary and what would count as an acceptable outcome. Retain unresolved conditions and distinguish agreement on the business need from agreement on a specific solution.

## Candidate functional requirements

Functional requirements describe the behavior needed from the selected process or system. The following candidates require review before solution design. [E08]

| ID | Candidate behavior | Trace |
|---|---|---|
| FR01 | Retain customer and purchase-intent IDs, original enquiry time and source; attach repeat contact to the existing intent. | P01 supporting control |
| FR02 | Separate first attempt, conversation and future task; apply the agreed calendar and response target. | G02; P01, P02 |
| FR03 | Link the designated next task, owner, due date and status; expose missing and overdue actions. | G03, G04; P02, P03, P05, P06 |
| FR04 | Retain the current quote, exact configuration and validity; keep expiry visible after a task update. | G05; P05, P06 |
| FR05 | Separate booking, promise, funding, allocation, actual handover and cancellation; confirm handover before Delivered. | G01; P07 to P11 |
| FR06 | Keep all issue flags while assigning and counting each opportunity once under an agreed work rule. | G01 to G05 |
| FR07 | Reconcile delivered financial inputs; distinguish missing from zero and retain cancellations and reversals. | P07, P10, P11 supporting control |

### Traceability is supplied in the register

Each candidate row records its source, rationale, related gap and process steps, proposed owner, open questions and acceptance examples. Discovery priority is separate from an implementation commitment. Supporting controls are identified explicitly instead of being presented as new observed faults.

## Working rules and quality needs

A working rule determines how a case is interpreted. The rules below are inherited from the project sources and remain subject to actual business confirmation.

| Rule | Working interpretation | Confirm with |
|---|---|---|
| RULE01 | One opportunity represents one purchase intent; repeat contacts remain activities. | Sales and CRM administrator |
| RULE02 | Booked remains open; confirmed handover supports Delivered. | Sales and delivery owner |
| RULE03 | Follow-up eligibility depends on status and validated contact permission. | Sales manager and sponsor |
| RULE04 | First attempt is separate from conversation and task; calendar and target are parameters. | Sales manager |
| RULE05 | An open case needs a designated next decision; task completion does not close the sale. | Sales manager |
| RULE06 | Quote validity is independent of changes to the next task. | Sales and finance |
| RULE07 | Keep every flag but count each opportunity once in workload summaries. | Sales manager |
| RULE08 | Delivery, contribution, profit, bookings and cancellations use their stated bases. | Finance and data analyst |

### Response settings for validation

The working assumptions are a first attempt within 30 staffed minutes, Monday–Saturday 10:00–19:00, and a seven-day stage review. Confirm the operating calendar, holidays and staffing before applying these settings. [E04, E07]

### Access and change history requirements

NFR01 proposes an agreed access model and reviewable change history for sensitive records. Confirm who may change quote terms, handover status and finance inputs. Roles, retention, audit detail, usability, availability and response-time targets require review.

## Proposed acceptance examples

Acceptance examples make a candidate need observable. They are draft checks for later agreement. User Acceptance Testing (UAT) will assess the selected solution later. The register supplies ten examples with Given, When and expected-result fields; all execution statuses remain Not executed.

| Example | Given and review action | Expected result to agree |
|---|---|---|
| AC02 FR02 | OPP016 has no first attempt and a future task. Review response using the proposed clock. | The unattempted response issue remains visible; the future task is not counted as an attempt. |
| AC03 FR03 FR04 FR06 | OPP007 has no task and an expired quote. Link a valid future task in a proposed test. | The missing-task issue clears; the expired-quote issue stays until the quote terms are updated through the agreed process. |
| AC04 FR05 | OPP005 is Booked with approved finance, allocated stock and no actual handover date. | Readiness alone does not mark Delivered. Establish actual handover evidence and any remaining dependency. |
| AC07 BR03 FR07 | One delivered example has a required financial input missing; another has a legitimate zero. | Missing remains unknown and zero stays numeric. Preserve the actual delivery evidence separately. |

### Additional boundaries in the register

AC01 covers repeat contact without a duplicate intent. AC05 covers both pending delivery dependencies. AC06 covers task completion without a replacement. AC08 retains cancellation and cohort history. AC09 checks overlapping flags and unique counts. AC10 covers confirmation of response settings.

### Acceptance review

The authorized owner must agree the business rule, data needed and expected outcome. Later implementation and UAT must show that the selected solution meets the agreed version, including exceptions. Acceptance status is Draft; review and execution remain pending.

## Discovery priorities and review questions

High discovery priority applies where interpretation affects customer commitments, correct record identity, response or financial measurement. Medium marks a design choice needing review after the operating need is clear. These labels do not authorize development or spending.

| Review topic | Questions | Proposed owner |
|---|---|---|
| Current work and evidence | Q01 to Q12 cover the current process. Confirm scope, system practice, calendar, handoffs, quotes, actual delivery and economics. | Current-process review owners |
| Multiple issue flags | Q13 asks how primary assignment and escalation should work without hiding other issues. | Sales manager |
| Access and change history | Q14 asks who may change terms, handover and finance evidence. Q16 asks which quality and timing needs must be specified. | CRM administrator and relevant owners |
| Scope and acceptance | Q15 asks what belongs in the first improvement and which examples demonstrate acceptance. | Sponsor and process owners |
| Analysis and marketing | Q17 defines the analytical comparison. Q18 asks which evidence would justify a marketing response. | Data analyst, BDM and marketing lead |
| Authority and later changes | Q19 identifies the reviewer with authority. Q20 defines the impact review for a later change. | Sponsor and Business Analyst |

### Planned stakeholder reviews

The five sessions VR01 to VR05 remain planned. Use the elicitation guide to walk through a normal case and an exception, ask neutral follow-up questions and confirm the participant’s understanding. Record participants, dates, evidence, findings and review outcomes when each session takes place.

### Record findings before closing a question

The findings template distinguishes observed evidence, stakeholder statements, assumptions and hypotheses. If an answer conflicts with another source, identify the evidence and decision owner needed to resolve it. All 20 questions remain open for review.

## Workstream responsibilities and review requirements

Business Analysis defines the business need, process gaps, candidate requirements and acceptance criteria. Data Analysis assesses model performance, costs and the factors affecting sales. Marketing uses validated findings to develop appropriate campaign proposals.

### Data analysis scope

The analytical scope covers model results against targets and trends (DA01), customer and funnel progression (DA02), availability and delivery dependencies (DA03), costs and earnings (DA04), and evidence for a marketing response (DA05). These analyses are planned.

Compare consistent outlets, periods, exact variants and observation windows. The 80-record XUV 3XO sample supports the process review; model-wide conclusions require a separate dataset covering the relevant models.

### Marketing response criteria

Low suitable demand or a misunderstood proposition may support an audience or message test after investigation. Poor follow-up, unavailable vehicles or unconfirmed handover may need operational action. A low sales count alone does not approve a campaign or budget.

### Requirements review

- Confirm the current process and the evidence behind the gaps in the selected scope.
- Agree or revise candidate requirements, working rules and observable acceptance examples.
- Record the decision authority, conditions, unresolved dependencies and scope priorities.
- Use relevant analytical findings to select the change and then prepare the TO-BE process and formal requirements.

Root causes, candidate requirements and implementation priorities require business review before the future process is finalized.

### Evidence references

The evidence register identifies the CRM records and diagnosis (E05 and E06), current-process analysis and registers (E12 to E15), and BDM handoff (E08). It provides the source paths and evidence status.

Supporting registers link gaps, requirements, working rules, acceptance examples and open questions. Review templates support evidence collection and requirement decisions.
