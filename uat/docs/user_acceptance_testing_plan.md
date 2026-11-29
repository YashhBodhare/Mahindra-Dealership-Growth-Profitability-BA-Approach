# Mahindra Dealership User Acceptance Testing Plan

Business Scenarios, Execution Evidence and Acceptance

Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0

Status  Prepared for review  |  Execution not started

### Purpose

Prepare business users to check whether the selected, configured solution supports the agreed XUV 3XO enquiry-to-delivery work in one pilot operating unit serving Mumbai–Thane. The plan defines business cases, expected outcomes, test data, entry conditions, defect handling, evidence and acceptance records.

### Position in the delivery process

UAT planning can develop alongside requirements and solution design. Actual UAT follows a working configuration or build and the relevant system and integration testing. Business representatives then execute agreed scenarios and assess suitability for their work before the applicable acceptance and release decision. Solution mapping alone does not make a solution ready for UAT.

### Current preparation

This pack contains 32 draft business test cases with 96 action and expected-result pairs. Twelve entry conditions and six technical prerequisite records remain Not assessed. No configured build, execution result, defect, business sign-off or achieved benefit is recorded.

**UAT.** User Acceptance Testing. Business users execute agreed work scenarios and compare actual outcomes with reviewed expected results.

**OPP.** One customer purchase opportunity. OPP005 and OPP007 are enquiry IDs, not vehicle models. Test cases use isolated copies of source records.

**Test and role codes.** UAT identifies a business test case, RC an entry-readiness condition and PE technical prerequisite evidence. FIX identifies an isolated test-data setup; ST identifies a stakeholder role.

**Requirement links.** BR means business, SR stakeholder, FR functional and NFR nonfunctional requirement. FS is a functional capability; SYS and QUAL identify system behavior and quality requirements.

**Acceptance and source links.** BC identifies a proposed business acceptance condition, VER a verification condition, SOL a proposed change, SD a system decision, QP a quality parameter and E a source.


The requirements and implementation alternatives remain proposed and unselected. The pack is acceptance preparation, with actual result and sign-off fields blank. [E29, E40, E44, E45, E48, E52]

## Business scope and test evidence

UAT covers linked customer intent, actual contact, qualification, next actions, quotations, booking commitments, readiness, actual handover, financial completeness, reporting and authorized access. It checks observable business behavior and whether the agreed records and controls support the work.

| Business area | Representative case coverage |
|---|---|
| Identity and permitted work | UAT01 to UAT04 preserve purchase intent, ownership and contact permission. |
| Contact and next action | UAT05 to UAT12 separate actual events, drive outcomes, relevant tasks and independent flags. |
| Quotes and bookings | UAT13 to UAT17 cover current terms, versions, repeat bookings and original promises. |
| Readiness handover and finance | UAT18 to UAT25 distinguish dependencies, actual delivery, missing amounts and event history. |
| Reporting access and full journey | UAT26 to UAT32 cover counts, cohorts, report revisions, permissions, usability and end-to-end work. |

### Retained baseline

The source has 80 distinct enquiries, with 60 mature and 20 recent at 28 November 2026 at 00:00 IST. Sixteen within-window deliveries give 16 ÷ 60 = 26.7%. Five selected gap categories contain 33 flags across 26 distinct opportunities. Baseline tests use an exact reset of that snapshot, without earlier case mutations.

The 16 delivered sample transactions have ₹9.20 lakh total contribution and ₹57,500 mean contribution on their stated basis. These are different from vehicle prices and dealership profit. The separate four-outlet scenario with 900 deliveries and ₹3.60 crore profit before tax remains business context, not an expected UAT improvement.

Detailed model and cost analysis and marketing campaign design remain separate workstreams. Technical load, recovery, capacity and retention tests supply prerequisite evidence; the business UAT pack does not report them as executed. [E01, E05, E06, E07, E40, E43]

## Participants and responsibilities

Business roles are proposed participants. Names, account grants, execution dates and acceptance authority require confirmation. The Business Analyst prepares and coordinates the cases and traceability; that role does not itself provide business sign-off.

