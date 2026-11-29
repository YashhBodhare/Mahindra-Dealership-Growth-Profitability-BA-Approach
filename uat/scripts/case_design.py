"""Proposed business UAT designs. Actions below have not been executed."""
# ID, title, role, fixture, SYS/QUAL links, business acceptance, decision needs,
# design state, precondition, then three action and expected-result pairs.
CASES=[
 ('UAT01','Repeat contact for the same purchase intent','ST03','FIX-NEW','SYS01','BC02','SD03','Draft for review',
  'One customer and purchase intent already exist in a fresh test copy.',[
  ('Open the retained customer and opportunity and record their IDs, original enquiry time and source.','The original identity, timestamp and source are visible.'),
  ('Record another contact about that same buying intent and link it to the retained opportunity.','The contact becomes another activity under the same opportunity.'),
  ('Review the enquiry count and original record after saving.','No additional purchase enquiry is counted and original provenance remains unchanged.')]),
 ('UAT02','Shared phone number with a different buying intent','ST03','FIX-NEW','SYS01','BC02','SD03','Draft for review',
  'Approved intent-matching rules and separate test purchase intents are available.',[
  ('Prepare a second test buying intent that shares a contact number with the first.','The two distinct intentions and matching evidence are available for review.'),
  ('Submit the second intent through the agreed enquiry route.','A phone match alone does not silently merge different purchase intents.'),
  ('Inspect both links and the matching or correction history.','The approved matching decision and retained source links are reviewable.')]),
 ('UAT03','Enquiry without an available sales owner','ST02','FIX-NEW','SYS02','BC02','SD04','Draft for review',
  'The agreed assignment and substitute-owner rules are configured in the test environment.',[
  ('Create a test enquiry when the intended owner is unavailable.','The enquiry is retained instead of being dropped.'),
  ('Open the assignment review and apply the agreed substitute or pending-assignment route.','An accountable owner or explicit assignment exception is recorded.'),
  ('Review the management workload and retained ownership history.','Unassigned work remains visible until resolved through the agreed ownership process.')]),
 ('UAT04','Restricted contact and internal permission review','ST03','FIX-ROLE','SYS02;SYS03','BC02;BC07','SD04','Draft for review',
  'A test opportunity has unknown or restricted routine-contact permission.',[
  ('Open the test record and inspect its contact-permission basis.','The unknown or restricted status is visible.'),
  ('Attempt routine outreach through the test solution using the sales role.','The restricted action is prevented under the agreed permission rule.'),
  ('Create an internal permission-review task and inspect the opportunity.','Internal review remains possible without creating an outbound customer contact or a false Lost outcome.')]),
 ('UAT05','A future task does not establish attempted contact','ST03','FIX-016','SYS05;SYS06','BC03','SD05','Draft for review',
  'A fresh copy of OPP016 has its future task and no actual first attempt at the source cutoff.',[
  ('Open OPP016 at the retained cutoff and inspect activity and task records.','The future task is visible and no actual first-attempt event is present.'),
  ('Save or reschedule a permitted future task without logging an attempt.','The task remains planned work, not attempted contact.'),
  ('Refresh the response and customer-stage views.','The no-attempt condition remains; a conversation or Contacted event is not fabricated.')]),
 ('UAT06','No-answer attempt remains separate from conversation','ST03','FIX-016','SYS05;SYS07','BC03','SD05','Draft for review',
  'Permission and actual-attempt definitions are agreed; use a fresh test copy.',[
  ('Record a simulated actual attempt with timestamp, channel, actor and a no-answer outcome.','The actual attempt and its outcome are retained.'),
  ('Inspect conversation and qualification evidence.','No substantive conversation or completed qualification is inferred from no answer.'),
  ('Review the first-attempt measure and a permitted next task.','Response uses the actual attempt time; the next task remains a separate record.')]),
 ('UAT07','Staffed response threshold and calendar boundaries','ST02','FIX-TIME','SYS06','BC03','SD05','Draft for review',
  'The staffed calendar, target, timezone and timestamp precision have been agreed.',[
  ('On a fresh timing fixture, record the first attempt exactly at the agreed staffed-time target.','The attempt is within target at the exact boundary.'),
  ('On another fresh timing fixture, record the attempt one agreed precision unit beyond the target.','The attempt is reported as beyond target.'),
  ('Check an enquiry received outside staffed hours across the next agreed staffed interval.','Only staffed time is counted, using the agreed holidays, timezone and rule version.')]),
 ('UAT08','Missed test drive and authorized skip evidence','ST03','FIX-NEW','SYS07','BC04','SD05','Draft for review',
  'Drive-attendance and permitted-skip rules are agreed.',[
  ('Record a test-drive appointment and then a missed attendance outcome.','The appointment is retained without a completed-drive event.'),
  ('Record rebooking or the agreed authorized skip and its supporting reason.','The actual decision and required skip evidence are retained.'),
  ('Review qualification and next action.','Progress follows the approved rule without fabricated attendance or customer reasons.')]),
 ('UAT09','A relevant designated next action','ST03','FIX-007','SYS08','BC04','SD05','Draft for review',
  'Task eligibility, ownership and due-time conventions are agreed.',[
  ('Open OPP007 and review the missing designated task.','The missing-action condition is visible.'),
  ('Create and designate one relevant open task with purpose, owner and due timestamp.','The task is linked to OPP007 and the intended next customer decision.'),
  ('Review the work view and task history.','The missing-action condition resolves while unrelated opportunity conditions remain independently evaluated.')]),
 ('UAT10','Closed or unrelated work cannot cover the next action','ST03','FIX-007','SYS08','BC04','SD05','Draft for review',
  'Fresh OPP007 and separate unrelated or completed test tasks are available.',[
  ('Attempt to use an unrelated opportunity task as OPP007 designated next action.','The unrelated link cannot satisfy the next-action requirement.'),
  ('Attempt to use a completed task as the designated open next action.','Completed work does not cover the next open decision.'),
  ('Inspect the exception view and actionable validation feedback.','Missing relevant work remains visible and the user can identify the correction needed.')]),
 ('UAT11','Due-date changes preserve overdue history','ST02','FIX-TIME','SYS08;SYS04','BC04;BC07','SD05','Draft for review',
  'A fresh test opportunity has an eligible designated task due before the chosen cutoff.',[
  ('Review its current overdue condition and retain the original due timestamp.','The task is overdue under the agreed cutoff rule.'),
  ('Change the due date with authorized reason and review the current workload.','Current work reflects the revised due date and retained reason.'),
  ('Inspect historical due dates and review evidence.','The original due date and earlier overdue condition remain reviewable.')]),
 ('UAT12','Task resolution leaves independent quotation expiry','ST02','FIX-007','SYS08;SYS10;SYS20;SYS21','BC02;BC04','SD05','Draft for review',
  'Fresh OPP007 retains no designated task and its expired current quotation.',[
  ('Review OPP007 before change and record both issue conditions.','Missing next action and expired quotation are independently visible.'),
  ('Assign a valid relevant open task without changing the quotation.','The missing-action condition resolves, while the quotation remains expired.'),
  ('Refresh all flags and primary workload.','The remaining quotation issue stays visible and OPP007 is counted once in primary work.')]),
 ('UAT13','Expired or mismatched quotation at booking','ST03','FIX-007','SYS09;SYS10','BC04;BC05','SD01;SD05','Draft for review',
  'Approved current-quote and proposed booking checks are available in the reviewed baseline.',[
  ('Attempt to rely on the expired quote, then a quote for another configuration, for the test buying decision.','Neither is treated as a current matched authorized offer.'),
  ('Obtain and link approved current terms for the same intent and exact configuration.','The matched quote, validity convention and authorization evidence are recorded.'),
  ('Recheck booking eligibility without erasing prior offers.','The approved current-term gate is satisfied only by supported matched terms; prior versions remain.')]),
 ('UAT14','Quotation versions and itemized price basis','ST03','FIX-NEW','SYS09;SYS04','BC04;BC07','SD03;SD05','Draft for review',
  'Use a copied source quotation and agreed charge, discount and rounding conventions.',[
  ('Inspect the copied quotation configuration, price components, written total, currency and validity.','The customer price basis is visible and distinct from dealer contribution.'),
  ('Create an authorized revised quote with a recorded reason and current-version reference.','A new supported version becomes current without replacing prior terms.'),
  ('Review earlier and current versions and their history.','Both versions, authorization and relevant changes are reviewable on their stated price basis.')]),
 ('UAT15','Repeated booking event does not create another sale','ST03','FIX-NEW','SYS11','BC02;BC05','SD03','Draft for review',
  'A stable test source event ID and approved booking evidence are available.',[
  ('Submit a valid test booking event with order, opportunity and quote links.','One linked booking is retained.'),
  ('Replay that same identified source event through the test intake route.','It is recognized without a second booking or enquiry.'),
  ('Review the order count and processing receipt.','The count remains one for that business event and the duplicate processing outcome is reviewable.')]),
 ('UAT16','Original and revised delivery promises','ST02','FIX-004','SYS12;SYS04','BC05;BC07','SD01','Draft for review',
  'The commitment and correction authorities and evidence requirements are agreed.',[
  ('Open OPP004 and record the original promised date and past-promise condition.','The retained original commitment is visible.'),
  ('Record a supported revised promise, reason, responsible role and customer communication.','The current commitment reflects the evidenced revision.'),
  ('Review original promise history and historical breach reporting.','The earlier promise and its breach are not erased by the revision.')]),
 ('UAT17','Booking with an unsupported delivery date','ST02','FIX-NEW','SYS11;SYS12','BC05','SD01','Pending rule decision',
  'SD01 must be resolved and this case expected outcome baselined before execution.',[
  ('Prepare booking evidence where no delivery date is yet supportable.','The absence of a supportable promise is explicit; no date is invented.'),
  ('Apply the booking action selected in the approved SD01 rule.','If a date remains mandatory, Booked entry is prevented; if a pending-commitment route is approved, that route is used with a visible unresolved commitment.'),
  ('Inspect the resulting status, work assignment and rule evidence.','The observed branch matches the recorded SD01 decision; the unselected branch is removed from the execution baseline.')]),
 ('UAT18','Independent finance and inventory dependencies','ST04;ST06','FIX-004','SYS13','BC05','SD01;SD02','Draft for review',
  'Dependency ownership and review fields are agreed; use fresh OPP004.',[
  ('Review OPP004 finance documents and allocation states.','Documents pending and Allocation pending remain separate dependencies.'),
  ('Resolve one supported dependency in the test copy and retain the other with its owner.','Only the supported dependency changes.'),
  ('Review the delivery work view and customer commitment.','The remaining dependency stays visible and no handover is inferred.')]),
 ('UAT19','Ready finance and stock do not prove handover','ST06','FIX-005','SYS13;SYS14','BC05','SD02','Draft for review',
  'Fresh OPP005 retains ready finance and stock with no actual handover evidence.',[
  ('Review OPP005 finance, allocation and actual handover evidence.','Approved finance and Allocated stock are visible; handover remains unconfirmed.'),
  ('Attempt to record a delivered outcome without required handover evidence.','Readiness alone does not satisfy the delivery condition.'),
  ('Review order status and the required next investigation.','Booked remains until handover is established; an unevidenced delay cause is not assigned.')]),
 ('UAT20','Evidenced handover and late data entry','ST06','FIX-005','SYS14;SYS15;SYS04','BC05;BC07','SD02;SD04','Draft for review',
  'Handover evidence, authority and the approved status rule are available in the test copy.',[
  ('Record supported actual handover with an earlier event time and later entry time.','Both actual event time and entry time are retained with the evidence reference.'),
  ('Apply the authorized delivery or stale-status correction under the agreed rule.','The supported outcome and original and revised values are retained without another sale.'),
  ('Attempt a future completed-event timestamp and inspect the response.','A future timestamp cannot silently establish a completed handover; corrective feedback and original history remain.')]),
 ('UAT21','Handover with incomplete financial inputs','ST05;ST06','FIX-DEL','SYS16;SYS17','BC05;BC06','SD02','Pending rule decision',
  'A06 and SD02 must be resolved and this case expected status and reporting outcome baselined.',[
  ('Use a copied evidenced handover with one required financial amount unknown.','Physical event evidence and the unknown financial input are distinct.'),
  ('Apply the agreed SD02 delivery and financial-completeness rule.','If the separation proposal is approved, factual delivery is retained with incomplete finance; any alternative approved gate must be explicitly specified before this case runs.'),
  ('Review the delivered count, incomplete-finance work and retained history.','Observed status and reporting match the approved SD02 branch without erasing actual handover evidence or zero-filling the unknown.')]),
 ('UAT22','Unknown amount and genuine zero','ST05','FIX-DEL','SYS17;SYS18','BC06','SD02;SD03','Draft for review',
  'Finance has agreed required fields, currency, sign and recognition conventions.',[
  ('On one fresh delivered fixture, make a required acquisition amount unknown.','The amount remains unknown and financial completeness is not falsely established.'),
  ('On another fresh fixture, record a supported genuine zero for an applicable amount.','Zero remains a known supported value rather than a missing input.'),
  ('Review financial completeness, contribution and reconciliation work.','Incomplete records are disclosed separately; automatic zero-fill does not create complete contribution.')]),
 ('UAT23','Contribution total and complete-record coverage','ST05;ST08','FIX-BASE','SYS18;SYS24','BC01;BC06','SD02;SD03','Draft for review',
  'Restore the exact source sample and use the reviewed sample population and contribution definition.',[
  ('Review the source delivered population and required financial fields.','The defined source population contains 16 delivered transactions with complete sample inputs.'),
  ('Reconcile the contribution report against the retained transaction basis.','Total contribution is INR 920000 and mean contribution is INR 57500 for that population.'),
  ('Review report labels, completeness and any shared expenses.','Contribution is distinct from vehicle selling price and dealership profit; no future earnings uplift is implied.')]),
 ('UAT24','Cancellation before handover','ST03;ST05','FIX-NEW','SYS19;SYS23','BC05;BC06','SD02','Draft for review',
  'An evidenced test booking exists without actual handover and cancellation authority is agreed.',[
  ('Record a supported cancellation before handover on the fresh booking fixture.','The cancellation date, reason and order relationship are retained.'),
  ('Review enquiry, booking and delivered records.','The original booking and enquiry remain; no delivered event is created.'),
  ('Review the original enquiry cohort and any financial reversal.','Cohort membership is retained and any applicable reversal follows the agreed finance rule.')]),
 ('UAT25','Post-handover reversal preserves delivery history','ST05','FIX-DEL','SYS19;SYS04','BC06;BC07','SD02','Draft for review',
  'A copied delivered order and the reviewed return or reversal event policy are available.',[
  ('Record an authorized post-handover financial reversal with its evidence and reason.','The reversal is retained as a separate reviewed event.'),
  ('Inspect original handover, order and contribution history.','Actual handover and the original event history are not deleted or relabeled as a pre-handover cancellation.'),
  ('Review the finance report on its agreed recognition basis.','The correction is identifiable and its financial effect follows the stated policy.')]),
 ('UAT26','Independent flags and one primary assignment','ST02','FIX-BASE','SYS20;SYS21','BC02','SD05','Draft for review',
  'Restore the exact 80-record source sample and reviewed issue and assignment rules.',[
  ('Evaluate the five defined gap categories at the retained source cutoff.','Counts are G01 5, G02 4, G03 7, G04 12 and G05 5.'),
  ('Reconcile all flags and the primary opportunity workload.','There are 33 issue flags across 26 distinct opportunities, counted once in primary work.'),
  ('Inspect an overlapping case and its assigned primary action.','All applicable flags remain visible and primary assignment follows the agreed rule rather than a profit score.')]),
 ('UAT27','Mature cohort conversion and recent exclusions','ST08','FIX-BASE','SYS23;SYS24','BC01;BC06','SD05','Draft for review',
  'Restore the source snapshot, fixed cutoff and reviewed observation-window boundaries.',[
  ('Review the 80 distinct enquiries against the full 30-day observation window.','There are 60 mature and 20 recent enquiries at the source cutoff.'),
  ('Reconcile deliveries within the mature observation window.','The numerator is 16 and conversion is 16 divided by 60, displayed as 26.7 percent.'),
  ('Inspect lost, cancelled and recent record treatment and report basis.','Lost and cancelled enquiries retain their original cohort; the 20 recent enquiries are excluded from that denominator.')]),
 ('UAT28','Corrected data creates an identified report revision','ST08','FIX-BASE','SYS22','BC01;BC06','SD05','Draft for review',
  'The report snapshot, effective cutoff, extraction time and correction convention are agreed.',[
  ('Produce a report from the retained snapshot and record its identifiers and definitions.','The cutoff, extraction time, source revision and rule version are visible.'),
  ('Reproduce it from unchanged inputs, then make an authorized test correction and issue a revised report.','Unchanged inputs reproduce the same result; the correction creates an identified revised result.'),
  ('Inspect both versions and the correction evidence.','The earlier released report remains available and the change is not a silent overwrite.')]),
 ('UAT29','Unauthorized correction and authorized audit history','ST05;ST07','FIX-ROLE','SYS03;SYS04;QUAL01','BC07','SD04','Draft for review',
  'Approved role grants and separate unauthorized and authorized test accounts are available.',[
  ('Attempt a controlled financial correction using the account without the agreed authority.','The action is denied without exposing unauthorized records or changing the business record.'),
  ('Use the authorized account to record a supported correction.','The permitted correction follows the agreed record and field scope.'),
  ('Review protected history with an authorized reviewer.','Actor, entry time, record, original and revised values and reason are reviewable.')]),
 ('UAT30','Authorized report and export scope','ST02;ST08','FIX-ROLE','SYS03;SYS24;QUAL01','BC07','SD04','Draft for review',
  'Agreed role, operating-unit and field export permissions are available.',[
  ('Open the defined report using a scoped business or analyst account.','Only the agreed record and field scope is visible and any constrained population is identified.'),
  ('Export the permitted view and attempt a disallowed export or field request.','The permitted export follows the same scope; the disallowed action is denied.'),
  ('Inspect measure labels, units, filters, snapshot and financial basis in the export.','The export states its basis and preserves distinctions among bookings, delivered conversion, contribution and profit.')]),
 ('UAT31','Business usability against agreed task criteria','ST02;ST03;ST06','FIX-ROLE','QUAL06','BC07','SD06','Pending quality criteria',
  'QP06 tasks, representative users, supported devices, access needs and measurable criteria must be agreed first.',[
  ('Ask the named representative users to perform the agreed sales, exception and delivery-review task set.','The task and user context match the approved QP06 design.'),
  ('Capture agreed completion, misunderstanding and assistance evidence against the selected criteria.','Actual observations and assistance needs are retained for comparison with the reviewed criteria.'),
  ('Review results against the recorded QP06 criteria with the authorized business reviewer.','The decision follows agreed measurable criteria; no usability pass is assigned while those criteria remain unspecified.')]),
 ('UAT32','Complete enquiry-to-delivery business journey','ST02;ST03;ST05;ST06','FIX-NEW','SYS01;SYS05;SYS07;SYS08;SYS09;SYS10;SYS11;SYS12;SYS13;SYS14;SYS16;SYS17;SYS18;SYS24','BC01;BC02;BC03;BC04;BC05;BC06','SD01;SD02;SD03;SD04;SD05','Draft for review',
  'A reviewed baseline, working build, roles, isolated new-intent fixture and approved delivery and finance rules are available.',[
  ('Record the new buying intent, actual permitted contact, needs, current matched quotation and relevant next action.','Identity, actual activity, current terms and accountable work remain linked.'),
  ('Record supported booking and promises, reconcile funding and vehicle readiness, then record evidenced actual handover.','Booking, commitment, readiness and handover follow the approved rules with retained history.'),
  ('Reconcile finance and management reporting using the authorized roles.','The complete journey is traceable and reported on the approved event, population, currency and completeness bases.')])
]
