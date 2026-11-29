"""Build a proposed SRS and linked review registers without altering prior sources."""
from pathlib import Path
import csv,json,hashlib
from docx_layout import create_document

STEP=Path(__file__).resolve().parents[1]
ROOT=STEP.parents[1]
NAME='Mahindra_Dealership_System_Requirements_Specification'
STATUS='Proposed for business and technical review'
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def put(rel,text):
    p=STEP/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
def csvwrite(rel,rows):
    p=STEP/rel;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ids(x):return set(filter(None,x.split(';')))
FS=readcsv(ROOT/'ba/functional-requirements/registers/functional_behaviors.csv')
F={x['specification_id']:x for x in FS}

# Each statement is a proposed system obligation. No row records an approval.
SYSTEM=[
 ('SYS01','Purchase intent identity','FS01',
  'The system shall retain stable customer and opportunity IDs, original enquiry timestamp and source; repeat contact about the same buying intent shall link to the existing opportunity.',
  'Repeat contact adds an activity without another enquiry; a shared phone number alone cannot authorize a merge.'),
 ('SYS02','Ownership and contact permission','FS01;FS04',
  'The system shall retain one accountable sales owner or an explicit assignment exception, record the permission basis, and prevent routine outreach through the solution while permission is unknown or restricted.',
  'A restricted case retains its history and may receive an internal review task without creating an outbound contact.'),
 ('SYS03','Authorized record scope','FS13',
  'The system shall enforce the agreed view, edit, correction and export permissions against the user role, record scope and information category before returning data or committing a change.',
  'An unauthorized read, update or export is denied; no business record is changed and denied records are not disclosed.'),
 ('SYS04','Controlled change history','FS13',
  'The system shall retain actor, entry timestamp, record reference, original and revised values and reason for controlled changes to ownership, tasks, quotation terms, promises, handover and financial inputs.',
  'An authorized correction is reviewable with both values; the original enquiry and material event history remain available.'),
 ('SYS05','Attempts conversations and tasks','FS02;FS03',
  'The system shall store actual contact attempt time, actor, channel and outcome separately from substantive conversation evidence and future-task scheduling or completion timestamps.',
  'A future task leaves the no-attempt condition unchanged; a no-answer attempt does not create a substantive conversation.'),
 ('SYS06','Versioned response clock','FS02;FS12',
  'The system shall calculate staffed elapsed time from the original enquiry to the first actual attempt, or to the cutoff if unattempted, using the identified calendar, timezone, precision and target version.',
  'At the agreed threshold the attempt is within target; elapsed time greater than it is a breach. Missing rule inputs yield an explicit review condition.'),
 ('SYS07','Qualification and drive evidence','FS03',
  'The system shall retain buying needs, budget basis, configuration, timing and evidenced customer decision, and distinguish a drive appointment from actual attendance, rebooking and an authorized skip.',
  'A missed drive cannot produce a completed-drive event; later timing, decline and an unresolved decision remain distinct.'),
 ('SYS08','Designated action and overdue history','FS04',
  'The system shall link the designated relevant open task to the opportunity, purpose, owner and due timestamp, expose missing or overdue work for eligible open cases, and retain designation, ownership and due-date changes.',
  'Only a valid linked open task covers the designated action. A changed due date does not erase an earlier overdue condition.'),
 ('SYS09','Current quotation and price basis','FS05',
  'The system shall retain quote identity, version, opportunity, exact configuration, currency, itemized components, written total, validity and authorization evidence, and preserve earlier versions when current terms change.',
  'A mismatched opportunity or configuration cannot be accepted as the current matched quotation; price components and total remain inspectable.'),
 ('SYS10','Independent quotation validity','FS05;FS06',
  'The system shall evaluate quotation expiry independently of task changes and require current matched authorized terms before the proposed booking gate; the evaluation shall state the validity convention and cutoff.',
  'Adding a task to OPP007 leaves its expired quotation visible. Date-only validity is not silently converted to a timestamp rule.'),
 ('SYS11','Linked booking and repeat events','FS06',
  'The system shall link booking evidence to one order, opportunity and quote, and recognize repeated receipt of the same source booking event through its agreed stable identity without counting another order or enquiry.',
  'Replaying one identified event creates no additional booking; an event with unresolved identity or links is held for review.'),
 ('SYS12','Original and revised delivery promises','FS06;FS07',
  'The system shall retain the original delivery promise, every revision, reason, responsible role and customer communication, while keeping an unsupported commitment visible for review without inventing a date.',
  'The original promise remains inspectable after revision. Treatment of Booked without a promise is conditional on FC05 and SD01.'),
 ('SYS13','Separate readiness dependencies','FS07',
  'The system shall retain funding or payment readiness, allocation, vehicle preparation, documents and customer availability separately, including outstanding items, evidence, responsible functions and next review dates.',
  'Approved finance and allocated stock do not create handover. Every unresolved dependency remains visible to its authorized reviewer.'),
 ('SYS14','Evidence before delivery status','FS08',
  'The system shall require actual handover evidence, actual event date and authorized status-change authority before recording a delivered outcome; readiness alone shall not satisfy that condition.',
  'OPP005 remains Booked while handover is unconfirmed. A stale status can be corrected only with retained supporting evidence.'),
 ('SYS15','Event chronology and corrections','FS06;FS08;FS13',
  'The system shall distinguish actual event time from entry time, reject a future timestamp used as a completed event, and prevent a contradictory new event or correction from silently replacing accepted history.',
  'A late entry retains the actual event date and later entry time. Imported chronology conflicts are routed for review with the original source retained.'),
 ('SYS16','Delivery and financial completeness','FS08;FS09',
  'Under the A06 proposal, the system shall retain evidenced physical handover independently of financial completeness and apply the Delivered status and reporting rule selected by the recorded business decision.',
  'An unknown required financial amount creates a reconciliation item without erasing handover; implementation of the proposed gate awaits SD02.'),
 ('SYS17','Known zero and unknown financial amounts','FS09',
  'The system shall retain required financial amounts with their currency, basis and source evidence, distinguish an unknown input from a confirmed zero, and route invalid or inconsistent financial values for authorized review.',
  'A missing acquisition cost remains unknown; a confirmed zero ancillary amount remains zero. No automatic zero-fill makes the record complete.'),
 ('SYS18','Contribution and coverage','FS09;FS12',
  'The system shall calculate contribution only on the stated complete-input population and disclose delivered records with incomplete financial inputs separately from the complete count and calculated amount.',
  'The report discloses complete and incomplete delivered records and calculation basis; it does not label contribution as dealership profit.'),
 ('SYS19','Cancellation and reversal history','FS10',
  'The system shall preserve the original enquiry and booking, record evidenced pre-handover cancellation separately from a delivered event, and retain post-handover returns or financial reversals as distinct reviewed events.',
  'Cancellation does not remove the enquiry from its original cohort or erase the booking; a later reversal does not delete actual handover.'),
 ('SYS20','Independent issue evaluation','FS11',
  'The system shall evaluate each applicable G01 to G05 condition independently against the selected cutoff and rule version, preserve all remaining flags and expose missing evaluation inputs as a separate review condition.',
  'Resolving a missing task leaves an independent expired-quote flag. Missing evidence is not silently classified as a clean result.'),
 ('SYS21','One primary assignment per opportunity','FS11',
  'The system shall count each opportunity once in the primary workload view, retain all applicable issue flags, and record its accountable primary action under the separately agreed assignment and escalation rule.',
  'The fixed sample reconciles 33 flags to 26 distinct opportunities; flag counts do not become a profit or priority score.'),
 ('SYS22','Repeatable reporting snapshot','FS12',
  'The system shall identify the effective cutoff, extraction time, source snapshot or revision, timezone and rule version for a report, and retain prior released results when later entries or corrections change a recalculation.',
  'The same inputs and rule version reproduce the same results; a later source correction produces an identified revision rather than a silent overwrite.'),
 ('SYS23','Mature enquiry conversion','FS12',
  'The system shall use the original enquiry timestamp for full-window eligibility and within-window delivery, retain lost and cancelled enquiries in their original cohort, and exclude recent enquiries from that full-window denominator.',
  'At the fixed sample cutoff, 16 within-window deliveries divided by 60 mature enquiries is 26.7%; the 20 recent enquiries are excluded.'),
 ('SYS24','Defined reports and authorized exports','FS12;FS13',
  'The system shall disclose measure definitions, filters, units, population, observation window, exclusions and completeness in reports and exports, and apply the same agreed record and field access controls to exported information.',
  'An export identifies its basis and contains only authorized fields; bookings, listed vehicle value, contribution and profit retain distinct labels.')
]
QUALITY=[
 ('QUAL01','Access control verification','FS13','QP01','Verify every agreed role and record-scope permission, including denied reads, changes, corrections and exports; denied actions shall leave the business record unchanged.','A signed permission matrix and successful agreed allow and deny checks are required before access acceptance.'),
 ('QUAL02','Response under agreed workload','FS12;FS13','QP02','Measure the agreed user operations and reporting response distribution under the specified data volume, concurrent workload and test environment.','Response thresholds, percentile, operations and workload remain Not agreed; acceptance is blocked until specified.'),
 ('QUAL03','Availability and recoverability','FS13','QP03','Measure availability over the agreed operating window and demonstrate restoration to the agreed recovery time and acceptable data-loss point.','Operating window, availability threshold, recovery time and recovery point remain Not agreed.'),
 ('QUAL04','Capacity and concurrent changes','FS12;FS13','QP04','Demonstrate agreed capacity and concurrent operations without duplicate business events or silent loss of a controlled update; reject or reconcile conflicting changes visibly.','Volumes, concurrent users, peak workload and conflict-resolution convention remain Not agreed.'),
 ('QUAL05','History retention and retrieval','FS13','QP05','Demonstrate reviewable change and event history for the agreed retention period with authorized retrieval and preserved original values.','Retention duration, retrieval expectations and authorized history access remain Not agreed.'),
 ('QUAL06','Usability of the business tasks','FS04;FS11;FS13','QP06','Evaluate representative authorized users completing agreed sales, exception and delivery review tasks, including understanding status and validation messages.','Task set, supported devices, accessibility needs and measurable completion criteria remain Not agreed.')
]
sysrows=[]
for sid,title,fs,statement,fit in SYSTEM:
    sysrows.append(dict(system_requirement_id=sid,requirement_type='System behavior',title=title,functional_specification_ids=fs,proposed_statement=statement,verification_method='Controlled demonstration and record inspection',fit_criterion=fit,quality_parameter_id=''))
