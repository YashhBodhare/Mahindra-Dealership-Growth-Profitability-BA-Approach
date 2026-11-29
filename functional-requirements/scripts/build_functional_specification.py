"""Build the proposed functional specification and its review registers."""
from pathlib import Path
import csv, json, hashlib
from docx_layout import create_document

STEP=Path(__file__).resolve().parents[1]
ROOT=STEP.parents[1]
NAME='Mahindra_Dealership_Functional_Requirements_Specification'
STATUS='Proposed for business and feasibility review'

def readcsv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(path,text):
    p=STEP/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
def csvwrite(path,rows):
    p=STEP/path;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

# FS IDs are proposed elaborations of the canonical requirements, not new approvals.
SPECS=[
 ('FS01','Purchase intent ownership and permission','FR01;NFR01','F01;F13','BC02;BC07','RULE01;RULE03','A01;A03;A07','ST02;ST03;ST07',
  'A new enquiry or repeat contact arrives.',
  'An authorized user can review the contact and existing purchase intents.',
  'Match the customer and buying intent; retain the original enquiry time and source; link repeat contact to the same opportunity; record one accountable sales owner and the permission basis.',
  'A shared phone number alone is insufficient to merge purchase intents. If ownership is unavailable, retain the enquiry and route an internal assignment exception. Suppress routine contact while permission is unknown or restricted; retain the internal review task.',
  'A linked purchase intent, original source and time, accountable owner or visible assignment exception, and a permission state remain reviewable.'),
 ('FS02','Actual first attempt and response clock','FR02;NFR01','F02;F06','BC03;BC07','RULE04','A02;A03;A07','ST02;ST03;ST07',
  'Permitted contact is attempted or response performance is reviewed.',
  'The opportunity is identified and the applicable contact permission and staffing calendar can be established.',
  'Record the actual attempt time, channel, actor and outcome. Keep substantive conversation evidence separate. Calculate staffed elapsed time from the original enquiry to the first actual attempt under the agreed calendar.',
  'A future task is not an attempt. No answer counts as an attempt but not a conversation. Missing permission or calendar data requires a visible review condition rather than a false compliant result. Preserve original and corrected event times.',
  'Attempt, conversation and planned work remain distinct; response results state the calendar, target, timezone and observation cutoff.'),
 ('FS03','Qualification and customer decision','SR01;FR03;FR04','F03;F05','BC04','RULE03;RULE06','A03;A04;A05','ST02;ST03',
  'A substantive conversation, drive outcome or changed buying plan is recorded.',
  'The record identifies the purchase intent and permitted contact.',
  'Record needs, budget basis, exact configuration and purchase timing. Retain the drive appointment and actual outcome or an authorized skip reason. Record proceed, later timing, decline or unresolved decision with evidence.',
  'A missed appointment is not a completed drive. Record rebooking or a permitted skip separately. Later timing requires an agreed next contact; a decline requires a loss reason. Do not infer customer reasons from a low sales count.',
  'The current buying position and next decision are visible without inventing attendance, a reason or a buying commitment.'),
 ('FS04','Designated next action and task history','FR03;NFR01','F06;F13','BC04;BC07','RULE03;RULE05','A02;A03;A07','ST02;ST03;ST07',
  'An eligible open case is created, a task completes, or timing and ownership change.',
  'The opportunity is identified and task eligibility follows the agreed contact and stage rules.',
  'Designate one relevant open task with purpose, owner and due timestamp. On completion, record the actual outcome and agree a replacement task or evidence-based closure. Retain earlier owners and due dates.',
  'An unrelated task does not cover the next customer decision. A restricted contact can retain an internal permission-review task. Changing a due date can change current work status but must preserve the earlier overdue history.',
  'Missing and overdue tasks remain distinct; completing a task neither closes the opportunity nor renews its quotation.'),
 ('FS05','Current matched quotation and version history','FR04;NFR01','F04;F05','BC04;BC07','RULE06','A05;A07','ST02;ST03;ST05;ST07',
  'A quote is issued, terms or configuration change, or a booking is considered.',
  'An identified purchase intent and sufficiently defined configuration exist.',
  'Retain quote ID, version, exact model and variant, itemized prices and charges, discounts, validity, terms and authorization evidence. Link the current matched quote to the opportunity and retain earlier versions.',
  'Expired, unmatched or unclear terms require reconfirmation and authorized current terms. Block reliance on an expired or mismatched offer for the proposed booking gate. Do not change validity because a task was assigned. A public price benchmark does not substitute for a customer quotation.',
  'The current offer and its independent validity can be reviewed alongside the task status; price and contribution remain separate.'),
 ('FS06','Booking evidence and delivery promises','FR05;NFR01','F07;F10','BC05;BC07','RULE02','A05;A06;A07','ST02;ST03;ST04;ST06',
  'The customer accepts applicable terms or a delivery commitment changes.',
  'The opportunity and current matched quotation are identified; booking evidence is available.',
  'Link the booking, opportunity and quote. Record order ID, booking event and evidence. Record the original delivery promise when made, its basis and the responsible owners. Retain every revised promise, reason and customer communication.',
  'Where a promise is not yet supportable, keep the commitment pending and visible for review rather than inventing a date. The proposed treatment of a booking without a promise requires agreement with the reference Booked entry gate. Repeated receipt of the same booking event must not create another order or enquiry.',
  'Booking status and the original and current promise remain distinct from readiness and handover.'),
 ('FS07','Funding allocation and readiness review','FR05;FR06','F08;F09;F10','BC05','RULE02;RULE07','A02;A05','ST02;ST04;ST06',
  'Readiness changes, a promise approaches or is overdue, or a delivery review occurs.',
  'The booking and required readiness checks are identified.',
  'Record funding or payment readiness, allocation, vehicle preparation, documents, other dependencies and customer availability separately. Give each outstanding item an owner and review date. Assign an accountable sales action and communicate a feasible commitment.',
  'Finance approval or allocation alone does not establish handover. An apparently ready overdue booking requires reconciliation against actual records and customer position; do not label finance or stock as the cause without evidence.',
  'All blockers and responsible functions are visible while the opportunity remains Booked until actual handover is established.'),
 ('FS08','Actual handover and authorized delivery status','FR05;NFR01','F11;F12','BC05;BC06;BC07','RULE02;RULE08','A05;A06;A07','ST02;ST05;ST06;ST07;ST08',
  'A handover occurs or a stale delivery status is investigated.',
  'The booking is identified, required readiness is reconciled and handover evidence is available.',
  'Record actual handover date and supporting evidence through the agreed authority. Keep actual event time distinct from entry time. The proposed future design preserves factual handover even while financial reconciliation remains incomplete.',
  'Do not create Delivered from finance and allocation alone. If evidence is missing, keep a review exception. Correct a stale status only with evidence and retained history. Apply the proposed Delivered and financial-completeness separation only after A06 is resolved.',
  'An evidenced delivery event and its actual date are retained independently of financial completeness under the agreed rule.'),
 ('FS09','Financial completeness and contribution','FR07;NFR01','F12','BC06;BC07','RULE08','A06;A07','ST05;ST07;ST08',
  'A confirmed delivery, financial correction, cancellation or reversal is reviewed.',
  'Finance has defined required transaction inputs, recognition basis and authorized reviewers.',
  'Reconcile required realization, acquisition, incentive, ancillary and variable-cost inputs on the stated basis. Distinguish unknown values from genuine zero values. Calculate contribution only for the disclosed complete population and retain correction and reversal history.',
  'A missing input remains unknown and creates a reconciliation item. Report complete and incomplete delivered records separately. Do not silently zero-fill an amount, erase a delivery date or represent contribution as dealership profit.',
  'Financial completeness and calculated contribution have a disclosed population, basis and correction history.'),
 ('FS10','Later timing loss and cancellation history','FR03;FR05;FR07','F05;F06;F07;F12','BC04;BC05;BC06','RULE01;RULE03;RULE08','A03;A05;A06','ST02;ST03;ST05;ST06;ST08',
  'A customer defers, declines or cancels a booking before handover.',
  'The opportunity, decision evidence and any linked order are identified.',
  'For later timing, record Nurture timing and a permitted next contact. For a decline, record Lost date and reason. For cancellation before handover, retain the original booking, record order cancellation and link the opportunity outcome; reconcile applicable reversals.',
  'Retain the enquiry in its original cohort. A canceled order is not a delivery. Post-handover returns or reversals require a distinct finance-reviewed event; do not erase the handover or relabel a delivered event as a pre-handover cancellation.',
  'Decision, booking, cancellation, delivery and financial events remain reviewable without changing the original enquiry denominator.'),
 ('FS11','Independent exception flags and primary work','FR06;NFR01','F10;F13','BC02;BC07','RULE07','A01;A02;A03;A07','ST02;ST07',
  'A record changes or an operational exception review is produced.',
  'The observation cutoff, approved rule versions and relevant source records are identified.',
  'Evaluate every applicable flag independently. Group by opportunity and show all remaining issues. Assign one accountable primary action using the separately agreed priority rule. Retain historical breaches and change reasons.',
  'Resolving one flag does not clear another. Do not add category counts to estimate unique customers or profit. Missing required evaluation data must be visible as a data-quality review condition, not silently treated as a clean record.',
  'One opportunity appears once in the primary workload count with all of its applicable flags preserved.'),
 ('FS12','Defined operational and benefit reporting','FR02;FR03;FR04;FR05;FR06;FR07','F02;F06;F10;F12;F13','BC01;BC03;BC04;BC05;BC06','RULE04;RULE08','A02;A06','ST02;ST05;ST08',
  'A manager or analyst requests operational or outcome reporting.',
  'Population, cutoff, timezone, rule version and source completeness are defined.',
  'Report response, missing and overdue tasks, quote expiry, past-promise bookings, mature delivered conversion and contribution completeness on their own defined bases. Retain cohort membership and separate current work from historical breaches.',
  'Exclude recent enquiries from a full-window conversion denominator. Keep the group scenario and operational sample independent. No benefit claim follows from flags, bookings or list-price value without agreed outcome and additional-cost evidence.',
  'Each measure states its numerator, denominator, time basis, exclusions and completeness; targets and future actuals remain unagreed or unmeasured.'),
 ('FS13','Authorized access and reviewable changes','NFR01','F01;F04;F06;F07;F11;F12;F13','BC07','RULE01;RULE05;RULE06;RULE08','A01;A07','ST02;ST05;ST07',
  'A user views, changes, exports or corrects a sensitive sales or financial record.',
  'Business and IT have agreed the role permissions and required history.',
  'Enforce agreed view, edit, correction and export authority. Retain actor, entry time, affected record, original and revised values and reason for controlled changes to ownership, tasks, quotations, promises, delivery and finance.',
  'Deny unauthorized actions without changing the business record. Do not allow silent overwrite of original enquiry time, quote history or actual handover. Detailed role permissions, retention, availability and recovery values remain review items.',
  'Sensitive information is accessible to authorized roles and material changes can be reviewed under the agreed retention and access model.')
]