| Role | Proposed UAT responsibility |
|---|---|
| ST03 Sales consultants | Execute customer intent, activity, qualification, task, quotation and booking cases. |
| ST02 Sales manager | Review operational fit, priorities, exceptions, commitment work and case outcomes. |
| ST04 Finance coordinator; ST05 Finance controller | Check funding, financial completeness, contribution basis, corrections and reversal cases. |
| ST06 Inventory and delivery | Check allocation, preparation, actual handover evidence and delivery records. |
| ST08 Data analyst | Reconcile cohorts, populations, source counts and report definitions. |
| ST07 CRM or IT team | Provide the controlled build, accounts, resets, technical evidence and defect investigation. |
| ST01 Business authority or sponsor | Confirm the scope, review authority, exit criteria and final acceptance decision. |
| ST10 Business Analyst | Maintain cases, expected outcomes, coverage, review records and defect or retest coordination. |

### Run context

Before execution, identify the run, environment, build, agreed baseline and rule versions, named testers, source fixture revision and evidence location. Use authorized business-role accounts. Retain separate run records and prior evidence when the build or expected outcomes change.

Named business testers, role grants and acceptance authority remain for confirmation. [E11, E42, E44, E51]

## Entry conditions

All entry-readiness records are Not assessed. Record evidence, reviewer and date when assessed. An accepted exclusion also needs its decision reference. Entry evidence supports a human entry decision; it does not automatically authorize execution.

| ID | Condition | Evidence to confirm |
|---|---|---|
| RC01 | Business scope and requirement baseline | Confirm selected scope, requirement versions, business acceptance conditions and a reviewable solution baseline. |
| RC02 | Open rules and conditional designs | Resolve the applicable Booked, Delivered, cancellation and financial rule decisions; baseline UAT17 and UAT21 expected outcomes. |
| RC03 | Working test solution | Identify the configured build, isolated environment, available features and controlled change process. |
| RC04 | Earlier technical testing | Review system and integration test evidence and relevant known defects before business execution. |
| RC05 | Quality prerequisite evidence | Agree QP criteria and review the applicable technical evidence PE01 to PE06, including accepted exceptions. |
| RC06 | Business reviewers and accounts | Name the business testers and decision authority; confirm scoped role accounts and permissions. |
| RC07 | Isolated data and reset | Prepare source copies and constructed fixtures, validate the fixed baseline and prove reset between independent cases. |
| RC08 | Reviewed cases and expected results | Review all selected case versions and expected results, including QP06 criteria and UAT31. |
| RC09 | Defect and exception process | Agree severity, triage, fix/retest, blocked-case and accepted-exception handling. |
| RC10 | Run context and evidence capture | Record run, build, environment and baseline identifiers and the method for storing accessible evidence. |
| RC11 | Time and reporting conventions | Agree staffed calendar, target, validity precision, cohort boundaries and report revision treatment. |
| RC12 | Exit and acceptance authority | Agree exit criteria, in-scope case selection and who may accept outcomes and residual issues. |

Open source questions, A06, SD01 to SD06, quality parameters and solution dependencies remain open. UAT preparation does not resolve them. Execution dates and resource commitments remain unagreed. [E23, E35, E43, E44, E51]

## Case design test data and unresolved outcomes

Every case has a stable ID, proposed business role, precondition, fixture, three actions and step-specific expected results. The execution workbook keeps planned outcomes separate from tester inputs, actual results, evidence and defect or exception references.

### Isolated data and reset

The fixture register distinguishes exact source copies from constructed test setups. Restore fresh data for independent cases. Baseline cohort, financial and issue-count tests must use the unchanged 80-record snapshot. New test enquiries, reversals or task edits from another case must not contaminate that baseline.

FIX-NEW uses clearly separate synthetic test identifiers. FIX-ROLE requires agreed authorized and unauthorized accounts. FIX-TIME derives exact boundaries from the agreed calendar and precision. Prepare field mappings and reset evidence in the actual selected solution before execution.

| Case | Unresolved expectation | Required review |
|---|---|---|
| UAT17 | Booking when a delivery date is not supportable | Resolve SD01 and retain only the selected expected branch in the run baseline. |
| UAT21 | Handover with incomplete finance | Resolve A06 and SD02, then baseline the expected status and reporting behavior. |
| UAT31 | Business usability | Agree QP06 representative tasks, users, devices, access needs and measurable criteria. |

### Test selection and priority

Review the case set against the selected scope, business risk and dependencies before agreeing execution priority. Proposed test priority remains Not agreed. A scope exclusion needs an authorized reason and its effect on coverage. A conditional or blocked case cannot be counted as passed.

The source dataset remains unchanged. Test actions describe proposed isolated execution; they are not completed customer activity or live dealership records. [E05, E35, E40, E43, E44]

## Contact and independent quotation checks