for sid,title,fs,qp,statement,fit in QUALITY:
    sysrows.append(dict(system_requirement_id=sid,requirement_type='System quality',title=title,functional_specification_ids=fs,proposed_statement='The solution shall support the following agreed verification: '+statement,verification_method='Controlled test and evidence inspection after parameters are agreed',fit_criterion=fit,quality_parameter_id=qp))
for row in sysrows:
    for field,new in [('parent_requirement_ids','parent_requirement_ids'),('business_acceptance_ids','business_acceptance_ids'),('assumption_ids','assumption_ids')]:
        row[new]=';'.join(sorted(set().union(*(ids(F[x][field]) for x in ids(row['functional_specification_ids'])))))
    row.update(status=STATUS,implementation_priority='Not agreed',approved_by='',approval_date='')
csvwrite('registers/system_requirements.csv',sysrows)

PARAMETERS=[
 ('QP01','Role and record access','Agree the exact role, record, field, correction and export permissions.','ST02;ST05;ST07','SD04'),
 ('QP02','Operation and report response','Agree operation set, percentile, response limit, data volume and workload.','ST02;ST07','SD06'),
 ('QP03','Availability and recovery','Agree operating window, availability measure, recovery time and acceptable data-loss point.','ST01;ST05;ST07','SD06'),
 ('QP04','Capacity and concurrent work','Agree data volumes, concurrent users, peak activity and conflict handling.','ST02;ST07','SD03;SD06'),
 ('QP05','History retention and retrieval','Agree history retention, retrieval expectations and authorized review scope.','ST05;ST07','SD04;SD06'),
 ('QP06','Usability and access needs','Agree representative tasks, supported devices, accessibility needs and measurable completion criteria.','ST02;ST03;ST06;ST07','SD06')
]
params=[]
for x in PARAMETERS:
    row=dict(zip(['quality_parameter_id','parameter','definition_to_agree','review_role_ids','decision_ids'],x));row.update(threshold_or_policy='Not agreed',measured_result='Not measured',status='Open',agreed_by='',agreement_date='');params.append(row)