spec_rows=[]
for x in SPECS:
    keys=['specification_id','capability','parent_requirement_ids','future_process_ids','business_acceptance_ids','business_rule_ids','assumption_ids','review_role_ids','trigger','preconditions','proposed_normal_behavior','proposed_exception_behavior','observable_result']
    row=dict(zip(keys,x));row.update(status=STATUS,implementation_priority='Not agreed',approved_by='',approval_date='');spec_rows.append(row)
csvwrite('registers/functional_behaviors.csv',spec_rows)

CLARIFICATIONS=[
 ('FC01','Purchase-intent matching','Agree evidence for matching, separate buying intents and authorized correction; a phone number alone is insufficient.','FS01','A01;A03;A07','Q02;Q10','ST02;ST07'),
 ('FC02','Contact and calendar settings','Agree permission states, holiday and staffing calendar, clock precision and response target; retain historical rule versions.','FS01;FS02;FS04;FS12','A02;A03','Q03;Q04;Q16','ST02;ST07'),
 ('FC03','Next-action eligibility and priority','Agree eligible open stages, permitted internal tasks, review cadence, primary-action priority and escalation.','FS04;FS11','A01;A02;A03','Q04;Q13;Q15','ST02;ST03'),
 ('FC04','Quote validity and drive exceptions','Agree validity precision, quotation authority, configuration matching and permitted drive skip evidence.','FS03;FS05','A04;A05','Q07;Q14','ST02;ST05'),
 ('FC05','Booking and commitment evidence','Agree mandatory booking evidence and treatment of an order with no supportable promise. The reference Booked gate requires a promised date.','FS06;FS07','A05','Q05;Q06;Q14','ST02;ST04;ST06'),
 ('FC06','Delivery and financial-completeness rule','Resolve A06 before changing the reference Delivered gate, event definitions or conversion reporting.','FS08;FS09;FS10;FS12','A06','Q05;Q08;Q09;Q12;Q14','ST02;ST05;ST06;ST08'),
 ('FC07','Access quality and integration','Agree role permissions, export authority, retention, expected volumes, availability, response and recovery needs, source systems and correction controls.','FS01;FS02;FS04;FS05;FS08;FS09;FS13','A07','Q10;Q14;Q16','ST05;ST07'),
 ('FC08','Cancellation and reversal treatment','Agree authority, event types, financial recognition and post-handover reversal handling without erasing original events.','FS09;FS10;FS12','A05;A06','Q08;Q09;Q12;Q14','ST05;ST06;ST08')
]
clar=[]
for x in CLARIFICATIONS:
 row=dict(zip(['clarification_id','topic','decision_needed','specification_ids','assumption_ids','source_question_ids','review_role_ids'],x));row.update(status='Open',decision='',decided_by='',decision_date='');clar.append(row)
