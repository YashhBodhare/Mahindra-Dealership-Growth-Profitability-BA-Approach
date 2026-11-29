"""Build solution mapping, option evaluation and linked review registers."""
from pathlib import Path
import csv,json,hashlib
from docx_layout import create_document

STEP=Path(__file__).resolve().parents[1];ROOT=STEP.parents[1]
NAME='Mahindra_Dealership_Solution_Mapping_and_Evaluation'
STATUS='Proposed for solution and feasibility review'
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def put(rel,text):
    p=STEP/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
def csvwrite(rel,rows):
    p=STEP/rel;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ids(x):return set(filter(None,x.split(';')))
SRS=readcsv(ROOT/'ba/system-requirements/registers/system_requirements.csv')
VER=readcsv(ROOT/'ba/system-requirements/registers/verification_conditions.csv')
OLDTRACE=readcsv(ROOT/'ba/system-requirements/registers/requirements_traceability.csv')
SOLUTIONS=[
 ('SOL01','Identity ownership permission and history','Supporting control; no additional sample defect asserted','',
  'Retain one purchase intent, an accountable owner and a reviewable permission basis; preserve material changes and agreed access scope.',
  'Agree matching and correction evidence, assignment cover, permitted contact and authorized access. Keep unresolved assignment and permission review visible.',
  'SYS01;SYS02;SYS03;SYS04;QUAL01;QUAL05','DEP01;DEP02;DEP07;DEP08','',
  'Stable records, original enquiry provenance, authorized actions and history can be reviewed; no duplicate enquiry is created for repeat contact.'),
 ('SOL02','Actual contact and qualification evidence','Observed response gap and related functional behavior','G02',
  'Separate actual contact attempts, substantive conversations and future tasks; retain needs, drive outcomes and buying decisions.',
  'Record actual activity and evidence. Confirm the staffed calendar, target, permission exceptions and drive skip rule before relying on response measures.',
  'SYS05;SYS06;SYS07','DEP02;DEP03;DEP07;DEP08','M01',
  'A future task does not satisfy an attempt, and a no-answer attempt or missed drive does not create a conversation or completed drive.'),
 ('SOL03','Relevant next action and task history','Observed next-action gaps','G03;G04',
  'Maintain one designated relevant open task with owner, purpose and due timestamp, with visible missing and overdue work.',
  'Agree eligibility, reassignment, completion evidence, replacement or valid closure, review cadence and escalation. Retain original due dates and ownership changes.',
  'SYS08','DEP01;DEP02;DEP03;DEP07;DEP08','M02',
  'The next customer decision has accountable work. A task change can alter current work status without erasing an earlier overdue condition.'),
 ('SOL04','Current matched quotation terms','Observed quotation gap','G05',
  'Retain exact configuration, itemized terms, quote versions, authority and validity independently of task status.',
  'Reconfirm buying plans and applicable current authorized terms when a quote expires or configuration changes. Preserve prior offers and distinguish a public price benchmark from a customer quote.',
  'SYS09;SYS10','DEP02;DEP04;DEP05;DEP07;DEP08','M03',
  'OPP007 can have a valid new task while its quotation remains expired; a task change does not renew the offer.'),
 ('SOL05','Booking readiness and actual handover','Observed bookings past promise','G01',
  'Link booking evidence, preserve original and revised promises, keep readiness dependencies separate and record delivery only from actual handover evidence.',
  'Reconcile finance or payment, allocation, preparation, customer availability and actual handover. Resolve the Booked gate and A06 delivery rule before related status changes.',
  'SYS11;SYS12;SYS13;SYS14;SYS15;SYS16','DEP01;DEP05;DEP06;DEP07;DEP08','M04;M05',
  'Ready finance and stock do not prove delivery. Promise revisions retain the original commitment and the reason for change.'),
 ('SOL06','Financial completeness and outcome history','Supporting control; no additional sample defect asserted','',
  'Preserve factual delivery, financial completeness, contribution basis, original cohort membership and cancellation or reversal events as distinct evidence.',
  'Finance confirms required inputs, unknown-versus-zero handling and recognition basis. Record pre-handover cancellation and post-handover reversal without erasing original events.',
  'SYS16;SYS17;SYS18;SYS19;SYS23','DEP06;DEP07;DEP08','M05;M06',
  'Incomplete delivered finance is disclosed separately; missing values are not zero-filled and cancelled enquiries remain in their original cohort.'),
 ('SOL07','All exceptions and one accountable assignment','Observed overlapping gap categories','G01;G02;G03;G04;G05',
  'Evaluate each applicable issue independently, retain remaining flags and count each opportunity once in the primary work view.',
  'Agree primary-action assignment and escalation with the manager. Keep current actionable work separate from historical breaches and missing-data review.',
  'SYS20;SYS21','DEP01;DEP02;DEP03;DEP04;DEP05;DEP06;DEP07','M01;M02;M03;M04',
  'The fixed sample reconciles 33 flags across 26 distinct opportunities. Resolving one issue does not clear an unrelated issue.'),
 ('SOL08','Defined reporting and operational quality','Supporting controls and measurement need','',
  'Use consistent snapshots, cohorts, financial bases and authorized exports, with measurable access, response, recovery, capacity, history and usability criteria.',
  'Agree the measure population, rule version, report revisions, role scope and quality parameters. Evaluate business results only against comparable outcomes and attributable additional costs.',
  'SYS22;SYS23;SYS24;QUAL01;QUAL02;QUAL03;QUAL04;QUAL05;QUAL06','DEP01;DEP03;DEP06;DEP07;DEP08','M01;M02;M03;M04;M05;M06',
  'Reports disclose their population, cutoff, definitions and completeness; unagreed quality values and unmeasured benefits remain visible.')
]
sol=[]
for x in SOLUTIONS:
    row=dict(zip(['solution_id','proposed_change','evidence_basis','gap_ids','proposed_response','process_and_people_change','system_requirement_ids','dependency_ids','metric_ids','proposed_observable_result'],x))
    sysids=ids(row['system_requirement_ids'])
    row['functional_specification_ids']=';'.join(sorted(set().union(*(ids(z['functional_specification_ids']) for z in SRS if z['system_requirement_id'] in sysids))))
    row['candidate_requirement_ids']=';'.join(z['requirement_id'] for z in OLDTRACE if ids(z['system_requirement_ids'])&sysids)
    row['verification_ids']=';'.join(z['verification_id'] for z in VER if z['system_requirement_id'] in sysids)
    row.update(status=STATUS,implementation_priority='Not agreed',approved_by='',approval_date='');sol.append(row)
