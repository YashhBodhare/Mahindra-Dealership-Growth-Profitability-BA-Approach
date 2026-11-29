# Mahindra Dealership Functional Requirements Specification

Enquiry Follow Up Quotation and Delivery Controls

Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0

Status  Proposed for business and feasibility review

### Purpose

Define the observable process and system behavior needed to support the Business Requirements Document. This specification explains what users record, what the selected solution must retain, how exceptions are handled and what reviewers should be able to verify.

### Problem and intended outcome

The enquiry sample contains missing actual first attempts, missing or overdue follow-up tasks, expired current quotations and bookings past promised delivery. The proposed behavior keeps customer decisions, actions, quotation terms, readiness, actual handover and financial completeness distinct so teams can identify the work requiring attention.

### Business scope

The detailed scope is the XUV 3XO enquiry-to-delivery journey in one proposed pilot operating unit serving Mumbai–Thane. Existing customer and process evidence must inform the selected configuration. Detailed model comparison, cost analysis and campaign design belong to their separate analytical workstreams.

### How to read the references

**OPP.** One customer purchase opportunity. OPP005 and OPP007 identify enquiry records; they are not vehicle models.

**BRD and requirements.** The Business Requirements Document states business needs and scope. BR, SR, FR and NFR identify business, stakeholder, functional and quality requirements.

**FS.** A proposed functional specification. FS01 to FS13 elaborate the existing 14 candidate requirements; they do not record an approval.

**Other links.** F identifies a future-process activity, ST a stakeholder role, RULE a working rule, BC a business acceptance condition, AC an existing acceptance example, M a measure and E a source.

**Review references.** A identifies a design assumption, Q a source question, FC a detailed clarification and SCN a proposed review scenario.


The BRD, future-process design and source rules remain review inputs. Scope, rules, authority, implementation priority, quality values, budget and schedule require agreement. No implementation or acceptance-test execution is recorded. [E17, E23, E29, E31]

## Functional coverage and evidence baseline

The illustrative group context covers four hypothetical outlets and 900 deliveries against an assumed plan of 1,080 over three months. Dealer contribution is ₹8.19 crore and profit before tax is ₹3.60 crore on stated assumptions. Vehicle selling price, dealer contribution and profit have different meanings. This group scenario is independent of the 80-record XUV 3XO sample. [E01]

At the fixed cutoff of 28 November 2026 at 00:00 IST, 60 enquiries have a full 30-day window and 16 reached delivery within it: 16 ÷ 60 = 26.7%. Twenty recent enquiries are excluded from that denominator. Five issue categories contain 33 flags across 26 distinct opportunities. They do not establish a cause or recoverable profit. [E05, E06, E07]

| ID | Proposed capability | Main parent needs |
|---|---|---|
| FS01 | Purchase intent ownership and permission | FR01, NFR01 |
| FS02 | Actual first attempt and response clock | FR02, NFR01 |
| FS03 | Qualification and customer decision | SR01, FR03, FR04 |
| FS04 | Designated next action and task history | FR03, NFR01 |
| FS05 | Current matched quotation and version history | FR04, NFR01 |
| FS06 | Booking evidence and delivery promises | FR05, NFR01 |
| FS07 | Funding allocation and readiness review | FR05, FR06 |
| FS08 | Actual handover and authorized delivery status | FR05, NFR01 |
| FS09 | Financial completeness and contribution | FR07, NFR01 |
| FS10 | Later timing loss and cancellation history | FR03, FR05, FR07 |
| FS11 | Independent exception flags and primary work | FR06, NFR01 |
| FS12 | Defined operational and benefit reporting | FR02, FR03, FR04, FR05, FR06, FR07 |
| FS13 | Authorized access and reviewable changes | NFR01 |

The traceability register links each capability to future activities, business acceptance, rules, assumptions and review roles. All 14 candidate requirements retain their source IDs, statements and approval status. [E17, E22, E30]

## Purchase intent and actual contact

### FS01 Purchase intent ownership and permission

Parent needs FR01, NFR01  |  Process F01, F13  |  Review A01, A03, A07

**Trigger.** A new enquiry or repeat contact arrives.

**Preconditions.** An authorized user can review the contact and existing purchase intents.