csvwrite('registers/clarifications.csv',clar)

FIELD_GROUPS=[
 ('DG01','Customer and opportunity','customer_id;opportunity_id;created_at_ist;source_id;owner_id','Permission basis and distinct purchase-intent evidence','Retain original identifiers and source time; record authorized corrections rather than overwriting provenance.','FS01;FS13'),
 ('DG02','Attempts and conversations','activity_id;opportunity_id;type;event_at_ist;outcome;owner_id','Separate attempt evidence from conversation evidence and entry time','Use actual events; planned and completed task times have separate meanings.','FS02;FS03'),
 ('DG03','Designated next action','next_action_id;scheduled_at_ist;completed_at_ist;status;action;owner_id','Designation and due-date change history','The designated task must be linked, relevant and open; record actual completion separately.','FS04'),
 ('DG04','Quotation','quote_id;opportunity_id;candidate_id;issued_at_ist;valid_until_ist;written_total_inr;terms_confirmed','Version, detailed configuration and authorization history','Validate component basis and currency; current quote must belong to the same opportunity and configuration.','FS05'),
 ('DG05','Booking promises and readiness','order_id;booked_at_ist;promised_delivery_at_ist;finance_status;stock_status','Promise revisions, readiness evidence, blockers and their owners','Keep original promise, each revision and readiness functions separate; missing evidence remains visible.','FS06;FS07'),
 ('DG06','Handover and financial events','delivered_at_ist;cancelled_at_ist;net_vehicle_realization_inr;dealer_acquisition_cost_inr;recognized_incentives_inr;ancillary_net_income_inr;variable_selling_delivery_cost_inr','Handover evidence, financial-completeness state and retained correction/reversal events','Keep unknown distinct from zero; retain actual event and entry times; future timestamps and contradictory chronology require review.','FS08;FS09;FS10'),
 ('DG07','Exceptions access and reporting','opportunity_id;stage;stage_entered_at_ist','Rule version, calculation cutoff, independent flags, primary action and controlled change log','Report one opportunity in workload totals; retain all flags and the applicable measurement and authorization basis.','FS11;FS12;FS13')
]
csvwrite('registers/logical_data_requirements.csv',[dict(zip(['data_group_id','record_group','existing_sample_fields','proposed_additional_information','validation_need','specification_ids'],x),status='Logical requirement proposed for review') for x in FIELD_GROUPS])