csvwrite('registers/quality_parameters.csv',params)

INTERFACES=[
 ('IF01','Enquiry and contact activity','Sales or CRM source; actual system to confirm','Source event ID; customer and opportunity links; original enquiry source; actual and entry times; permission basis; attempt or conversation outcome','Validate identity, timestamp meaning and links; retain repeated contact under the same buying intent.','SYS01;SYS02;SYS05;SYS06;SYS07'),
 ('IF02','Authorized quotation terms','Sales with authorized commercial reviewer','Quote and version IDs; opportunity; exact configuration; currency; components; written total; issue and validity convention; authorization evidence','Do not substitute a public price for a customer quote. Quarantine missing or mismatched links; retain versions and stated terms.','SYS09;SYS10'),
 ('IF03','Booking and commitment events','Sales and order source; actual system to confirm','Source event and order IDs; opportunity and quote links; booking evidence; original and revised promise; reason and communication evidence','Recognize replayed events; retain the original commitment. Do not invent a date to satisfy a stage gate.','SYS11;SYS12;SYS15;SYS19'),
 ('IF04','Funding and financial inputs','Finance coordinator and controller','Funding or payment state; required amounts; currency and basis; completeness; correction and reversal event references','Keep unknown distinct from zero; validate numeric type and stated sign convention; retain the source and finance-reviewed correction.','SYS13;SYS16;SYS17;SYS18;SYS19'),
 ('IF05','Allocation readiness and handover','Inventory and delivery source; actual system to confirm','Order and vehicle or allocation reference; readiness evidence; outstanding items and owner; actual handover and entry times; supporting evidence','Finance readiness or allocation does not create handover. Reconcile contradictions and preserve actual and recorded time.','SYS13;SYS14;SYS15;SYS16'),
 ('IF06','Reports and exports','Authorized managers and analysts','Authorized fields; measure definitions; units; filters; population; cutoff; rule and snapshot version; completeness and exclusions','Apply the agreed access scope and identify any constrained view; distinguish physical delivery, conversion, contribution and profit.','SYS20;SYS21;SYS22;SYS23;SYS24')
]
csvwrite('registers/interface_contracts.csv',[dict(zip(['interface_id','logical_exchange','proposed_source_or_recipient','minimum_information_to_confirm','validation_and_reconciliation','system_requirement_ids'],x),transport_and_actual_system='Not selected',status='Proposed contract; source mapping and technical review pending',decision_ids='SD03;SD04;SD05') for x in INTERFACES])