**Proposed behavior.** Match the customer and buying intent; retain the original enquiry time and source; link repeat contact to the same opportunity; record one accountable sales owner and the permission basis.

**Exceptions and controls.** A shared phone number alone is insufficient to merge purchase intents. If ownership is unavailable, retain the enquiry and route an internal assignment exception. Suppress routine contact while permission is unknown or restricted; retain the internal review task.

**Observable result.** A linked purchase intent, original source and time, accountable owner or visible assignment exception, and a permission state remain reviewable.


### FS02 Actual first attempt and response clock

Parent needs FR02, NFR01  |  Process F02, F06  |  Review A02, A03, A07

**Trigger.** Permitted contact is attempted or response performance is reviewed.

**Preconditions.** The opportunity is identified and the applicable contact permission and staffing calendar can be established.

**Proposed behavior.** Record the actual attempt time, channel, actor and outcome. Keep substantive conversation evidence separate. Calculate staffed elapsed time from the original enquiry to the first actual attempt under the agreed calendar.

**Exceptions and controls.** A future task is not an attempt. No answer counts as an attempt but not a conversation. Missing permission or calendar data requires a visible review condition rather than a false compliant result. Preserve original and corrected event times.

**Observable result.** Attempt, conversation and planned work remain distinct; response results state the calendar, target, timezone and observation cutoff.


### Response settings and time boundaries

The working proposal is a first attempt within 30 staffed minutes, Monday–Saturday 10:00–19:00. Count only staffed intervals and pause the clock outside them. At exactly the agreed target, an attempt is within target; a breach requires elapsed time greater than the target. Validate precision, holidays and permission exceptions under FC02. These settings remain proposals, not an implemented service commitment.

OPP016 illustrates the distinction: a future task does not establish an actual attempt at the sample cutoff. [E04, E05, E18, E23]

## Customer decisions and next actions

### FS03 Qualification and customer decision

Parent needs SR01, FR03, FR04  |  Process F03, F05  |  Review A03, A04, A05

**Trigger.** A substantive conversation, drive outcome or changed buying plan is recorded.

**Preconditions.** The record identifies the purchase intent and permitted contact.

**Proposed behavior.** Record needs, budget basis, exact configuration and purchase timing. Retain the drive appointment and actual outcome or an authorized skip reason. Record proceed, later timing, decline or unresolved decision with evidence.

**Exceptions and controls.** A missed appointment is not a completed drive. Record rebooking or a permitted skip separately. Later timing requires an agreed next contact; a decline requires a loss reason. Do not infer customer reasons from a low sales count.

**Observable result.** The current buying position and next decision are visible without inventing attendance, a reason or a buying commitment.


### FS04 Designated next action and task history

Parent needs FR03, NFR01  |  Process F06, F13  |  Review A02, A03, A07

**Trigger.** An eligible open case is created, a task completes, or timing and ownership change.

**Preconditions.** The opportunity is identified and task eligibility follows the agreed contact and stage rules.

**Proposed behavior.** Designate one relevant open task with purpose, owner and due timestamp. On completion, record the actual outcome and agree a replacement task or evidence-based closure. Retain earlier owners and due dates.

**Exceptions and controls.** An unrelated task does not cover the next customer decision. A restricted contact can retain an internal permission-review task. Changing a due date can change current work status but must preserve the earlier overdue history.

**Observable result.** Missing and overdue tasks remain distinct; completing a task neither closes the opportunity nor renews its quotation.


### Current work and historical breaches

A task is overdue when it is still open and its due timestamp is earlier than the observation cutoff under the agreed precision. Due exactly at the cutoff is due now. A later due date can alter the current workload, but the earlier due date and any past breach remain in history. Stage eligibility, restricted-contact review and escalation require agreement under FC03.

An opportunity remains open until an evidenced outcome supports a stage change. Task completion alone is not a customer buying decision. [E18, E22, E28]

## Quotation terms and booking readiness

### FS05 Current matched quotation and version history

Parent needs FR04, NFR01  |  Process F04, F05  |  Review A05, A07

**Trigger.** A quote is issued, terms or configuration change, or a booking is considered.

**Preconditions.** An identified purchase intent and sufficiently defined configuration exist.

**Proposed behavior.** Retain quote ID, version, exact model and variant, itemized prices and charges, discounts, validity, terms and authorization evidence. Link the current matched quote to the opportunity and retain earlier versions.