SCENARIOS=[
 ('SCN01','FS01','FR01','BC02','Repeat contact concerns the same purchase intent.','Link a new activity to the existing opportunity; retain original enquiry time and source.','AC01'),
 ('SCN02','FS02','FR02','BC03','OPP016 has a future task but no actual first attempt at the cutoff.','Retain the unattempted condition; a scheduled task does not establish contact.','AC02'),
 ('SCN03','FS02','FR02','BC03','An actual attempt receives no answer.','Retain actual attempt and outcome; do not infer a substantive conversation.','AC02;AC10'),
 ('SCN04','FS04;FS05;FS11','FR03;FR04;FR06','BC02;BC04','OPP007 receives a valid next task while its quotation remains expired.','Clear only the missing-action condition; keep the independent quote-expiry condition.','AC03;AC09'),
 ('SCN05','FS03;FS04','SR01;FR03','BC04','A drive is missed or a permitted skip is proposed.','Record attendance outcome and rebooking or authorized skip evidence; do not record a false completed drive.',''),
 ('SCN06','FS05;FS06','FR04;FR05','BC04;BC05','A customer considers booking with an expired or mismatched quote.','Require current matched authorized terms before the proposed booking gate; keep prior versions.','AC03'),
 ('SCN07','FS06;FS07','FR05','BC05','OPP004 has pending finance documents and allocation and a promise past due.','Retain both dependencies and the historical promise breach; a future task does not satisfy the promise.','AC04'),
 ('SCN08','FS07;FS08','FR05','BC05','OPP005 has Approved finance and Allocated stock without confirmed handover.','Remain Booked while handover is unconfirmed; do not assign an unevidenced delay cause.','AC05'),
 ('SCN09','FS08;FS09','FR05;FR07','BC05;BC06','Actual handover is confirmed while a required financial input is unknown.','Under the A06 proposal, retain factual handover and flag incomplete finance; execution awaits the rule decision.','AC07'),
 ('SCN10','FS09','FR07','BC06','A required financial amount is unknown; another is a confirmed zero.','Preserve the distinction; do not report a complete contribution for the incomplete record.','AC07'),
 ('SCN11','FS10;FS12','FR05;FR07','BC05;BC06','A booking is cancelled before handover.','Retain booking and cancellation events, record no delivery and keep the original enquiry cohort.','AC08'),
 ('SCN12','FS11','FR06','BC02','The same opportunity has more than one applicable issue flag.','Retain every flag and count the opportunity once in the primary workload.','AC09'),
 ('SCN13','FS12','FR05;FR07','BC01;BC06','The sample includes 60 mature enquiries, 20 recent enquiries and 16 deliveries in the defined window.','Show 16/60=26.7%; exclude the 20 recent enquiries from that denominator and disclose the separate financial population.','AC07;AC08'),
 ('SCN14','FS13','NFR01','BC07','A user without the agreed authority attempts a controlled financial correction.','Deny the change and retain the business record; verify authorized changes retain reviewable history.',''),
 ('SCN15','FS02;FS04;FS05','FR02;FR03;FR04','BC03;BC04','A response threshold, task due time or quotation expiry is exactly at its boundary.','Evaluate under the agreed timestamp precision and rule; preserve a clear distinction between due now, overdue and expired.','AC10'),
 ('SCN16','FS06;FS08;FS13','FR05;NFR01','BC05;BC07','The same booking or handover event is received twice.','Retain one business event and its evidence; preserve the duplicate-source review trail without another sale or enquiry.','')
]
scenarios=[]
for x in SCENARIOS:
 row=dict(zip(['scenario_id','specification_ids','parent_requirement_ids','business_acceptance_ids','given_condition','proposed_expected_result','existing_acceptance_example_ids'],x));row.update(design_status='Draft for review',execution_status='Not executed',actual_result='',executed_by='',execution_date='');scenarios.append(row)
csvwrite('registers/review_scenarios.csv',scenarios)

requirements=readcsv(ROOT/'ba/business-requirements/registers/candidate_requirements.csv')
existing=readcsv(ROOT/'ba/business-requirements/registers/requirements_traceability.csv')
anc={x['requirement_id']:x for x in requirements}
def inherits(rid, path=()):
    if rid in path:raise ValueError('Cyclic parent requirement')
    out={rid}
    for p in anc[rid]['parent_requirement_ids'].split(';'):
        if p:out.update(inherits(p,path+(rid,)))
    return out