csvwrite('registers/solution_mapping.csv',sol)

OPTIONS=[
 ('OPT01','Strengthen process controls in existing tools','Consider where the required ownership, evidence, access and history can be sustained with the available tools and review capacity.',
  'May require less configuration, but depends on actual record linkage, controlled history and review workload; all require assessment.',
  'Walk through the complete mapped behaviors, exception cases, access and history. Assess volume, reconciliation burden and sustained operating capacity.'),
 ('OPT02','Configure the existing CRM','Consider if the actual CRM can support the agreed fields, stages, roles, history, calculations and reporting through maintainable configuration.',
  'Available capabilities, license scope and configuration constraints are unverified; a CRM label alone does not establish fit.',
  'Demonstrate each required behavior and quality criterion in the actual product and license context. Record unsupported needs and configuration effort.'),
 ('OPT03','Configure CRM with confirmed interfaces','Consider where the required sales, finance, inventory or handover evidence is held in separate sources and confirmed exchanges are needed.',
  'Depends on source ownership, stable event identity, permissions, reconciliation, operational support and failure handling.',
  'Validate logical contracts IF01 to IF06 against actual sources. Demonstrate replay, duplicate, rejected and pending records and correction history.'),
 ('OPT04','Evaluate another product or a tailored build','Consider if documented mandatory needs remain unmet after assessing configuration, process controls and feasible interfaces.',
  'Selection, migration, implementation and operating effort require evidence; no product, platform, architecture or budget is selected.',
  'Compare a reviewed fit-gap record, transition effort, full cost basis, support model, quality evidence and maintainability against the alternatives.')
]
options=[]
for x in OPTIONS:
    row=dict(zip(['option_id','approach','conditional_fit','constraint_or_tradeoff','evidence_needed'],x));row.update(solution_scope='SOL01;SOL02;SOL03;SOL04;SOL05;SOL06;SOL07;SOL08',fit_assessment='Not assessed',cost_inr='',cost_status='Not estimated',effort_status='Not estimated',selected=False,status='Option for feasibility assessment',selected_by='',selection_date='');options.append(row)