**Exceptions and controls.** Expired, unmatched or unclear terms require reconfirmation and authorized current terms. Block reliance on an expired or mismatched offer for the proposed booking gate. Do not change validity because a task was assigned. A public price benchmark does not substitute for a customer quotation.

**Observable result.** The current offer and its independent validity can be reviewed alongside the task status; price and contribution remain separate.


### Itemized terms and configuration

| Information | Required interpretation |
|---|---|
| Vehicle and variant | Match the exact configuration, fuel, transmission and other relevant choices to the offered vehicle. |
| Price components | Retain vehicle price, registration, insurance, accessories, discounts and the written total on a disclosed basis. |
| Validity and authority | Retain issued time, valid-until time or date, conditions, authorizing role and customer-facing reference. |
| Version and relationship | Retain previous versions; identify the current quote and link it to its own opportunity and order. |

### Independent validity

Under the proposed timestamp rule, expiry occurs when the valid-until timestamp is earlier than the cutoff. At an exact boundary, follow the agreed precision. A date-only validity requires an explicit end-of-day and timezone rule before implementation; it must not be silently converted. Confirm these details under FC04.

For OPP007, assigning a relevant task can resolve the missing-action issue. Its quotation remains expired until current authorized terms are established. Sales must still confirm the customer’s buying plans and applicable offer.

Public prices are market benchmarks. A contribution assumption such as ₹65,000 is retained dealer earnings on a stated basis; it is not a vehicle selling price. [E01, E04, E05, E18, E27]

## Booking promises and delivery readiness

### FS06 Booking evidence and delivery promises

Parent needs FR05, NFR01  |  Process F07, F10  |  Review A05, A06, A07

**Trigger.** The customer accepts applicable terms or a delivery commitment changes.

**Preconditions.** The opportunity and current matched quotation are identified; booking evidence is available.

**Proposed behavior.** Link the booking, opportunity and quote. Record order ID, booking event and evidence. Record the original delivery promise when made, its basis and the responsible owners. Retain every revised promise, reason and customer communication.

**Exceptions and controls.** Where a promise is not yet supportable, keep the commitment pending and visible for review rather than inventing a date. The proposed treatment of a booking without a promise requires agreement with the reference Booked entry gate. Repeated receipt of the same booking event must not create another order or enquiry.

**Observable result.** Booking status and the original and current promise remain distinct from readiness and handover.


### FS07 Funding allocation and readiness review

Parent needs FR05, FR06  |  Process F08, F09, F10  |  Review A02, A05

**Trigger.** Readiness changes, a promise approaches or is overdue, or a delivery review occurs.

**Preconditions.** The booking and required readiness checks are identified.

**Proposed behavior.** Record funding or payment readiness, allocation, vehicle preparation, documents, other dependencies and customer availability separately. Give each outstanding item an owner and review date. Assign an accountable sales action and communicate a feasible commitment.

**Exceptions and controls.** Finance approval or allocation alone does not establish handover. An apparently ready overdue booking requires reconciliation against actual records and customer position; do not label finance or stock as the cause without evidence.

**Observable result.** All blockers and responsible functions are visible while the opportunity remains Booked until actual handover is established.


### Commitment and event integrity

The reference Booked entry rule requires a promised date. The future process allows the commitment to be recorded when supportable. FC05 makes that difference explicit for business review; the specification does not silently replace the reference gate. Repeated receipt of the same source event must link to its retained event rather than count as another booking.

OPP004 has pending finance documents and allocation. OPP005 is recorded with Approved finance and Allocated stock, but neither establishes handover. Their causes and actions need evidence review. [E03, E05, E22, E28]

## Handover evidence and delivery status

### FS08 Actual handover and authorized delivery status

Parent needs FR05, NFR01  |  Process F11, F12  |  Review A05, A06, A07

**Trigger.** A handover occurs or a stale delivery status is investigated.

**Preconditions.** The booking is identified, required readiness is reconciled and handover evidence is available.

**Proposed behavior.** Record actual handover date and supporting evidence through the agreed authority. Keep actual event time distinct from entry time. The proposed future design preserves factual handover even while financial reconciliation remains incomplete.