trace=[]
for row in existing:
 rid=row['requirement_id']
 linked=[x['specification_id'] for x in spec_rows if any(rid in inherits(p) for p in x['parent_requirement_ids'].split(';'))]
 row=dict(row);row['specification_ids']=';'.join(linked);row['review_scenario_ids']=';'.join(x['scenario_id'] for x in scenarios if set(linked)&set(x['specification_ids'].split(';')));row['functional_specification_status']=STATUS;trace.append(row)
csvwrite('registers/requirements_traceability.csv',trace)

sources=[{**{k:v for k,v in x.items() if k!='use_in_brd'},'use_in_specification':x['use_in_brd']} for x in readcsv(ROOT/'ba/business-requirements/registers/source_register.csv')]
for sid,path,title in [
 ('E29','ba/business-requirements/docs/business_requirements_document.md','Business Requirements Document'),
 ('E30','ba/business-requirements/registers/requirements_traceability.csv','BRD requirements traceability'),
 ('E31','ba/business-requirements/registers/business_acceptance.csv','Proposed business acceptance'),
 ('E32','ba/business-requirements/registers/success_measures.csv','Success measures'),
 ('E33','ba/business-requirements/registers/scope_boundaries.csv','Proposed scope boundaries')]:
 row={k:'' for k in sources[0]};row.update(source_id=sid,source_name=title,project_path=path,evidence_status='Proposed business review input; unapproved',use_in_specification='Business need, scope, requirements, acceptance and measurement basis for functional elaboration')
 sources.append(row)
csvwrite('registers/source_register.csv',sources)
snapshot=STEP/'data/source_snapshot.json'
if not snapshot.exists():write('data/source_snapshot.json',json.dumps({'purpose':'Functional specification input snapshot; intentional refresh requires evidence review','files':[{'source_id':x['source_id'],'path':x['project_path'],'sha256':hashlib.sha256((ROOT/x['project_path']).read_bytes()).hexdigest()} for x in sources]},indent=2)+'\n')
write('data/specification_status.json',json.dumps({'version':'1.0','status':STATUS,'specification_count':13,'canonical_requirement_count':14,'review_scenario_count':16,'open_clarification_count':8,'source_question_count':20,'design_assumption_count':7,'approved_requirements':0,'approved_specifications':0,'acceptance_tests_executed':0,'implementation_completed':False,'measured_benefit':False,'budget_status':'Not agreed','delivery_schedule_status':'Not agreed'},indent=2)+'\n')
write('templates/functional_review.csv','review_id,reviewer_name,role_id,confirmed_authority,review_date,document_version,specification_ids,scenario_ids,evidence,decision,conditions,follow_up_owner,due_date\n')