ROLES=[
 ('ST01','Commercial sponsor','Agreed business summaries and outcome measures','View authorized summaries; agree scope and success basis','Detailed record or financial access requires a separate agreed grant.'),
 ('ST02','Sales manager','Confirmed operating unit and assigned team','Review ownership, tasks, exceptions and delivery commitments','Unit scope and quotation or correction authority require explicit confirmation.'),
 ('ST03','Sales consultants','Assigned opportunities and permitted customer activity','Record needs, actual contact, tasks, quotations and booking evidence','No automatic authority for financial correction or delivery sign-off.'),
 ('ST04','Finance coordinator','Authorized funding and payment dependencies','Update supported readiness evidence and outstanding finance work','Contribution adjustments and recognition require controller authority.'),
 ('ST05','Finance controller','Authorized financial and reconciliation records','Review completeness, financial corrections, contribution basis and reversals','Access to other units and exports follows explicit record and field scope.'),
 ('ST06','Inventory and delivery','Authorized order readiness and handover records','Record allocation, preparation, outstanding work and evidenced handover','Status-change and date-correction authority must be separately agreed.'),
 ('ST07','CRM or IT representative','Approved configuration, identities and technical review scope','Maintain agreed roles, controlled configuration and technical evidence','Administrative capability does not itself grant all customer or financial data.'),
 ('ST08','Data analyst','Approved analysis records, fields and populations','Reconcile definitions and produce authorized measurement outputs','Export scope and any customer identifiers require explicit access review.')
]
csvwrite('registers/proposed_access_model.csv',[dict(zip(['stakeholder_id','role','proposed_record_scope','proposed_operations','restriction_to_confirm'],x),status='Proposed for role and business review',decision_ids='SD04',approved_by='',approval_date='') for x in ROLES])

DECISIONS=[
 ('SD01','Booked gate and unsupported promise','Agree whether and how a booking with no supportable delivery date is recorded; reconcile with the reference Booked entry rule.','FC05','A05','SYS11;SYS12','ST02;ST04;ST06'),
 ('SD02','Delivered gate and financial completeness','Resolve A06 status, event and reporting definitions before implementing the separation of factual handover and financial completeness.','FC06;FC08','A06','SYS14;SYS16;SYS18;SYS19;SYS23','ST02;ST05;ST06;ST08'),
 ('SD03','Source identity and exchange contracts','Confirm actual systems, source owners, event identities, mapping, atomic record boundary, batch receipts, replay and concurrent-change treatment.','FC01;FC07','A01;A07','SYS01;SYS11;SYS15;SYS22;QUAL04','ST02;ST05;ST06;ST07'),
 ('SD04','Access and retained history','Agree authentication mechanism, exact role and record scope, export authority, correction permissions and protected history access.','FC07','A01;A07','SYS02;SYS03;SYS04;SYS24;QUAL01;QUAL05','ST02;ST05;ST07'),
 ('SD05','Time rules and report revisions','Agree staffed calendar, holidays, timestamp precision, validity convention, full observation-window boundaries and corrected-history reporting.','FC02;FC03;FC04;FC06','A02;A05;A06','SYS06;SYS08;SYS10;SYS15;SYS22;SYS23','ST02;ST05;ST07;ST08'),
 ('SD06','Quality fit and delivery feasibility','Agree quality parameters and measurable acceptance criteria, supported environment, operational ownership, effort, resources and delivery constraints.','FC07','A07','QUAL01;QUAL02;QUAL03;QUAL04;QUAL05;QUAL06','ST01;ST02;ST05;ST06;ST07')
]
dec=[]
for x in DECISIONS:
    row=dict(zip(['decision_id','topic','decision_needed','functional_clarification_ids','assumption_ids','system_requirement_ids','review_role_ids'],x));row.update(status='Open',decision='',decided_by='',decision_date='');dec.append(row)
csvwrite('registers/system_decisions.csv',dec)

old_scenarios=readcsv(ROOT/'ba/functional-requirements/registers/review_scenarios.csv')
verifications=[]
for i,row in enumerate(sysrows,1):
    scenario_ids=';'.join(x['scenario_id'] for x in old_scenarios if ids(x['specification_ids'])&ids(row['functional_specification_ids']))
    verifications.append(dict(verification_id=f'VER{i:02d}',system_requirement_id=row['system_requirement_id'],functional_specification_ids=row['functional_specification_ids'],existing_review_scenario_ids=scenario_ids,method=row['verification_method'],proposed_expected_evidence=row['fit_criterion'],quality_parameter_id=row['quality_parameter_id'],design_status='Draft verification condition',execution_status='Not executed',actual_result='',executed_by='',execution_date=''))
csvwrite('registers/verification_conditions.csv',verifications)

old_trace=readcsv(ROOT/'ba/functional-requirements/registers/requirements_traceability.csv')
trace=[]
for row in old_trace:
    n=dict(row);linked=[x['system_requirement_id'] for x in sysrows if ids(row['specification_ids'])&ids(x['functional_specification_ids'])]
    n['system_requirement_ids']=';'.join(linked);n['verification_ids']=';'.join(x['verification_id'] for x in verifications if x['system_requirement_id'] in linked);n['system_specification_status']=STATUS;trace.append(n)
csvwrite('registers/requirements_traceability.csv',trace)