**Exceptions and controls.** Do not create Delivered from finance and allocation alone. If evidence is missing, keep a review exception. Correct a stale status only with evidence and retained history. Apply the proposed Delivered and financial-completeness separation only after A06 is resolved.

**Observable result.** An evidenced delivery event and its actual date are retained independently of financial completeness under the agreed rule.


### A06 delivery and financial rule decision

The reference Delivered entry rule combines physical delivery with complete financial inputs. The future-state proposal records actual handover and its actual date independently, with a separate financial-completeness state. This is an unresolved business rule change. Finance, sales, delivery and measurement owners must agree the status, event and reporting definitions before configuration or acceptance.

| Observed condition | Proposed treatment |
|---|---|
| Readiness without handover evidence | Keep Booked and investigate actual records; do not infer a completed sale. |
| Confirmed handover with complete financial inputs | Retain the delivered event and reconcile contribution on the stated basis. |
| Confirmed handover with an unknown required amount | Under the A06 proposal, preserve factual delivery and flag incomplete finance; the rule remains for agreement. |
| A stale or incorrect recorded date | Use authorized evidence-based correction with original and revised values and reason. |

### Event time and entry time

A handover performed on one date and entered later retains both meanings. A correction must not reset the original enquiry time, erase promise history or create a second delivered vehicle. Confirm accepted evidence and correction authority under FC06 and FC07.

Acceptance of this proposed behavior is dependent on A06. Historical reference definitions remain preserved in the source files. [E03, E23, E28, E29]

## Finance outcomes and retained history

### FS09 Financial completeness and contribution

Parent needs FR07, NFR01  |  Process F12  |  Review A06, A07

**Trigger.** A confirmed delivery, financial correction, cancellation or reversal is reviewed.

**Preconditions.** Finance has defined required transaction inputs, recognition basis and authorized reviewers.

**Proposed behavior.** Reconcile required realization, acquisition, incentive, ancillary and variable-cost inputs on the stated basis. Distinguish unknown values from genuine zero values. Calculate contribution only for the disclosed complete population and retain correction and reversal history.

**Exceptions and controls.** A missing input remains unknown and creates a reconciliation item. Report complete and incomplete delivered records separately. Do not silently zero-fill an amount, erase a delivery date or represent contribution as dealership profit.

**Observable result.** Financial completeness and calculated contribution have a disclosed population, basis and correction history.


### FS10 Later timing loss and cancellation history

Parent needs FR03, FR05, FR07  |  Process F05, F06, F07, F12  |  Review A03, A05, A06

**Trigger.** A customer defers, declines or cancels a booking before handover.

**Preconditions.** The opportunity, decision evidence and any linked order are identified.

**Proposed behavior.** For later timing, record Nurture timing and a permitted next contact. For a decline, record Lost date and reason. For cancellation before handover, retain the original booking, record order cancellation and link the opportunity outcome; reconcile applicable reversals.

**Exceptions and controls.** Retain the enquiry in its original cohort. A canceled order is not a delivery. Post-handover returns or reversals require a distinct finance-reviewed event; do not erase the handover or relabel a delivered event as a pre-handover cancellation.

**Observable result.** Decision, booking, cancellation, delivery and financial events remain reviewable without changing the original enquiry denominator.


### Contribution and profit basis

On the sample transaction basis, contribution equals net vehicle realization minus acquisition cost, plus recognized incentives and ancillary net income, minus variable selling and delivery cost. Required inputs and recognition rules need finance confirmation. Dealership profit also deducts the relevant shared expenses. Do not infer either amount from public list prices.

The source sample has 16 delivered transactions with ₹9.20 lakh total contribution and ₹57,500 mean contribution. These are sample statistics, not the price of a car or an expected future benefit. [E05, E07, E18, E31]

## Operational exceptions and accountable work

### FS11 Independent exception flags and primary work

Parent needs FR06, NFR01  |  Process F10, F13  |  Review A01, A02, A03, A07

**Trigger.** A record changes or an operational exception review is produced.

**Preconditions.** The observation cutoff, approved rule versions and relevant source records are identified.

**Proposed behavior.** Evaluate every applicable flag independently. Group by opportunity and show all remaining issues. Assign one accountable primary action using the separately agreed priority rule. Retain historical breaches and change reasons.