csvwrite('registers/implementation_options.csv',options)

DEPENDENCIES=[
 ('DEP01','Operating scope roles and review ownership','Confirm the pilot unit, accountable roles, assignment cover and decision authority.','SD04;SD06','FC05;FC07','ST01;ST02;ST05;ST06;ST07'),
 ('DEP02','Identity permission and source matching','Agree purchase-intent matching, original-source retention, permission states and correction evidence.','SD03;SD04','FC01;FC02;FC07','ST02;ST07'),
 ('DEP03','Contact calendar next actions and escalation','Agree actual-attempt definition, staffing calendar, target, task eligibility, due-date history and primary-action rules.','SD05','FC02;FC03','ST02;ST03;ST07'),
 ('DEP04','Quotation authority configuration and validity','Agree current matched terms, authorization, version retention, date-only validity and applicable booking checks.','SD05','FC04;FC05','ST02;ST05;ST07'),
 ('DEP05','Booked gate and delivery commitments','Resolve the reference promised-date gate and treatment of an unsupported delivery promise; agree commitment evidence.','SD01','FC05','ST02;ST04;ST06'),
 ('DEP06','Handover finance cancellation and cohort rules','Resolve A06 and the delivery/financial-completeness rule; agree cancellation, reversal, contribution and cohort interpretation.','SD02;SD05','FC06;FC08','ST02;ST05;ST06;ST08'),
 ('DEP07','Actual tools interfaces and event evidence','Confirm source systems, capability fit, event identities, field ownership, logical exchanges, duplicate handling and correction/reconciliation.','SD03','FC01;FC07','ST02;ST05;ST06;ST07'),
 ('DEP08','Quality criteria feasibility and measurement','Agree access and quality parameters, operating capacity, expected evidence, comparable measurement and attributable costs before a delivery or benefit claim.','SD04;SD06','FC07','ST01;ST02;ST05;ST07;ST08')
]
deps=[]
for x in DEPENDENCIES:
    row=dict(zip(['dependency_id','topic','closure_evidence_needed','system_decision_ids','functional_clarification_ids','review_role_ids'],x));row.update(status='Open',resolved_by='',resolution_date='',resolution_evidence='');deps.append(row)
csvwrite('registers/dependencies.csv',deps)

system_coverage=[]
for x in SRS:
    row=dict(x);row['solution_ids']=';'.join(z['solution_id'] for z in sol if x['system_requirement_id'] in ids(z['system_requirement_ids']));row['verification_ids']=';'.join(z['verification_id'] for z in VER if z['system_requirement_id']==x['system_requirement_id']);row['verification_execution_status']='Not executed';system_coverage.append(row)
csvwrite('registers/system_coverage.csv',system_coverage)
trace=[]
for x in OLDTRACE:
    row=dict(x);row['solution_ids']=';'.join(z['solution_id'] for z in sol if ids(x['system_requirement_ids'])&ids(z['system_requirement_ids']));row['solution_review_status']=STATUS;trace.append(row)
csvwrite('registers/requirements_traceability.csv',trace)