### UAT05 A future task does not establish attempted contact

Fixture FIX-016  |  Conditions BC03  |  Design Draft for review

Precondition: A fresh copy of OPP016 has its future task and no actual first attempt at the source cutoff.

| Action | Expected result |
|---|---|
| Open OPP016 at the retained cutoff and inspect activity and task records. | The future task is visible and no actual first-attempt event is present. |
| Save or reschedule a permitted future task without logging an attempt. | The task remains planned work, not attempted contact. |
| Refresh the response and customer-stage views. | The no-attempt condition remains; a conversation or Contacted event is not fabricated. |

### UAT12 Task resolution leaves independent quotation expiry

Fixture FIX-007  |  Conditions BC02, BC04  |  Design Draft for review

Precondition: Fresh OPP007 retains no designated task and its expired current quotation.

| Action | Expected result |
|---|---|
| Review OPP007 before change and record both issue conditions. | Missing next action and expired quotation are independently visible. |
| Assign a valid relevant open task without changing the quotation. | The missing-action condition resolves, while the quotation remains expired. |
| Refresh all flags and primary workload. | The remaining quotation issue stays visible and OPP007 is counted once in primary work. |

Record actual outcomes and evidence in the Execution sheet when these cases run. Both cases currently remain Not executed. [E05, E45, E53]

## Handover and financial rule checks

### UAT19 Ready finance and stock do not prove handover

Fixture FIX-005  |  Conditions BC05  |  Design Draft for review

Precondition: Fresh OPP005 retains ready finance and stock with no actual handover evidence.

| Action | Expected result |
|---|---|
| Review OPP005 finance, allocation and actual handover evidence. | Approved finance and Allocated stock are visible; handover remains unconfirmed. |
| Attempt to record a delivered outcome without required handover evidence. | Readiness alone does not satisfy the delivery condition. |
| Review order status and the required next investigation. | Booked remains until handover is established; an unevidenced delay cause is not assigned. |

### UAT21 Handover with incomplete financial inputs

Fixture FIX-DEL  |  Conditions BC05, BC06  |  Design Pending rule decision

Precondition: A06 and SD02 must be resolved and this case expected status and reporting outcome baselined.

| Action | Expected result |
|---|---|
| Use a copied evidenced handover with one required financial amount unknown. | Physical event evidence and the unknown financial input are distinct. |
| Apply the agreed SD02 delivery and financial-completeness rule. | If the separation proposal is approved, factual delivery is retained with incomplete finance; any alternative approved gate must be explicitly specified before this case runs. |
| Review the delivered count, incomplete-finance work and retained history. | Observed status and reporting match the approved SD02 branch without erasing actual handover evidence or zero-filling the unknown. |

UAT21 is conditional. Its alternative gate must be fully specified from the approved decision before execution; this plan does not select that rule. [E03, E23, E35, E44]

## Financial and cohort reconciliation checks

### UAT23 Contribution total and complete-record coverage

Fixture FIX-BASE  |  Conditions BC01, BC06  |  Design Draft for review

Precondition: Restore the exact source sample and use the reviewed sample population and contribution definition.

| Action | Expected result |
|---|---|
| Review the source delivered population and required financial fields. | The defined source population contains 16 delivered transactions with complete sample inputs. |
| Reconcile the contribution report against the retained transaction basis. | Total contribution is INR 920000 and mean contribution is INR 57500 for that population. |
| Review report labels, completeness and any shared expenses. | Contribution is distinct from vehicle selling price and dealership profit; no future earnings uplift is implied. |

### UAT27 Mature cohort conversion and recent exclusions

Fixture FIX-BASE  |  Conditions BC01, BC06  |  Design Draft for review

Precondition: Restore the source snapshot, fixed cutoff and reviewed observation-window boundaries.

| Action | Expected result |
|---|---|
| Review the 80 distinct enquiries against the full 30-day observation window. | There are 60 mature and 20 recent enquiries at the source cutoff. |
| Reconcile deliveries within the mature observation window. | The numerator is 16 and conversion is 16 divided by 60, displayed as 26.7 percent. |
| Inspect lost, cancelled and recent record treatment and report basis. | Lost and cancelled enquiries retain their original cohort; the 20 recent enquiries are excluded from that denominator. |

These are reference checks on the retained source population. Passing them would establish behavior on the test data, not increased sales or profit in an operating dealership. [E01, E05, E07]

## Execution records defects and retesting