sources=[{**{k:v for k,v in x.items() if k!='use_in_specification'},'use_in_srs':x['use_in_specification']} for x in readcsv(ROOT/'ba/functional-requirements/registers/source_register.csv')]
for sid,path,title in [
 ('E34','ba/functional-requirements/registers/functional_behaviors.csv','Functional behavior baseline'),
 ('E35','ba/functional-requirements/registers/clarifications.csv','Open functional clarifications'),
 ('E36','ba/functional-requirements/registers/logical_data_requirements.csv','Logical data requirements'),
 ('E37','ba/functional-requirements/registers/review_scenarios.csv','Unexecuted functional review scenarios'),
 ('E38','ba/functional-requirements/docs/functional_requirements_specification.md','Functional Requirements Specification'),
 ('E39','ba/functional-requirements/registers/requirements_traceability.csv','Functional traceability')]:
    row={k:'' for k in sources[0]};row.update(source_id=sid,source_name=title,project_path=path,evidence_status='Proposed review input; no approval or executed acceptance result',use_in_srs='Elaborate the functional behavior into system obligations and proposed verification evidence');sources.append(row)
csvwrite('registers/source_register.csv',sources)
if not (STEP/'data/source_snapshot.json').exists():put('data/source_snapshot.json',json.dumps({'purpose':'SRS version 1.0 source snapshot; intentional refresh requires review','files':[{'source_id':x['source_id'],'path':x['project_path'],'sha256':hashlib.sha256((ROOT/x['project_path']).read_bytes()).hexdigest()} for x in sources]},indent=2)+'\n')
put('data/system_specification_status.json',json.dumps({'version':'1.0','status':STATUS,'system_behavior_count':24,'system_quality_count':6,'total_system_requirements':30,'functional_capability_count':13,'canonical_requirement_count':14,'logical_interface_count':6,'proposed_access_role_count':8,'quality_parameter_count':6,'open_system_decision_count':6,'verification_condition_count':30,'source_question_count':20,'design_assumption_count':7,'open_functional_clarification_count':8,'approved_requirements':0,'approved_system_requirements':0,'acceptance_tests_executed':0,'implementation_completed':False,'measured_benefit':False,'budget_status':'Not agreed','delivery_schedule_status':'Not agreed'},indent=2)+'\n')
put('templates/system_review.csv','review_id,reviewer_name,role_id,confirmed_authority,review_date,document_version,system_requirement_ids,decision_ids,quality_parameters,evidence,decision,conditions,follow_up_owner,due_date\n')

def req_blocks(selected):
    blocks=[]
    for rid in selected:
        x=next(z for z in sysrows if z['system_requirement_id']==rid)
        blocks +=[('h2',rid+' '+x['title']),('source','Functional basis '+x['functional_specification_ids'].replace(';',', ')),('p',x['proposed_statement']),('definitions',[('Proposed verification',x['fit_criterion'])])]
    return blocks