**Exceptions and controls.** Resolving one flag does not clear another. Do not add category counts to estimate unique customers or profit. Missing required evaluation data must be visible as a data-quality review condition, not silently treated as a clean record.

**Observable result.** One opportunity appears once in the primary workload count with all of its applicable flags preserved.


### Source gap conditions

| Gap | Source condition at the fixed cutoff | Cases |
|---|---|---|
| G01 | Open booking with its promised delivery timestamp before the cutoff and no recorded actual handover. | 5 |
| G02 | No recorded actual first attempt and elapsed staffed time beyond the proposed response target. | 4 |
| G03 | An eligible open opportunity has no designated relevant open next task. | 7 |
| G04 | An eligible open opportunity has a designated open task whose due time is before the cutoff. | 12 |
| G05 | An open Quote sent opportunity has an expired current quotation. | 5 |

These counts reconcile to 33 issue flags across 26 distinct opportunities. Missing and overdue designated tasks contain 19 distinct opportunities in the sample. All flag conditions, missing-data treatment and primary-work assignment must use the agreed rule version; priority is not a profit score.

### Current and historical views

Show current actionable exceptions separately from historical response or promise breaches. Preserve evidence when a flag is resolved. An exception with missing data remains visible for review rather than disappearing into a clean or compliant category.

The gap categories describe record conditions, not verified causes. The source diagnosis and flag memberships remain unchanged. [E05, E06, E18, E25]

## Reporting access and change history

### FS12 Defined operational and benefit reporting

Parent needs FR02, FR03, FR04, FR05, FR06, FR07  |  Process F02, F06, F10, F12, F13  |  Review A02, A06

**Trigger.** A manager or analyst requests operational or outcome reporting.

**Preconditions.** Population, cutoff, timezone, rule version and source completeness are defined.

**Proposed behavior.** Report response, missing and overdue tasks, quote expiry, past-promise bookings, mature delivered conversion and contribution completeness on their own defined bases. Retain cohort membership and separate current work from historical breaches.

**Exceptions and controls.** Exclude recent enquiries from a full-window conversion denominator. Keep the group scenario and operational sample independent. No benefit claim follows from flags, bookings or list-price value without agreed outcome and additional-cost evidence.

**Observable result.** Each measure states its numerator, denominator, time basis, exclusions and completeness; targets and future actuals remain unagreed or unmeasured.


### FS13 Authorized access and reviewable changes

Parent needs NFR01  |  Process F01, F04, F06, F07, F11, F12, F13  |  Review A01, A07

**Trigger.** A user views, changes, exports or corrects a sensitive sales or financial record.

**Preconditions.** Business and IT have agreed the role permissions and required history.

**Proposed behavior.** Enforce agreed view, edit, correction and export authority. Retain actor, entry time, affected record, original and revised values and reason for controlled changes to ownership, tasks, quotations, promises, delivery and finance.

**Exceptions and controls.** Deny unauthorized actions without changing the business record. Do not allow silent overwrite of original enquiry time, quote history or actual handover. Detailed role permissions, retention, availability and recovery values remain review items.

**Observable result.** Sensitive information is accessible to authorized roles and material changes can be reviewed under the agreed retention and access model.


### Measurement and quality parameters

The reporting basis retains M01 to M06 from the BRD. Targets, post-change actuals and attributable implementation costs require agreement and evidence. Role permissions, source-system interfaces, expected data volumes, retention, availability, system response and recovery values remain open under FC07; no numerical technical service level is established here.

Operational artifact checks verify consistency and traceability. They do not constitute business acceptance or execution of a configured dealership system. [E25, E27, E29, E32]

## Logical information and source interfaces

The logical data register maps existing sample fields to additional information needed by the proposed behavior. It describes business information and controls, not a physical database schema. Missing source fields require discovery and feasibility review.

| Record group | Information requiring explicit review |
|---|---|
| Customer and opportunity | Permission basis and distinct purchase-intent evidence |
| Attempts and conversations | Separate attempt evidence from conversation evidence and entry time |
| Designated next action | Designation and due-date change history |
| Quotation | Version, detailed configuration and authorization history |
| Booking promises and readiness | Promise revisions, readiness evidence, blockers and their owners |
| Handover and financial events | Handover evidence, financial-completeness state and retained correction/reversal events |
| Exceptions access and reporting | Rule version, calculation cutoff, independent flags, primary action and controlled change log |