CASES=[
 ('CASE01','OPP007','Quote sent; no designated next task; current quote expired','SOL03;SOL04;SOL07','Assign a relevant task and independently reconfirm buying plans and applicable current terms.','A valid task can resolve missing action while quote expiry remains until terms are renewed through the agreed authority.','VER08;VER10;VER20;VER21'),
 ('CASE02','OPP005','Booked; finance Approved; stock Allocated; no actual handover recorded','SOL05;SOL07','Reconcile actual handover, other readiness and customer position before assigning a cause or delivery status.','Ready finance and stock alone do not create a delivery. Preserve promise history and the evidence-supported next action.','VER12;VER13;VER14;VER15'),
 ('CASE03','OPP004','Booked; finance Documents pending; stock Allocation pending; no actual handover recorded','SOL05;SOL07','Retain both dependencies with owners and review the missed commitment and customer communication.','A future task does not satisfy the earlier delivery promise; original and revised commitments remain available.','VER12;VER13;VER21'),
 ('CASE04','OPP016','New; a future task exists but no actual first attempt is recorded at cutoff','SOL02;SOL03;SOL07','Record an actual permitted attempt and its outcome separately from future work.','A task alone leaves the no-attempt condition unchanged; no answer is an attempt rather than a substantive conversation.','VER05;VER06;VER08')
]
csvwrite('registers/worked_cases.csv',[dict(zip(['case_id','opportunity_id','source_observation','solution_ids','proposed_response','expected_observation_if_applied','verification_ids'],x),execution_status='Not executed',actual_result='') for x in CASES])

sources=[{**{k:v for k,v in x.items() if k!='use_in_srs'},'use_in_solution_mapping':x['use_in_srs']} for x in readcsv(ROOT/'ba/system-requirements/registers/source_register.csv')]
for sid,path,title in [
 ('E40','ba/system-requirements/registers/system_requirements.csv','Proposed system requirements'),
 ('E41','ba/system-requirements/registers/interface_contracts.csv','Logical interface contracts'),
 ('E42','ba/system-requirements/registers/proposed_access_model.csv','Proposed role access'),
 ('E43','ba/system-requirements/registers/quality_parameters.csv','Open quality criteria'),
 ('E44','ba/system-requirements/registers/system_decisions.csv','Open system decisions'),
 ('E45','ba/system-requirements/registers/verification_conditions.csv','Unexecuted verification conditions'),
 ('E46','ba/system-requirements/docs/system_requirements_specification.md','System Requirements Specification'),
 ('E47','ba/system-requirements/registers/requirements_traceability.csv','System requirements traceability')]:
    row={k:'' for k in sources[0]};row.update(source_id=sid,source_name=title,project_path=path,evidence_status='Proposed review input; no implementation or acceptance execution',use_in_solution_mapping='Link proposed changes, alternatives, dependencies and verification to the source requirements');sources.append(row)
csvwrite('registers/source_register.csv',sources)
if not (STEP/'data/source_snapshot.json').exists():put('data/source_snapshot.json',json.dumps({'purpose':'Solution mapping version 1.0 input snapshot; intentional source refresh requires review','files':[{'source_id':x['source_id'],'path':x['project_path'],'sha256':hashlib.sha256((ROOT/x['project_path']).read_bytes()).hexdigest()} for x in sources]},indent=2)+'\n')
put('data/solution_status.json',json.dumps({'version':'1.0','status':STATUS,'proposed_solution_count':8,'implementation_option_count':4,'open_dependency_count':8,'canonical_requirement_count':14,'functional_capability_count':13,'system_requirement_count':30,'verification_condition_count':30,'worked_case_count':4,'source_question_count':20,'design_assumption_count':7,'functional_clarification_count':8,'system_decision_count':6,'quality_parameter_count':6,'selected_implementation_option':None,'approved_requirements':0,'approved_solutions':0,'implementation_completed':False,'acceptance_tests_executed':0,'measured_benefit':False,'cost_status':'Not estimated','implementation_priority':'Not agreed','budget_status':'Not agreed','delivery_schedule_status':'Not agreed'},indent=2)+'\n')
put('templates/solution_review.csv','review_id,reviewer_name,role_id,confirmed_authority,review_date,document_version,solution_ids,option_id,dependency_ids,evidence,decision,conditions,cost_basis,effort_basis,follow_up_owner,due_date\n')