pages=[[
 ('title','Mahindra Dealership\nSystem Requirements Specification'),
 ('subtitle','Sales Records Controls Interfaces and Verification'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0'),
 ('meta','Status  Proposed for business and technical review'),
 ('h2','Purpose and business problem'),
 ('p','Specify the system behavior needed to support the Business Requirements Document and Functional Requirements Specification for the XUV 3XO enquiry-to-delivery process. The sample contains missing actual contact attempts, uncovered follow-up, expired quotations and bookings past promised delivery. The proposed controls make the evidence, next action and outcome of each opportunity reviewable.'),
 ('h2','What this document defines'),
 ('p','Thirty proposed requirements cover record identity, access, events, quotations, promises, actual handover, financial completeness, reporting and system quality. Logical interface contracts and verification conditions make the expected inputs, outputs and evidence explicit for review before configuration or build.'),
 ('h2','Reading the requirement language'),
 ('p','The word shall expresses a proposed system obligation in this review version. It does not record an approved requirement, selected product or implemented capability. The 14 source candidate requirements and 13 functional capabilities retain their existing IDs and status.'),
 ('definitions',[
  ('SRS','System Requirements Specification. BRD states business need and scope; the functional specification explains business behavior; this SRS specifies system controls and verification.'),
  ('OPP','One customer purchase opportunity. OPP005 and OPP007 identify enquiry records, not vehicle models. Repeat contact about the same intent retains the opportunity.'),
  ('Requirement links','BR identifies a business requirement, SR a stakeholder requirement, FR a functional requirement and NFR a nonfunctional requirement. FS identifies a functional capability, SYS a system behavior and QUAL a system quality requirement.'),
  ('Other references','G identifies a recorded gap, IF a logical interface, QP a quality parameter, VER a verification condition, SD a system decision and ST a stakeholder role.'),
  ('Review inputs','A identifies a design assumption, Q a source question, FC a functional clarification, SCN a draft scenario and E a source.')]),
 ('source','Scope, operating rule changes, access, quality criteria, interfaces, budget and schedule require review. Approval fields remain blank. Acceptance execution, implementation and measured benefit are unrecorded. [E29, E34, E35, E38]')],
 [
 ('h1','System boundary and operating context'),
 ('p','The proposed solution supports one pilot operating unit serving Mumbai–Thane, from purchase enquiry through booking and actual handover. It may be delivered through configuration, integration or a selected application after feasibility review. No vendor, deployment architecture or interface transport is selected.'),
 ('table',['Boundary','Required business relationship'],[
  ['Sales and CRM','Purchase-intent identity, ownership, contact permission, actual activities, qualification and relevant next actions.'],
  ['Quotation control','Current matched offer, exact configuration, itemized terms, validity and version evidence.'],
  ['Booking and readiness','Linked order, commitment history, funding or payment, allocation, preparation and outstanding work.'],
  ['Handover and finance','Actual handover evidence, distinct financial completeness, contribution basis and event history.'],
  ['Management reporting','Independent issues, one primary work assignment, consistent cohorts, definitions, filters and authorized exports.'],
  ['Access and operations','Agreed identity and permission controls, reviewable changes, source reconciliation and measurable quality criteria.']],[1.65,5.25]),
 ('h2','Evidence basis'),
 ('p','At the fixed cutoff of 28 November 2026 at 00:00 IST, the operational sample has 80 distinct enquiries: 60 mature, 20 recent and 16 deliveries within the full 30-day window. Conversion is 16 ÷ 60 = 26.7%. Five gap categories contain 33 flags across 26 distinct opportunities. The causes and live business effect require validation.'),
 ('p','The separate illustrative four-outlet scenario has 900 deliveries against a plan of 1,080, ₹8.19 crore dealer contribution and ₹3.60 crore profit before tax. Selling price, contribution and profit have different bases. Detailed model, price and cost comparison and campaign proposals remain separate analytical work.'),
 ('source','Source records are reference inputs. Actual systems, owners, mappings, environment and access grants require confirmation. [E01, E05, E06, E07, E27, E33]')],
 [('h1','Identity ownership and controlled access')]+req_blocks(['SYS01','SYS02','SYS03','SYS04'])+[
  ('source','The proposed access model defines review scope; it is not an implemented grant. Matching rules, permission states and correction authority remain open. [E34, E35, E36]')],
 [('h1','Actual activity and relevant next work')]+req_blocks(['SYS05','SYS06','SYS07','SYS08'])+[
  ('p','The response proposal is 30 staffed minutes, Monday–Saturday 10:00–19:00. Pause staffed elapsed time outside the agreed calendar. A designated open task is overdue when its due timestamp is earlier than the cutoff; due exactly at the cutoff is due now. Calendar, holidays, precision and eligibility require SD05 agreement.'),
  ('source','OPP016 has a future task without an actual first attempt at the sample cutoff. Task scheduling cannot remove the unattempted condition. [E04, E05, E18, E34, E35]')],
 [('h1','Quotation and booking controls')]+req_blocks(['SYS09','SYS10','SYS11','SYS12'])+[
  ('p','SD01 retains the Booked gate decision. The reference rule requires a promised date; the future proposal needs an explicit treatment where a commitment is not supportable. SD05 also requires a date-only quotation validity convention before conversion to timestamp-based expiry.'),
  ('source','For OPP007, a valid new task can resolve missing follow-up while quote expiry remains. A contribution assumption such as ₹65,000 is not a vehicle selling price or a current customer offer. [E01, E03, E05, E35, E38]')],
 [('h1','Readiness handover and event chronology')]+req_blocks(['SYS13','SYS14','SYS15','SYS16'])+[
  ('h2','A06 rule dependency'),
  ('p','The reference Delivered gate combines physical delivery and complete financial inputs. The future proposal separates factual handover from financial completeness. SD02 requires finance, sales, delivery and measurement review before that gate or report definition changes. Preserving evidence of an event does not itself approve a new status policy.'),
  ('source','OPP005 has Approved finance and Allocated stock without confirmed handover. OPP004 has pending dependencies. Neither record pattern establishes a verified cause. [E03, E05, E23, E28, E35]')],
 [('h1','Financial completeness and retained outcomes')]+req_blocks(['SYS17','SYS18','SYS19'])+[
  ('h2','Calculation and population'),
  ('p','On the sample transaction basis, contribution equals net vehicle realization minus acquisition cost, plus recognized incentives and ancillary net income, minus variable selling and delivery cost. Finance must agree required inputs, signs, currency and recognition conventions. Shared expenses are needed to interpret dealership profit.'),
  ('table',['Condition','Required interpretation'],[
   ['Unknown required amount','Retain unknown and an incomplete-finance item; do not report complete contribution.'],
   ['Confirmed zero amount','Retain zero with its basis; it is different from a missing input.'],
   ['Cancellation before handover','Retain booking and cancellation; no delivered event is created.'],
   ['Post-handover reversal','Retain physical delivery and a distinct finance-reviewed event.']],[2.1,4.8]),
  ('source','The source has 16 delivered transactions with complete sample inputs, ₹9.20 lakh total contribution and ₹57,500 mean contribution. These are sample statistics and not vehicle prices or a future benefit. [E05, E07, E18, E34]')],
 [('h1','Independent exceptions and reliable reporting')]+req_blocks(['SYS20','SYS21','SYS22','SYS23'])+[
  ('p','On the proposed timestamp basis, an enquiry is mature when its original timestamp plus 30 days is at or before the cutoff. A within-window delivery occurs on or after that enquiry and at or before its 30-day endpoint. SD05 retains precision and boundary convention review.'),
  ('source','Gap codes: G01 bookings past promise; G02 unattempted response; G03 missing next task; G04 overdue next task; G05 expired current quotation.'),
  ('source','Current actionable exceptions and historical breaches remain distinct. Lost and cancelled enquiries stay in their original cohort. The report revision convention must state whether results reflect the retained original snapshot or a later corrected source. [E06, E07, E25, E34, E35]')],
 [
  ('h1','Logical interfaces and validation responses'),
  ('p','The six interface contracts define information crossing the solution boundary. They are logical contracts; source systems, transport, file or message format and mapping remain subject to SD03. The system must not assume that an available field is authoritative without a confirmed source owner.'),
  ('table',['ID','Exchange','Essential control'],[
   ['IF01','Enquiry and actual activity','Stable intent links; original source; actual and recorded times.'],
   ['IF02','Quotation terms','Matched version and configuration; itemized basis and validity.'],
   ['IF03','Booking and commitment','Stable event identity; order links; original promise history.'],
   ['IF04','Funding and financial inputs','Known versus unknown values; stated currency and recognition basis.'],
   ['IF05','Readiness and handover','Independent readiness; actual handover evidence and chronology.'],
   ['IF06','Reports and exports','Authorized scope; population, cutoff, definitions and revision.']],[.58,2.2,4.12]),
  ('h2','Reconciliation and failure handling'),
  ('bullets',[
   'For a submitted record operation, validate identity, required links, value types, currency basis, timestamp meaning, authority and applicable state rule before accepting it.',
   'Apply one accepted logical record change with its controlled history; do not silently commit only the new status when its required evidence fails. Confirm the atomic update boundary with the selected solution.',
   'A batch may apply valid rows separately, but each received row needs one final classification: applied, duplicate with no new effect, rejected or pending review. Reconcile the four counts to the received count.',
   'Retain source reference, processing result and actionable reason. Reprocessing a duplicate event must not create another sale. Concurrency conflicts require visible rejection or reconciliation instead of silent overwrite.']),
  ('source','Actual source mapping, event identity, retry behavior, controlled update boundaries and error-detail access require technical review. Error messages should identify the corrective action without exposing unauthorized records. [E27, E35, E36]')],
 [
  ('h1','Proposed roles and access boundaries'),
  ('p','Role participation does not itself confer access. The table is a proposed review model; the exact role, unit, record, field, correction and export permissions require SD04 and QP01 agreement before configuration.'),
  ('table',['Role','Proposed scope and operations'],[[x[1],x[2]+'. '+x[3]+'.'] for x in ROLES],[1.55,5.35]),
  *req_blocks(['SYS24']),
  ('h2','Authorization and audit review'),
  ('p','Confirm the identity mechanism, account lifecycle and any approval authority with business and IT. Apply the agreed scope to user views, reports and exports. A CRM administration role must not automatically imply unrestricted customer or finance access. Audit and correction history also require protected review permissions.'),
  ('source','ST01 is sponsor; ST02 sales manager; ST03 sales consultants; ST04 finance coordinator; ST05 finance controller; ST06 inventory and delivery; ST07 CRM or IT; ST08 data analyst. Named role holders and grants remain unrecorded. [E11, E34, E35]')],
 [
  ('h1','System quality and measurable fit'),
  ('p','The six quality requirements define what must be measured or inspected. Their parameter register records the threshold or policy to agree and the reviewers. No technical response, availability, capacity, retention or recovery value has been approved.'),
  ('table',['ID','Parameter','Evidence required for acceptance'],[
   ['QUAL01','QP01 Access','Agreed role and record matrix; successful authorized operations and denied unauthorized operations.'],
   ['QUAL02','QP02 Response','Agreed operation set, response distribution and limit at the stated workload and volume.'],
   ['QUAL03','QP03 Recovery','Agreed availability window and limit; restoration within agreed recovery time and data-loss point.'],
   ['QUAL04','QP04 Capacity','Agreed volume and concurrency; no duplicate events or silently lost controlled updates.'],
   ['QUAL05','QP05 History','History retained and retrievable for the agreed duration and authorized reviewer scope.'],
   ['QUAL06','QP06 Usability','Representative users complete the agreed task set on supported devices under measurable criteria.']],[.9,1.35,4.65]),
  ('h2','Parameter record'),
  ('p','For each parameter, record the exact value or policy, measurement method, workload and environment, representative data, authorized reviewer, agreement date and accepted evidence. Until those entries are agreed, its verification remains incomplete and its measured result stays Not measured.'),
  ('h2','Delivery and operational ownership'),
  ('p','Confirm source-system availability, support ownership, recovery responsibility, migration needs and feasible delivery effort before committing a rollout. Hosting, vendor, deployment topology, physical schema and API design remain outside this proposed SRS baseline; they follow the selected solution and technical review.'),
  ('source','The quality parameter records and SD06 retain the open fit criteria. No load test, recovery demonstration, configured permission test or usability session is reported as executed. [E34, E35, E38]')],
 [
  ('h1','Verification evidence and traceability'),
  ('p','VER01 to VER30 define proposed verification evidence for all 24 system behaviors and six quality requirements. They link to the functional capabilities and related draft SCN scenarios as review context. All execution statuses are Not executed; an existing scenario link is not a passed test.'),
  ('table',['Check','Proposed evidence'],[
   ['VER05','A future task and a no-answer attempt remain distinct from a substantive conversation.'],
   ['VER10','An OPP007 task update leaves its independently expired quotation visible.'],
   ['VER14','OPP005 cannot be marked delivered from ready finance and stock alone.'],
   ['VER16','Under the A06 proposal, factual handover remains while incomplete finance is flagged.'],
   ['VER21','The retained sample has 33 flags across 26 distinct opportunities.'],
   ['VER23','The retained mature cohort gives 16 ÷ 60 = 26.7%, excluding the 20 recent enquiries.'],
   ['VER25 to VER30','Agree the quality parameter records, then execute and retain the required allow and deny, workload, recovery, history and usability evidence.']],[1.05,5.85]),
  ('h2','Traceability and execution preparation'),
  ('p','The traceability register retains all 14 source requirement rows and their existing links, then adds system requirements and verification IDs. Review the full requirement chain when a rule changes: business need, process, functional behavior, system obligation, interface and verification evidence.'),
  ('p','Before execution, agree the selected baseline, system version, role grants, rule decisions, quality values, representative data and expected results. Record actual outcomes, defects, retests and acceptance decisions separately. Repository consistency checks assess the documentation and its links; they do not execute the proposed system.'),
  ('source','Existing AC01 to AC10 and SCN01 to SCN16 remain unchanged and unexecuted. [E19, E31, E37, E39]')],
 [
  ('h1','Open system decisions and baseline control'),
  ('p','Six system decision topics refine the existing review needs. The 20 source questions, seven design assumptions and eight functional clarifications remain open. None of the system decision records contains a resolution or approval.'),
  ('table',['ID','Decision topic','Review roles'],[[x[0],x[1],x[6].replace(';',', ')] for x in DECISIONS],[.65,4.05,2.2]),
  ('source','ST01 sponsor; ST02 sales manager; ST04 finance coordinator; ST05 finance controller; ST06 inventory and delivery; ST07 CRM or IT; ST08 data analyst.'),
  ('h2','Conditions for a build or configuration baseline'),
  ('bullets',[
   'Resolve the Booked gate under SD01 and delivery and financial-completeness rule under SD02 with the responsible business roles.',
   'Confirm actual source systems, event keys, interfaces, permission scope, time conventions and reporting revisions.',
   'Agree measurable quality criteria, verification evidence, implementation priorities, resources, budget and schedule.',
   'Record reviewer identity, authority, date, document version, affected requirement IDs, decision, conditions and follow-up owner in the review record.']),
  ('h2','Change control'),
  ('p','Assess changes across the BRD, future process, functional specification, system requirements, data and interface contracts, role access, quality parameters and verification evidence. Update traceability with the revised artifact and retain its earlier version. A reviewed documentation baseline, implementation and achieved business results require separate records.'),
  ('source','Current status: proposed for business and technical review. Thirty system requirements and 30 verification conditions are prepared; approval and acceptance execution remain unrecorded. [E23, E29, E35, E38, E39]')]
]
create_document(pages,STEP/(NAME+'.docx'))
md=[]
for page in pages:
    for x in page:
        k=x[0]
        if k in ('title','h1','h2'):md +=[{'title':'# ','h1':'## ','h2':'### '}[k]+x[1].replace('\n',' '),'']
        elif k=='table':md +=['| '+' | '.join(x[1])+' |','|'+'|'.join('---' for _ in x[1])+'|']+['| '+' | '.join(row)+' |' for row in x[2]]+['']
        elif k=='definitions':md +=['**'+a+'.** '+b+'\n' for a,b in x[1]]+['']
        elif k=='bullets':md +=['- '+v for v in x[1]]+['']
        else:md +=[x[1],'']
put('docs/system_requirements_specification.md','\n'.join(md))
put('README.md','''# System Requirements Specification

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: proposed for business and technical review.** The SRS elaborates the 13 functional capabilities into 24 proposed system behaviors and six quality requirements, preserving the 14 source candidate requirements and their status.

- [System Requirements Specification](Mahindra_Dealership_System_Requirements_Specification.docx)
- [Readable SRS](docs/system_requirements_specification.md)
- [System requirements](registers/system_requirements.csv)
- [Requirements traceability](registers/requirements_traceability.csv)
- [Logical interface contracts](registers/interface_contracts.csv)
- [Proposed access model](registers/proposed_access_model.csv)
- [Quality parameters](registers/quality_parameters.csv)
- [Open system decisions](registers/system_decisions.csv)
- [Proposed verification conditions](registers/verification_conditions.csv)
- [Source register](registers/source_register.csv)
- [Blank system review record](templates/system_review.csv)

The Booked gate and delivery and financial-completeness rule remain open. Actual systems, event identities, transports, access grants, time conventions and quality criteria require agreement before a build or configuration baseline. All 30 verification conditions are unexecuted. No vendor, architecture, implementation, measured improvement, budget or delivery commitment is approved here.

From the repository root:

```bash
python3 ba/system-requirements/scripts/validate_srs.py
```

Rebuild with python-docx installed:

```bash
python3 ba/system-requirements/scripts/build_srs.py
```

The builder writes only this deliverable. Source hashes are frozen until intentional evidence review. Render and inspect every Word page after a content or layout change.

[Return to Business Analysis](../README.md)
''')
print(STEP/(NAME+'.docx'))