Begin only after the recorded entry decision and reviewed run baseline. For each action, compare the actual business outcome with the expected result, retain evidence, and record the final case result. A formula checking the workbook is not an executed business test.

| Result | Use |
|---|---|
| Not executed | No case execution has been recorded. This is the initial state of all 32 cases. |
| Pass | The executed case meets its reviewed expected outcomes with complete evidence and run context. |
| Fail | One or more expected outcomes are not met. Link the observed result and defect record. |
| Blocked | Execution cannot complete because a required condition is unavailable. Retain reason and evidence. |
| Not applicable | A documented authorized scope decision excludes the case. It is not a pass. |

### Defect record

Record a defect only from an actual observed discrepancy. Include the case and run, build and environment, expected and actual behavior, reproducible actions, evidence, business impact, agreed severity, assigned role and status. Severity reflects the observed impact under the agreed scheme; no defect or severity finding is pre-populated here.

### Triage and retest

The relevant business role and technical team review the issue, scope the fix and record the resolution. Retest on the identified build with reset data and retained evidence. Review related cases where a shared rule or source changes. Retain the original failure and link the retest; do not overwrite it with a later pass.

The execution, defect and acceptance templates have blank actuals. The workbook reports incomplete result records separately and shows Not run when no valid Pass or Fail result is recorded. [E19, E37, E45]

## Technical evidence and acceptance coverage

All 24 system behaviors have planned business UAT coverage. Access and usability quality also have direct business cases. Response, recovery, capacity and retention quality need reviewed technical prerequisite evidence; a business user is not being asked to perform a load or recovery test.

| ID | Quality area | Acceptance route |
|---|---|---|
| PE01 | Access QP01 | Technical permission evidence plus UAT29 and UAT30 scoped business checks. |
| PE02 | Response QP02 | Reviewed technical response evidence under the agreed volume and workload. |
| PE03 | Recovery QP03 | Reviewed availability, recovery-time and acceptable data-loss-point evidence. |
| PE04 | Capacity QP04 | Reviewed load, concurrency and duplicate-event evidence at the agreed scale. |
| PE05 | History QP05 | Reviewed retention, retrieval and protected history evidence for the agreed duration. |
| PE06 | Usability QP06 | Agreed task criteria and readiness evidence, then UAT31 with business users. |

### Traceability

The registers retain all 14 source requirement rows and add planned UAT case links. Separate tables map all 30 system requirements to direct UAT or prerequisite evidence, and all seven business acceptance conditions to relevant cases. The links describe planned verification coverage and do not establish executed or accepted coverage.

Business outcomes such as increased deliveries and earnings need later operating evidence and attributable costs. UAT checks whether the agreed work, controls and measurement basis are suitable; it does not demonstrate a financial improvement merely because a case passes.

All six technical prerequisite records remain Not assessed. Source quality values remain unagreed, and existing source verification conditions remain Not executed. [E29, E31, E40, E43, E45, E50]

## Exit criteria and acceptance decision

Agree the exit criteria before execution. The proposed review requires a complete record for the selected in-scope cases, agreed expected outcomes met or individually accepted exceptions, resolved or explicitly accepted residual issues, reviewed technical prerequisites and traceable business evidence.

### Pass rate and completeness

A pass rate uses recorded Pass results divided by recorded Pass plus Fail results. Blocked, Not executed and Not applicable cases are displayed separately. Execution coverage uses recorded Pass plus Fail results against the planned case count. A high rate on a partial run does not establish completion or acceptance.

### Acceptance record

The authorized business reviewers record the run, build and baseline, evidence reviewed, decision, unresolved issues, accepted conditions, responsible follow-up roles and dated decision reference. The Sign-off sheet is a blank decision record. No business reviewer, signature, acceptance date or release approval has been supplied.

### Conditional acceptance or rejection

If conditions remain, record their business effect, accepted exception reference and required resolution or monitoring. A rejection retains its reasons and required corrective work. The applicable release authority makes the release decision using UAT and the wider delivery evidence; a workbook summary does not make that decision.

### Current status

The UAT plan and execution template are prepared for review. Thirty-two cases and 96 test actions have been designed. All cases remain Not executed, entry readiness and technical evidence remain Not assessed, and actual results, defects and sign-off records remain blank. Implementation, achieved benefit, execution schedule and budget remain unrecorded or unagreed.

UAT preparation is the current BA focus. Configuration or build, earlier technical testing, business execution, acceptance and release each require their own evidence. [E29, E43, E44, E45, E51, E54]