def details(sid):
    x=next(z for z in sol if z['solution_id']==sid)
    return [('h2',sid+' '+x['proposed_change']),('source','Evidence '+(x['gap_ids'].replace(';',', ') or 'Supporting control')+'  |  System '+x['system_requirement_ids'].replace(';',', ')),('p',x['proposed_response']),('definitions',[('Process and people',x['process_and_people_change']),('Proposed check',x['proposed_observable_result'])])]

pages=[[
 ('title','Mahindra Dealership\nSolution Mapping and Evaluation'),
 ('subtitle','Proposed Changes Options Dependencies and Verification'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0'),
 ('meta','Status  Proposed for solution and feasibility review'),
 ('h2','Purpose and business problem'),
 ('p','Show how the proposed process and system changes address the XUV 3XO enquiry-to-delivery needs in one pilot operating unit serving Mumbai–Thane. The sample contains missing actual contact attempts, missing or overdue next actions, expired quotations and bookings past promise. The mapping connects that evidence to a practical response and the conditions for evaluating it.'),
 ('h2','What solution mapping means'),
 ('p','A solution is a combination of process, people, information and system controls. Mapping explains which need each proposed change supports, what must be confirmed before it can work, and what reviewers should be able to observe. This document groups the existing requirements into eight proposed changes and compares four possible implementation approaches.'),
 ('h2','How to read the references'),
 ('definitions',[
  ('OPP','One purchase opportunity. OPP005 and OPP007 are enquiry record IDs, not vehicle models. Repeat contact about the same buying intent retains the opportunity.'),
  ('SOL and OPT','SOL identifies a proposed change; OPT identifies an implementation approach to assess. No option has been selected.'),
  ('G and DEP','G identifies a recorded gap. DEP identifies an open dependency and the evidence needed to resolve it.'),
  ('Requirements','BR means business requirement, SR stakeholder requirement, FR functional requirement and NFR nonfunctional requirement. FS identifies functional behavior; SYS and QUAL identify system behavior and quality requirements.'),
  ('Verification and review','VER identifies a proposed verification condition; M a measure; SD a system decision; FC a functional clarification; A an assumption; QP a quality parameter; E a source.')]),
 ('source','The 14 source candidate requirements, 13 functional capabilities and 30 system requirements retain their existing IDs and status. Business review, feasibility, costs, priorities and acceptance execution remain open. [E17, E34, E40, E44, E45]')],
 [
 ('h1','Business context and recorded gaps'),
 ('p','The original operational sample contains 80 distinct XUV 3XO enquiries. At the fixed cutoff of 28 November 2026 at 00:00 IST, 60 have a full 30-day window; 16 reached delivery within it. Conversion is 16 ÷ 60 = 26.7%. The other 20 enquiries are too recent for that denominator.'),
 ('table',['Gap','Recorded condition','Cases'],[
  ['G01','Bookings past the promised delivery date','5'],
  ['G02','No actual first attempt after the proposed response target','4'],
  ['G03','Missing designated next action','7'],
  ['G04','Designated next action overdue','12'],
  ['G05','Expired current quotation in an open Quote sent case','5']],[.6,5.55,.75]),
 ('p','The five categories contain 33 issue flags across 26 distinct opportunities. Missing and overdue next actions contain 19 distinct opportunities. These counts describe record conditions and do not establish root causes, lost sales, recoverable profit or an achieved improvement.'),
 ('h2','Financial context and measurement basis'),
 ('p','The separate illustrative group scenario covers four hypothetical outlets over three months: 900 deliveries against a plan of 1,080, ₹8.19 crore assumed dealer contribution and ₹3.60 crore profit before tax after stated expenses. This group scenario is independent of the 80-record operational sample.'),
 ('p','The 16 sample deliveries have ₹9.20 lakh contribution, averaging ₹57,500 on their stated sample basis. Vehicle selling price is different from dealer contribution and dealership profit. Accounting revenue, acquisition costs and any future additional benefit require validated inputs.'),
 ('source','Detailed vehicle-model, pricing and cost comparison belongs to Data Analysis. Marketing proposals depend on validated customer and analytical findings. No campaign or forecast benefit is prepared here. [E01, E05, E06, E07, E33]')],
 [
 ('h1','Proposed change coverage'),
 ('p','The eight changes combine operating practice and system support. Gaps are linked where the sample provides direct evidence. Supporting controls preserve identity, interpretation and measurement without asserting another observed defect.'),
 ('table',['ID','Proposed change','Evidence relationship'],[[x[0],x[1],x[3].replace(';',', ') if x[3] else 'Supporting control'] for x in SOLUTIONS],[.7,4.1,2.1]),
 ('h2','Requirements and verification coverage'),
 ('p','The requirement register keeps all 14 source rows and their existing links, then adds the proposed changes. The system coverage register preserves the statements of all 24 system behaviors and six quality requirements and links each to one or more changes and its verification condition.'),
 ('p','Some requirements support more than one change. Shared links make dependencies visible; they do not create additional requirements, count extra customers or imply separate benefits. All 30 verification conditions remain unexecuted.'),
 ('source','SOL01 and SOL08 include access, history and quality needs. SOL06 preserves financial completeness and outcome interpretation. These are supporting controls, not additional sample gap categories. [E34, E39, E40, E43, E45, E47]')],
 [('h1','Contact next actions and current quotations')]+details('SOL02')+details('SOL03')+details('SOL04')+[
  ('source','The 30-staffed-minute response target, Monday–Saturday 10:00–19:00 calendar, task rules and quote validity convention remain proposals to confirm. OPP016 and OPP007 illustrate separate event, task and quotation meanings. [E04, E05, E23, E35, E38]')],
 [('h1','Delivery commitments and financial completeness')]+details('SOL05')+details('SOL06')+[
  ('h2','Stage rules requiring a decision'),
  ('p','The reference Booked gate requires a promised date. SD01 and DEP05 retain the decision about a booking whose delivery date is not yet supportable. The reference Delivered gate combines physical handover and complete financial inputs. A06, SD02 and DEP06 retain the proposed separation of factual handover from financial completeness.'),
  ('p','For OPP005, Approved finance and Allocated stock are readiness evidence, not actual handover. For OPP004, pending finance documents and allocation need their own owners and review. A new task does not satisfy an earlier delivery promise. Actual causes require record and customer review.'),
  ('source','The proposed mapping does not change the source stage gates or mark an order delivered. Finance, sales, delivery and measurement roles must resolve the affected definitions before configuration or reporting changes. [E03, E05, E23, E28, E35, E44]')],
 [('h1','Shared controls and management visibility')]+details('SOL01')+details('SOL07')+details('SOL08')+[
  ('source','Operational quality covers access, response, recovery, capacity, retained history and usability. QP01 to QP06 remain unagreed, with results Not measured. Workload assignment is not a profit score. [E06, E25, E34, E40, E43]')],
 [
 ('h1','Implementation approaches and feasibility'),
 ('p','The approaches below are alternatives for assessment. They describe possible delivery routes, not verified product capability. Each must satisfy the same agreed requirements, access, source evidence and quality criteria.'),
 ('table',['ID','Approach','Evidence needed before selection'],[
  ['OPT01','Strengthen process controls in existing tools','Demonstrate stable links, evidence, controlled history, authorized access and sustainable review capacity.'],
  ['OPT02','Configure the existing CRM','Verify actual product and license capability against each required behavior and quality criterion; record configuration gaps.'],
  ['OPT03','Configure CRM with confirmed interfaces','Confirm separate source ownership, event keys, mapping, reconciliation, replay and failure handling.'],
  ['OPT04','Evaluate another product or a tailored build','Use a reviewed fit-gap record and compare transition effort, full costs, support and maintainability.']],[.7,2.0,4.2]),
 ('h2','Comparison method'),
 ('p','Use the SRS and solution mapping as the common assessment basis. Record demonstrated fit, unsupported needs, source and quality constraints, process adoption, full cost basis, implementation effort and ongoing support for each approach. Confirm what can be achieved in current tools before assuming replacement is necessary.'),
 ('h2','Cost and decision evidence'),
 ('p','Costs and effort remain Not estimated, and no option is selected. Obtain the relevant license, configuration, integration, migration, training, support and operating inputs before comparing costs on consistent periods and scope. No weighted score, budget, delivery date or quantified uplift has been assigned.'),
 ('source','All four alternatives cover the same proposed change set. Vendor choice, architecture and product capability require actual system and feasibility evidence. [E35, E40, E41, E42, E43, E44]')],
 [
 ('h1','Dependencies and logical preparation order'),
 ('p','The dependency register identifies the evidence needed to make the proposed changes feasible. All eight dependencies remain Open. Their grouping expresses logical preparation, not an approved delivery priority, milestone or schedule.'),
 ('table',['ID','Dependency','Evidence needed to close'],[
  ['DEP01','Scope and accountable roles','Named unit, role coverage and decision authority.'],
  ['DEP02','Identity and permission','Matching, original-source, permission and correction rules.'],
  ['DEP03','Contact and task rules','Actual attempt, calendar, target, task history and escalation.'],
  ['DEP04','Quotation terms','Authority, configuration match, version and validity convention.'],
  ['DEP05','Booked gate','Decision on unsupported dates and commitment evidence.'],
  ['DEP06','Delivery and finance','A06, cancellation, reversal, contribution and cohort decisions.'],
  ['DEP07','Actual tools and sources','Demonstrated capability, source ownership, interfaces and event keys.'],
  ['DEP08','Quality and measurement','Agreed fit criteria, capacity, measurement and attributable costs.']],[.75,2.05,4.1]),
 ('h2','Foundations before configuration'),
 ('p','Confirm scope, identity, permissions, source ownership and the selected operating rules before a configuration or interface baseline. Resolve the Booked and Delivered gate decisions before relying on related statuses or reports.'),
 ('h2','Evidence before a pilot outcome claim'),
 ('p','Agree comparable populations, time windows, additional costs, quality criteria, roles and expected evidence before executing a pilot or acceptance review. Configuration, interface work and process adoption may depend on one another; assess that sequence with the actual operating teams.'),
 ('source','DEP01 to DEP08 link to the existing SD and FC topics. They do not resolve those topics or imply a committed resource plan. [E23, E35, E41, E43, E44]')],
 [
 ('h1','Worked cases and observable checks'),
 ('p','These four cases connect source observations to a proposed response and an expected check. They are review examples. No intervention or acceptance condition has been executed, and no case is reported as fixed.'),
 ('table',['Record','Source observation','Expected check if the response is applied'],[
  ['OPP007','Missing designated task and expired quote','A valid task can resolve missing action; quotation expiry remains until applicable current terms are established.'],
  ['OPP005','Booked with ready finance and stock; no recorded handover','Keep the handover question open; readiness alone does not establish delivery or its delay cause.'],
  ['OPP004','Booked with pending finance documents and allocation','Retain both dependencies and original promise history; a future task does not satisfy the past promise.'],
  ['OPP016','Future task without actual first attempt at cutoff','A scheduled task does not remove the unattempted condition; record actual permitted activity separately.']],[.8,2.35,3.75]),
 ('h2','Verification handoff'),
 ('p','The worked-case register links these examples to VER conditions. The system coverage register links all 30 system requirements to their existing verification evidence. Before execution, agree the selected baseline, rule decisions, quality values, system version, role grants, representative data and expected results.'),
 ('p','Record actual outcomes, defects, retests and acceptance decisions separately. Documentation consistency checks verify source relationships and artifact integrity; they do not configure the dealership system or establish that a business acceptance test has passed.'),
 ('source','Existing AC01 to AC10, SCN01 to SCN16 and VER01 to VER30 remain unchanged and unexecuted. [E05, E19, E37, E45]')],
 [
 ('h1','Measurement and solution review'),
 ('p','The six existing measures remain the evaluation basis. Confirm their definitions, source completeness and comparison windows before interpreting a change. A cleaner work queue is an operational observation; increased deliveries or earnings requires its own outcome and cost evidence.'),
 ('table',['Measure','Review basis'],[
  ['M01 Actual response','Use an actual first attempt and the agreed staffed-time rule.'],
  ['M02 Next actions','Keep missing, overdue and historical task breaches distinct.'],
  ['M03 Quotation validity','Evaluate the current matched quotation independently of task status.'],
  ['M04 Delivery promises','Retain original and revised promises and actual handover evidence.'],
  ['M05 Delivered conversion','Use mature cohorts and retain lost and cancelled enquiries in their original denominator.'],
  ['M06 Contribution completeness','Disclose complete and incomplete financial coverage on the stated basis.']],[1.7,5.2]),
 ('h2','Selection and review record'),
 ('p','Record the assessed option, demonstrated requirement fit, unresolved gaps and dependencies, cost and effort basis, affected roles, conditions and follow-up ownership. Capture reviewer name, authority, date, document version and affected solution IDs. The review template is blank and no option is selected.'),
 ('h2','Change and outcome control'),
 ('p','When scope or a rule changes, update the solution mapping, requirement traceability, affected process and specifications, interface and access needs, measures and verification evidence together. Retain the earlier version. Implementation priorities, budget and schedule remain unagreed; implementation and measured benefits remain unrecorded.'),
 ('source','Data Analysis owns detailed model and financial comparison. Marketing proposals follow validated findings. The combined project overview remains separate from this BA deliverable. [E25, E29, E32, E33, E43, E44, E47]')]
]
create_document(pages,STEP/(NAME+'.docx'))
md=[]
for page in pages:
    for x in page:
        k=x[0]
        if k in ('title','h1','h2'):md +=[{'title':'# ','h1':'## ','h2':'### '}[k]+x[1].replace('\n',' '),'']
        elif k=='table':md +=['| '+' | '.join(x[1])+' |','|'+'|'.join('---' for _ in x[1])+'|']+['| '+' | '.join(row)+' |' for row in x[2]]+['']
        elif k=='definitions':md +=['**'+a+'.** '+b+'\n' for a,b in x[1]]+['']
        else:md +=[x[1],'']
put('docs/solution_mapping_and_evaluation.md','\n'.join(md))
put('README.md','''# Solution Mapping and Evaluation

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: proposed for solution and feasibility review.** Eight proposed changes connect the five observed gaps and supporting controls to the existing requirements. Four implementation approaches remain alternatives for assessment.

- [Solution Mapping and Evaluation](Mahindra_Dealership_Solution_Mapping_and_Evaluation.docx)
- [Readable document](docs/solution_mapping_and_evaluation.md)
- [Proposed change mapping](registers/solution_mapping.csv)
- [Implementation alternatives](registers/implementation_options.csv)
- [Open dependencies](registers/dependencies.csv)
- [Requirements traceability](registers/requirements_traceability.csv)
- [System coverage](registers/system_coverage.csv)
- [Worked review cases](registers/worked_cases.csv)
- [Source register](registers/source_register.csv)
- [Blank solution review record](templates/solution_review.csv)

The 14 source requirements, 13 functional capabilities and 30 system requirements retain their IDs and status. The Booked gate, A06 delivery and finance rule, source mappings, access grants and quality values remain open. No implementation approach is selected, costs and effort are unestimated, and the four worked cases and all source verification conditions remain unexecuted.

From the repository root:

```bash
python3 ba/solution-mapping/scripts/validate_solution_mapping.py
```

Rebuild with python-docx installed:

```bash
python3 ba/solution-mapping/scripts/build_solution_mapping.py
```

The builder writes only this deliverable. Source hashes remain frozen until an intentional evidence review. Render and inspect every Word page after a content or layout change.

[Return to Business Analysis](../README.md)
''')
print(STEP/(NAME+'.docx'))