pages=[]
pages.append([
 ('title','Mahindra Dealership\nFunctional Requirements Specification'),
 ('subtitle','Enquiry Follow Up Quotation and Delivery Controls'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0'),
 ('meta','Status  Proposed for business and feasibility review'),
 ('h2','Purpose'),
 ('p','Define the observable process and system behavior needed to support the Business Requirements Document. This specification explains what users record, what the selected solution must retain, how exceptions are handled and what reviewers should be able to verify.'),
 ('h2','Problem and intended outcome'),
 ('p','The enquiry sample contains missing actual first attempts, missing or overdue follow-up tasks, expired current quotations and bookings past promised delivery. The proposed behavior keeps customer decisions, actions, quotation terms, readiness, actual handover and financial completeness distinct so teams can identify the work requiring attention.'),
 ('h2','Business scope'),
 ('p','The detailed scope is the XUV 3XO enquiry-to-delivery journey in one proposed pilot operating unit serving Mumbai–Thane. Existing customer and process evidence must inform the selected configuration. Detailed model comparison, cost analysis and campaign design belong to their separate analytical workstreams.'),
 ('h2','How to read the references'),
 ('definitions',[
  ('OPP','One customer purchase opportunity. OPP005 and OPP007 identify enquiry records; they are not vehicle models.'),
  ('BRD and requirements','The Business Requirements Document states business needs and scope. BR, SR, FR and NFR identify business, stakeholder, functional and quality requirements.'),
  ('FS','A proposed functional specification. FS01 to FS13 elaborate the existing 14 candidate requirements; they do not record an approval.'),
  ('Other links','F identifies a future-process activity, ST a stakeholder role, RULE a working rule, BC a business acceptance condition, AC an existing acceptance example, M a measure and E a source.'),
  ('Review references','A identifies a design assumption, Q a source question, FC a detailed clarification and SCN a proposed review scenario.')]),
 ('source','The BRD, future-process design and source rules remain review inputs. Scope, rules, authority, implementation priority, quality values, budget and schedule require agreement. No implementation or acceptance-test execution is recorded. [E17, E23, E29, E31]')])

pages.append([
 ('h1','Functional coverage and evidence baseline'),
 ('p','The illustrative group context covers four hypothetical outlets and 900 deliveries against an assumed plan of 1,080 over three months. Dealer contribution is ₹8.19 crore and profit before tax is ₹3.60 crore on stated assumptions. Vehicle selling price, dealer contribution and profit have different meanings. This group scenario is independent of the 80-record XUV 3XO sample. [E01]'),
 ('p','At the fixed cutoff of 28 November 2026 at 00:00 IST, 60 enquiries have a full 30-day window and 16 reached delivery within it: 16 ÷ 60 = 26.7%. Twenty recent enquiries are excluded from that denominator. Five issue categories contain 33 flags across 26 distinct opportunities. They do not establish a cause or recoverable profit. [E05, E06, E07]'),
 ('table',['ID','Proposed capability','Main parent needs'],[[x[0],x[1],x[2].replace(';',', ')] for x in SPECS],[.62,4.25,2.03]),
 ('source','The traceability register links each capability to future activities, business acceptance, rules, assumptions and review roles. All 14 candidate requirements retain their source IDs, statements and approval status. [E17, E22, E30]')])

def section(sid,include=('trigger','preconditions','proposed_normal_behavior','proposed_exception_behavior','observable_result')):
    s=next(x for x in spec_rows if x['specification_id']==sid)
    blocks=[('h2',sid+' '+s['capability']),('source','Parent needs '+s['parent_requirement_ids'].replace(';',', ')+'  |  Process '+s['future_process_ids'].replace(';',', ')+'  |  Review '+s['assumption_ids'].replace(';',', '))]
    labels={'trigger':'Trigger','preconditions':'Preconditions','proposed_normal_behavior':'Proposed behavior','proposed_exception_behavior':'Exceptions and controls','observable_result':'Observable result'}
    blocks.append(('definitions',[(labels[k],s[k]) for k in include]));return blocks

pages.append([('h1','Purchase intent and actual contact')]+section('FS01')+section('FS02')+[
 ('h2','Response settings and time boundaries'),
 ('p','The working proposal is a first attempt within 30 staffed minutes, Monday–Saturday 10:00–19:00. Count only staffed intervals and pause the clock outside them. At exactly the agreed target, an attempt is within target; a breach requires elapsed time greater than the target. Validate precision, holidays and permission exceptions under FC02. These settings remain proposals, not an implemented service commitment.'),
 ('source','OPP016 illustrates the distinction: a future task does not establish an actual attempt at the sample cutoff. [E04, E05, E18, E23]')])

pages.append([('h1','Customer decisions and next actions')]+section('FS03')+section('FS04')+[
 ('h2','Current work and historical breaches'),
 ('p','A task is overdue when it is still open and its due timestamp is earlier than the observation cutoff under the agreed precision. Due exactly at the cutoff is due now. A later due date can alter the current workload, but the earlier due date and any past breach remain in history. Stage eligibility, restricted-contact review and escalation require agreement under FC03.'),
 ('source','An opportunity remains open until an evidenced outcome supports a stage change. Task completion alone is not a customer buying decision. [E18, E22, E28]')])

pages.append([('h1','Quotation terms and booking readiness')]+section('FS05')+[
 ('h2','Itemized terms and configuration'),
 ('table',['Information','Required interpretation'],[
  ['Vehicle and variant','Match the exact configuration, fuel, transmission and other relevant choices to the offered vehicle.'],
  ['Price components','Retain vehicle price, registration, insurance, accessories, discounts and the written total on a disclosed basis.'],
  ['Validity and authority','Retain issued time, valid-until time or date, conditions, authorizing role and customer-facing reference.'],
  ['Version and relationship','Retain previous versions; identify the current quote and link it to its own opportunity and order.']],[1.65,5.25]),
 ('h2','Independent validity'),
 ('p','Under the proposed timestamp rule, expiry occurs when the valid-until timestamp is earlier than the cutoff. At an exact boundary, follow the agreed precision. A date-only validity requires an explicit end-of-day and timezone rule before implementation; it must not be silently converted. Confirm these details under FC04.'),
 ('p','For OPP007, assigning a relevant task can resolve the missing-action issue. Its quotation remains expired until current authorized terms are established. Sales must still confirm the customer’s buying plans and applicable offer.'),
 ('source','Public prices are market benchmarks. A contribution assumption such as ₹65,000 is retained dealer earnings on a stated basis; it is not a vehicle selling price. [E01, E04, E05, E18, E27]')])

pages.append([('h1','Booking promises and delivery readiness')]+section('FS06')+section('FS07')+[
 ('h2','Commitment and event integrity'),
 ('p','The reference Booked entry rule requires a promised date. The future process allows the commitment to be recorded when supportable. FC05 makes that difference explicit for business review; the specification does not silently replace the reference gate. Repeated receipt of the same source event must link to its retained event rather than count as another booking.'),
 ('source','OPP004 has pending finance documents and allocation. OPP005 is recorded with Approved finance and Allocated stock, but neither establishes handover. Their causes and actions need evidence review. [E03, E05, E22, E28]')])

pages.append([('h1','Handover evidence and delivery status')]+section('FS08')+[
 ('h2','A06 delivery and financial rule decision'),
 ('p','The reference Delivered entry rule combines physical delivery with complete financial inputs. The future-state proposal records actual handover and its actual date independently, with a separate financial-completeness state. This is an unresolved business rule change. Finance, sales, delivery and measurement owners must agree the status, event and reporting definitions before configuration or acceptance.'),
 ('table',['Observed condition','Proposed treatment'],[
  ['Readiness without handover evidence','Keep Booked and investigate actual records; do not infer a completed sale.'],
  ['Confirmed handover with complete financial inputs','Retain the delivered event and reconcile contribution on the stated basis.'],
  ['Confirmed handover with an unknown required amount','Under the A06 proposal, preserve factual delivery and flag incomplete finance; the rule remains for agreement.'],
  ['A stale or incorrect recorded date','Use authorized evidence-based correction with original and revised values and reason.']],[2.35,4.55]),
 ('h2','Event time and entry time'),
 ('p','A handover performed on one date and entered later retains both meanings. A correction must not reset the original enquiry time, erase promise history or create a second delivered vehicle. Confirm accepted evidence and correction authority under FC06 and FC07.'),
 ('source','Acceptance of this proposed behavior is dependent on A06. Historical reference definitions remain preserved in the source files. [E03, E23, E28, E29]')])

pages.append([('h1','Finance outcomes and retained history')]+section('FS09')+section('FS10')+[
 ('h2','Contribution and profit basis'),
 ('p','On the sample transaction basis, contribution equals net vehicle realization minus acquisition cost, plus recognized incentives and ancillary net income, minus variable selling and delivery cost. Required inputs and recognition rules need finance confirmation. Dealership profit also deducts the relevant shared expenses. Do not infer either amount from public list prices.'),
 ('source','The source sample has 16 delivered transactions with ₹9.20 lakh total contribution and ₹57,500 mean contribution. These are sample statistics, not the price of a car or an expected future benefit. [E05, E07, E18, E31]')])

pages.append([('h1','Operational exceptions and accountable work')]+section('FS11')+[
 ('h2','Source gap conditions'),
 ('table',['Gap','Source condition at the fixed cutoff','Cases'],[
  ['G01','Open booking with its promised delivery timestamp before the cutoff and no recorded actual handover.', '5'],
  ['G02','No recorded actual first attempt and elapsed staffed time beyond the proposed response target.', '4'],
  ['G03','An eligible open opportunity has no designated relevant open next task.', '7'],
  ['G04','An eligible open opportunity has a designated open task whose due time is before the cutoff.', '12'],
  ['G05','An open Quote sent opportunity has an expired current quotation.', '5']],[.58,5.62,.7]),
 ('p','These counts reconcile to 33 issue flags across 26 distinct opportunities. Missing and overdue designated tasks contain 19 distinct opportunities in the sample. All flag conditions, missing-data treatment and primary-work assignment must use the agreed rule version; priority is not a profit score.'),
 ('h2','Current and historical views'),
 ('p','Show current actionable exceptions separately from historical response or promise breaches. Preserve evidence when a flag is resolved. An exception with missing data remains visible for review rather than disappearing into a clean or compliant category.'),
 ('source','The gap categories describe record conditions, not verified causes. The source diagnosis and flag memberships remain unchanged. [E05, E06, E18, E25]')])

pages.append([('h1','Reporting access and change history')]+section('FS12')+section('FS13')+[
 ('h2','Measurement and quality parameters'),
 ('p','The reporting basis retains M01 to M06 from the BRD. Targets, post-change actuals and attributable implementation costs require agreement and evidence. Role permissions, source-system interfaces, expected data volumes, retention, availability, system response and recovery values remain open under FC07; no numerical technical service level is established here.'),
 ('source','Operational artifact checks verify consistency and traceability. They do not constitute business acceptance or execution of a configured dealership system. [E25, E27, E29, E32]')])

pages.append([
 ('h1','Logical information and source interfaces'),
 ('p','The logical data register maps existing sample fields to additional information needed by the proposed behavior. It describes business information and controls, not a physical database schema. Missing source fields require discovery and feasibility review.'),
 ('table',['Record group','Information requiring explicit review'],[[x[1],x[3]] for x in FIELD_GROUPS],[2.15,4.75]),
 ('h2','Input and output boundaries'),
 ('bullets',[
  'Inputs include enquiries, contact activity, appointment outcomes, authorized quotations, order events, finance and inventory evidence, and actual handover records.',
  'Outputs include the linked opportunity record, relevant next-action work, independent exceptions, delivery evidence, financial completeness and defined management measures.',
  'Confirm the actual system of record, field ownership, transfer method, identifiers, timestamp conventions and correction route before defining an API, import or migration.',
  'Reconcile received and accepted records and route missing links, duplicate events and invalid chronology for review. Preserve the source record and correction reason.']),
 ('h2','Business views'),
 ('p','Users need a customer opportunity view, a next-action workload, a quotation history, a booking and readiness view, a handover and finance view, and a management exception summary. Detailed screen layouts and vendor controls follow the agreed functional baseline.'),
 ('source','Existing sample field names are reference inputs. Proposed histories, permissions and evidence states have not been configured in a live system. [E05, E27, E29]')])

pages.append([
 ('h1','Observable review scenarios'),
 ('p','The scenario register contains 16 draft conditions and expected results linked to the functional behavior, parent needs and business acceptance conditions. All execution statuses are Not executed. Existing AC01 to AC10 remain unchanged.'),
 ('table',['Scenario','Condition and proposed observable result'],[
  ['SCN02','OPP016 has a future task without an actual attempt. The unattempted condition remains visible.'],
  ['SCN04','OPP007 receives a valid next task. Only the missing-action issue clears; quotation expiry remains.'],
  ['SCN07','OPP004 has pending dependencies and an overdue promise. Keep the blockers and original promise history.'],
  ['SCN08','OPP005 has ready finance and stock but no confirmed handover. Keep Booked and seek actual evidence.'],
  ['SCN09','Handover is confirmed with an unknown financial amount. Under the A06 proposal, retain delivery and flag incomplete finance.'],
  ['SCN13','The sample has 60 mature enquiries and 16 within-window deliveries. Show 26.7%, excluding the 20 recent enquiries.'],
  ['SCN14','An unauthorized financial correction is attempted. Deny the change under the agreed role model and preserve the business record.']],[.85,6.05]),
 ('h2','Conditions before acceptance execution'),
 ('bullets',[
  'Agree the selected requirements, rules and unresolved clarifications, especially the Booked gate and A06 delivery rule.',
  'Confirm the configured system version, authorized reviewer roles, representative data and expected evidence.',
  'Execute the agreed scenarios, record actual results and defects, and retain any retest and acceptance decisions.']),
 ('source','A prepared scenario is not a passed test. The blank functional review record captures actual decisions when a review takes place. The repository has no executed UAT or measured improvement. [E19, E31]')])

pages.append([
 ('h1','Open clarifications and review control'),
 ('p','The 20 source questions and seven design assumptions remain open. The eight clarification topics below refine the proposed behavior; they do not replace the source questions or record a decision.'),
 ('table',['ID','Detailed clarification','Proposed review roles'],[
  [x[0],x[1],x[6].replace(';',', ')] for x in CLARIFICATIONS],[.65,4.45,1.8]),
 ('source','Review roles: ST02 sales manager; ST03 sales consultants; ST04 finance coordinator; ST05 finance controller; ST06 inventory and delivery; ST07 CRM or IT; ST08 data analyst. The BRD defines the full responsibilities.'),
 ('h2','Review and change control'),
 ('p','Sales, finance, delivery, CRM or IT and measurement owners review the affected behavior and evidence. Record reviewer name, authority, date, specification IDs, decision, conditions and follow-up owner against this document version. Approval fields remain blank; implementation priority remains Not agreed.'),
 ('p','For a change, assess its effect on the BRD, future-process activities, rules, logical data, scenarios and measurement definitions. Update the specification and traceability together while retaining the earlier version. Detailed system requirements, configuration, delivery planning and acceptance execution follow an agreed baseline and feasibility assessment.'),
 ('source','The Business Analyst prepares and coordinates review. Scope, resources, budget and schedule require the relevant business authority. No stakeholder sign-off, implementation or business result is recorded. [E11, E23, E29, E30]')])

create_document(pages,STEP/(NAME+'.docx'))
md=[]
for page in pages:
    for x in page:
        kind=x[0]
        if kind in ('title','h1','h2'):md +=[{'title':'# ','h1':'## ','h2':'### '}[kind]+x[1].replace('\n',' '),'']
        elif kind=='table':
            md +=['| '+' | '.join(x[1])+' |','|'+'|'.join('---' for _ in x[1])+'|']
            md +=['| '+' | '.join(row)+' |' for row in x[2]];md +=['']
        elif kind=='bullets':md +=['- '+a for a in x[1]]+['']
        elif kind=='definitions':md +=['**'+a+'.** '+b+'\n' for a,b in x[1]]+['']
        else:md +=[x[1],'']
write('docs/functional_requirements_specification.md','\n'.join(md))
write('README.md','''# Functional Requirements Specification

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: proposed for business and feasibility review.** Thirteen functional capabilities elaborate the 14 existing candidate requirements for enquiry handling, next actions, quotation control, booking, delivery, financial completeness and access.

- [Professional specification](Mahindra_Dealership_Functional_Requirements_Specification.docx)
- [Readable specification](docs/functional_requirements_specification.md)
- [Functional behavior register](registers/functional_behaviors.csv)
- [Consolidated requirements traceability](registers/requirements_traceability.csv)
- [Logical data requirements](registers/logical_data_requirements.csv)
- [Open detailed clarifications](registers/clarifications.csv)
- [Draft review scenarios](registers/review_scenarios.csv)
- [Source register](registers/source_register.csv)
- [Blank functional review record](templates/functional_review.csv)

The specification preserves the source requirement IDs and unapproved status. A06 retains the open decision about the Delivered gate and financial completeness. FC05 also identifies the reference Booked gate and the proposed treatment of an unsupported promise. The source questions, assumptions and acceptance examples remain unchanged. Sixteen review scenarios are prepared; none has been executed.

From the repository root, validate with:

```bash
python3 ba/functional-requirements/scripts/validate_functional_specification.py
```

Rebuild with python-docx installed:

```bash
python3 ba/functional-requirements/scripts/build_functional_specification.py
```

The builder writes only this deliverable. Render and inspect every Word page after a content change. Source hashes remain frozen until an intentional evidence review.

[Return to Business Analysis](../README.md)
''')
print(STEP/(NAME+'.docx'))