### Input and output boundaries

- Inputs include enquiries, contact activity, appointment outcomes, authorized quotations, order events, finance and inventory evidence, and actual handover records.
- Outputs include the linked opportunity record, relevant next-action work, independent exceptions, delivery evidence, financial completeness and defined management measures.
- Confirm the actual system of record, field ownership, transfer method, identifiers, timestamp conventions and correction route before defining an API, import or migration.
- Reconcile received and accepted records and route missing links, duplicate events and invalid chronology for review. Preserve the source record and correction reason.

### Business views

Users need a customer opportunity view, a next-action workload, a quotation history, a booking and readiness view, a handover and finance view, and a management exception summary. Detailed screen layouts and vendor controls follow the agreed functional baseline.

Existing sample field names are reference inputs. Proposed histories, permissions and evidence states have not been configured in a live system. [E05, E27, E29]

## Observable review scenarios

The scenario register contains 16 draft conditions and expected results linked to the functional behavior, parent needs and business acceptance conditions. All execution statuses are Not executed. Existing AC01 to AC10 remain unchanged.

| Scenario | Condition and proposed observable result |
|---|---|
| SCN02 | OPP016 has a future task without an actual attempt. The unattempted condition remains visible. |
| SCN04 | OPP007 receives a valid next task. Only the missing-action issue clears; quotation expiry remains. |
| SCN07 | OPP004 has pending dependencies and an overdue promise. Keep the blockers and original promise history. |
| SCN08 | OPP005 has ready finance and stock but no confirmed handover. Keep Booked and seek actual evidence. |
| SCN09 | Handover is confirmed with an unknown financial amount. Under the A06 proposal, retain delivery and flag incomplete finance. |
| SCN13 | The sample has 60 mature enquiries and 16 within-window deliveries. Show 26.7%, excluding the 20 recent enquiries. |
| SCN14 | An unauthorized financial correction is attempted. Deny the change under the agreed role model and preserve the business record. |

### Conditions before acceptance execution

- Agree the selected requirements, rules and unresolved clarifications, especially the Booked gate and A06 delivery rule.
- Confirm the configured system version, authorized reviewer roles, representative data and expected evidence.
- Execute the agreed scenarios, record actual results and defects, and retain any retest and acceptance decisions.

A prepared scenario is not a passed test. The blank functional review record captures actual decisions when a review takes place. The repository has no executed UAT or measured improvement. [E19, E31]

## Open clarifications and review control

The 20 source questions and seven design assumptions remain open. The eight clarification topics below refine the proposed behavior; they do not replace the source questions or record a decision.

| ID | Detailed clarification | Proposed review roles |
|---|---|---|
| FC01 | Purchase-intent matching | ST02, ST07 |
| FC02 | Contact and calendar settings | ST02, ST07 |
| FC03 | Next-action eligibility and priority | ST02, ST03 |
| FC04 | Quote validity and drive exceptions | ST02, ST05 |
| FC05 | Booking and commitment evidence | ST02, ST04, ST06 |
| FC06 | Delivery and financial-completeness rule | ST02, ST05, ST06, ST08 |
| FC07 | Access quality and integration | ST05, ST07 |
| FC08 | Cancellation and reversal treatment | ST05, ST06, ST08 |

Review roles: ST02 sales manager; ST03 sales consultants; ST04 finance coordinator; ST05 finance controller; ST06 inventory and delivery; ST07 CRM or IT; ST08 data analyst. The BRD defines the full responsibilities.

### Review and change control

Sales, finance, delivery, CRM or IT and measurement owners review the affected behavior and evidence. Record reviewer name, authority, date, specification IDs, decision, conditions and follow-up owner against this document version. Approval fields remain blank; implementation priority remains Not agreed.

For a change, assess its effect on the BRD, future-process activities, rules, logical data, scenarios and measurement definitions. Update the specification and traceability together while retaining the earlier version. Detailed system requirements, configuration, delivery planning and acceptance execution follow an agreed baseline and feasibility assessment.

The Business Analyst prepares and coordinates review. Scope, resources, budget and schedule require the relevant business authority. No stakeholder sign-off, implementation or business result is recorded. [E11, E23, E29, E30]
