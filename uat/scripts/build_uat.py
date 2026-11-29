"""Prepare UAT designs and blank run records, not executed acceptance results."""
from pathlib import Path
import csv,json,hashlib
from case_design import CASES
from docx_layout import create_document

STEP=Path(__file__).resolve().parents[1];ROOT=STEP.parents[1]
NAME='Mahindra_Dealership_User_Acceptance_Testing_Plan'
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def put(rel,text):
    p=STEP/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
def csvwrite(rel,rows,headers=None):
    p=STEP/rel;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=headers or list(rows[0]));w.writeheader();w.writerows(rows)
def ids(x):return set(filter(None,x.split(';')))
sys=readcsv(ROOT/'ba/system-requirements/registers/system_requirements.csv');R={x['system_requirement_id']:x for x in sys}
ver=readcsv(ROOT/'ba/system-requirements/registers/verification_conditions.csv')
trace0=readcsv(ROOT/'ba/solution-mapping/registers/requirements_traceability.csv')
sol=readcsv(ROOT/'ba/solution-mapping/registers/solution_mapping.csv')
bc0=readcsv(ROOT/'ba/business-requirements/registers/business_acceptance.csv')
crm=json.loads((ROOT/'bdm/step-03/data/crm_sample.json').read_text())
delivered=next(x for x in crm['orders'] if x['status']=='Delivered')

FIXTURES=[
 ('FIX-BASE','Exact source baseline','All 80 source opportunities and linked records','Restore the retained snapshot and cutoff before every baseline count or financial test; use no prior case mutations.'),
 ('FIX-007','Source opportunity copy','OPP007','Retain its original missing designated next action and expired current quote.'),
 ('FIX-005','Source booking copy','OPP005','Retain Approved finance, Allocated stock and no recorded actual handover.'),
 ('FIX-004','Source booking copy','OPP004','Retain Documents pending, Allocation pending and the original delivery promise.'),
 ('FIX-016','Source opportunity copy','OPP016','Retain its future task and absence of an actual first attempt at the cutoff.'),
 ('FIX-NEW','Constructed test setup','UAT-CUST-001; UAT-OPP-001; UAT-EVT-001','Use isolated synthetic identifiers and reviewed source-like quotation and order values. Keep additions outside baseline count tests.'),
 ('FIX-DEL','Source delivered-order copy',delivered['order_id']+' / '+delivered['opportunity_id'],'Clone a delivered source transaction. Preserve the original and use separate copies for unknown, zero, reversal and handover/finance variants.'),
 ('FIX-ROLE','Constructed role setup','Authorized and unauthorized test accounts; account identities pending','Apply agreed scoped role grants to copied records. Never use an administrator account as a substitute for a business role.'),
 ('FIX-TIME','Constructed timing setup','Enquiry and task events derived from the agreed time rules','Use the agreed target, staffed calendar, timezone and precision for exact-boundary and next-unit cases.')
]
fixtures=[dict(zip(['fixture_id','fixture_type','source_or_test_identity','setup_and_reset_rule'],x),readiness_status='Preparation not confirmed',prepared_by='',prepared_date='') for x in FIXTURES]
csvwrite('registers/test_fixtures.csv',fixtures)
tests=[];steps=[];execution=[]
for case in CASES:
    cid,title,role,fixture,system,bc,decisions,state,precondition,actions=case
    c=dict(test_case_id=cid,title=title,proposed_business_role_ids=role,fixture_id=fixture,preconditions=precondition,system_requirement_ids=system,business_acceptance_ids=bc,system_decision_ids=decisions,design_status=state,case_version='1.0',proposed_test_priority='Not agreed')
    c['functional_specification_ids']=';'.join(sorted(set().union(*(ids(R[x]['functional_specification_ids']) for x in ids(system)))))
    c['solution_ids']=';'.join(x['solution_id'] for x in sol if ids(x['system_requirement_ids'])&ids(system))
    c['verification_ids']=';'.join(x['verification_id'] for x in ver if x['system_requirement_id'] in ids(system))
    c['source_requirement_ids']=';'.join(x['requirement_id'] for x in trace0 if ids(x['system_requirement_ids'])&ids(system))
    c['steps']='\n'.join(f'{i}. {x[0]}' for i,x in enumerate(actions,1));c['expected_results']='\n'.join(f'{i}. {x[1]}' for i,x in enumerate(actions,1));tests.append(c)
    for i,(action,expected) in enumerate(actions,1):steps.append(dict(test_case_id=cid,step_number=i,test_action=action,expected_result=expected))
    execution.append(dict(test_case_id=cid,execution_status='Not executed',tester_name='',run_id='',build_reference='',environment_reference='',execution_date='',actual_result='',evidence_reference='',defect_or_exception_reference='',review_notes=''))
csvwrite('registers/uat_test_cases.csv',tests);csvwrite('registers/test_steps.csv',steps);csvwrite('templates/execution_register.csv',execution)

READINESS=[
 ('RC01','Business scope and requirement baseline','Confirm selected scope, requirement versions, business acceptance conditions and a reviewable solution baseline.','ST01;ST02'),
 ('RC02','Open rules and conditional designs','Resolve the applicable Booked, Delivered, cancellation and financial rule decisions; baseline UAT17 and UAT21 expected outcomes.','ST02;ST05;ST06;ST08'),
 ('RC03','Working test solution','Identify the configured build, isolated environment, available features and controlled change process.','ST07'),
 ('RC04','Earlier technical testing','Review system and integration test evidence and relevant known defects before business execution.','ST07;ST02'),
 ('RC05','Quality prerequisite evidence','Agree QP criteria and review the applicable technical evidence PE01 to PE06, including accepted exceptions.','ST07;ST05;ST02'),
 ('RC06','Business reviewers and accounts','Name the business testers and decision authority; confirm scoped role accounts and permissions.','ST01;ST02;ST05;ST06;ST07'),
 ('RC07','Isolated data and reset','Prepare source copies and constructed fixtures, validate the fixed baseline and prove reset between independent cases.','ST07;ST08'),
 ('RC08','Reviewed cases and expected results','Review all selected case versions and expected results, including QP06 criteria and UAT31.','ST02;ST05;ST06'),
 ('RC09','Defect and exception process','Agree severity, triage, fix/retest, blocked-case and accepted-exception handling.','ST02;ST05;ST07'),
 ('RC10','Run context and evidence capture','Record run, build, environment and baseline identifiers and the method for storing accessible evidence.','ST02;ST07'),
 ('RC11','Time and reporting conventions','Agree staffed calendar, target, validity precision, cohort boundaries and report revision treatment.','ST02;ST05;ST07;ST08'),
 ('RC12','Exit and acceptance authority','Agree exit criteria, in-scope case selection and who may accept outcomes and residual issues.','ST01;ST02;ST05;ST06')
]
ready=[dict(zip(['criterion_id','criterion','evidence_needed','proposed_review_role_ids'],x),status='Not assessed',evidence_reference='',reviewer_name='',review_date='',decision_reference='') for x in READINESS]
csvwrite('registers/entry_readiness.csv',ready)
PREREQS=[
 ('PE01','QUAL01','QP01','VER25','Role and record access matrix and allow/deny evidence','ST07;ST02;ST05','UAT29;UAT30'),
 ('PE02','QUAL02','QP02','VER26','Agreed response distribution under the stated workload and volume','ST07',''),
 ('PE03','QUAL03','QP03','VER27','Agreed availability window, recovery-time and data-loss-point evidence','ST07',''),
 ('PE04','QUAL04','QP04','VER28','Agreed capacity, concurrent update and duplicate-event evidence','ST07',''),
 ('PE05','QUAL05','QP05','VER29','Agreed history retention, retrieval and protected review evidence','ST07;ST05',''),
 ('PE06','QUAL06','QP06','VER30','Agreed usability task set, users, devices and measurable criteria','ST02;ST03;ST06;ST07','UAT31')
]
prereqs=[dict(zip(['prerequisite_id','system_quality_id','quality_parameter_id','verification_id','evidence_needed','proposed_review_role_ids','related_uat_case_ids'],x),status='Not assessed',evidence_reference='',reviewer_name='',review_date='',exception_or_decision_reference='') for x in PREREQS]
csvwrite('registers/technical_prerequisites.csv',prereqs)

syscoverage=[]
for x in sys:
    direct=';'.join(t['test_case_id'] for t in tests if x['system_requirement_id'] in ids(t['system_requirement_ids']))
    pe=';'.join(p['prerequisite_id'] for p in prereqs if x['system_requirement_id']==p['system_quality_id'])
    row=dict(x);row.update(uat_case_ids=direct,technical_prerequisite_ids=pe,acceptance_route='Business UAT plus prerequisite evidence' if direct and pe else ('Business UAT' if direct else 'Technical prerequisite evidence'),execution_status='Not executed');syscoverage.append(row)
csvwrite('registers/system_uat_coverage.csv',syscoverage)
tr=[]
for x in trace0:
    row=dict(x);row['uat_case_ids']=';'.join(t['test_case_id'] for t in tests if ids(x['system_requirement_ids'])&ids(t['system_requirement_ids']));row['uat_status']='Prepared for review; not executed';tr.append(row)
csvwrite('registers/requirements_traceability.csv',tr)
bc=[]
for x in bc0:
    row=dict(x);row['uat_case_ids']=';'.join(t['test_case_id'] for t in tests if x['business_acceptance_id'] in ids(t['business_acceptance_ids']));bc.append(row)
csvwrite('registers/business_acceptance_coverage.csv',bc)

defect_headers=['defect_id','test_case_id','run_id','build_reference','summary','severity','expected_result','actual_result','reproduction_steps','evidence_reference','status','assigned_to','resolution_reference','retest_case_id','retest_result','reviewer','accepted_exception_reference']
csvwrite('templates/defect_register.csv',[],defect_headers)
sign_headers=['review_id','run_id','build_reference','baseline_version','reviewer_name','confirmed_authority','decision','decision_date','case_and_evidence_scope','open_defects_or_exceptions','conditions','follow_up_owner','decision_reference']
csvwrite('templates/acceptance_record.csv',[],sign_headers)

sources=[{**{k:v for k,v in x.items() if k!='use_in_solution_mapping'},'use_in_uat':x['use_in_solution_mapping']} for x in readcsv(ROOT/'ba/solution-mapping/registers/source_register.csv')]
for sid,path,title in [
 ('E48','ba/solution-mapping/registers/solution_mapping.csv','Proposed solution changes'),
 ('E49','ba/solution-mapping/registers/system_coverage.csv','System to solution coverage'),
 ('E50','ba/solution-mapping/registers/requirements_traceability.csv','Solution traceability'),
 ('E51','ba/solution-mapping/registers/dependencies.csv','Open solution dependencies'),
 ('E52','ba/solution-mapping/registers/implementation_options.csv','Unselected implementation alternatives'),
 ('E53','ba/solution-mapping/registers/worked_cases.csv','Unexecuted worked cases'),
 ('E54','ba/solution-mapping/docs/solution_mapping_and_evaluation.md','Solution Mapping and Evaluation')]:
    row={k:'' for k in sources[0]};row.update(source_id=sid,source_name=title,project_path=path,evidence_status='Proposed review input; no implemented solution or executed UAT',use_in_uat='Prepare business acceptance designs and readiness evidence while preserving source status');sources.append(row)
csvwrite('registers/source_register.csv',sources)
if not (STEP/'data/source_snapshot.json').exists():put('data/source_snapshot.json',json.dumps({'purpose':'UAT preparation version 1.0 source snapshot; refresh requires evidence review','files':[{'source_id':x['source_id'],'path':x['project_path'],'sha256':hashlib.sha256((ROOT/x['project_path']).read_bytes()).hexdigest()} for x in sources]},indent=2)+'\n')
put('data/uat_status.json',json.dumps({'version':'1.0','status':'Prepared for review; execution not started','planned_uat_cases':32,'test_steps':96,'conditional_rule_cases':['UAT17','UAT21'],'conditional_quality_cases':['UAT31'],'entry_readiness_conditions':12,'technical_prerequisites':6,'test_fixtures':9,'source_requirements':14,'system_requirements':30,'business_acceptance_conditions':7,'selected_implementation_option':None,'readiness':'Not assessed','completed_live_interviews':0,'approved_requirements':0,'acceptance_tests_executed':0,'passed_tests':0,'failed_tests':0,'actual_results_recorded':0,'defects_logged':0,'acceptance_decisions_recorded':0,'implementation_completed':False,'measured_benefit':False,'budget_status':'Not agreed','execution_schedule_status':'Not agreed'},indent=2)+'\n')
roles=readcsv(ROOT/'ba/step-01/registers/stakeholder_register.csv')
payload={'title':'Mahindra Dealership User Acceptance Testing','author':'Yash Bodhare','design_version':'1.0','cases':tests,'steps':steps,'readiness':ready,'prerequisites':prereqs,'system_coverage':syscoverage,'requirement_traceability':tr,'acceptance_coverage':bc,'fixtures':fixtures,'roles':[{'role_id':x['stakeholder_id'],'role':x['role']} for x in roles],'source_register':'ba/uat/registers/source_register.csv','case_source_paths':['ba/system-requirements/registers/system_requirements.csv','ba/system-requirements/registers/verification_conditions.csv','ba/solution-mapping/registers/solution_mapping.csv','ba/uat/registers/uat_test_cases.csv','ba/uat/registers/test_steps.csv']}
put('data/workbook_data.json',json.dumps(payload,ensure_ascii=False,indent=2)+'\n')

def case_blocks(cid):
    t=next(x for x in tests if x['test_case_id']==cid);actionrows=[x for x in steps if x['test_case_id']==cid]
    return [('h2',cid+' '+t['title']),('source','Fixture '+t['fixture_id']+'  |  Conditions '+t['business_acceptance_ids'].replace(';',', ')+'  |  Design '+t['design_status']),('p','Precondition: '+t['preconditions']),('table',['Action','Expected result'],[[x['test_action'],x['expected_result']] for x in actionrows],[3.2,3.7])]

pages=[[
 ('title','Mahindra Dealership\nUser Acceptance Testing Plan'),('subtitle','Business Scenarios, Execution Evidence and Acceptance'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0'),('meta','Status  Prepared for review  |  Execution not started'),
 ('h2','Purpose'),('p','Prepare business users to check whether the selected, configured solution supports the agreed XUV 3XO enquiry-to-delivery work in one pilot operating unit serving Mumbai–Thane. The plan defines business cases, expected outcomes, test data, entry conditions, defect handling, evidence and acceptance records.'),
 ('h2','Position in the delivery process'),('p','UAT planning can develop alongside requirements and solution design. Actual UAT follows a working configuration or build and the relevant system and integration testing. Business representatives then execute agreed scenarios and assess suitability for their work before the applicable acceptance and release decision. Solution mapping alone does not make a solution ready for UAT.'),
 ('h2','Current preparation'),('p','This pack contains 32 draft business test cases with 96 action and expected-result pairs. Twelve entry conditions and six technical prerequisite records remain Not assessed. No configured build, execution result, defect, business sign-off or achieved benefit is recorded.'),
 ('definitions',[
  ('UAT','User Acceptance Testing. Business users execute agreed work scenarios and compare actual outcomes with reviewed expected results.'),
  ('OPP','One customer purchase opportunity. OPP005 and OPP007 are enquiry IDs, not vehicle models. Test cases use isolated copies of source records.'),
  ('Test and role codes','UAT identifies a business test case, RC an entry-readiness condition and PE technical prerequisite evidence. FIX identifies an isolated test-data setup; ST identifies a stakeholder role.'),
  ('Requirement links','BR means business, SR stakeholder, FR functional and NFR nonfunctional requirement. FS is a functional capability; SYS and QUAL identify system behavior and quality requirements.'),
  ('Acceptance and source links','BC identifies a proposed business acceptance condition, VER a verification condition, SOL a proposed change, SD a system decision, QP a quality parameter and E a source.')]),
 ('source','The requirements and implementation alternatives remain proposed and unselected. The pack is acceptance preparation, with actual result and sign-off fields blank. [E29, E40, E44, E45, E48, E52]')],
 [
 ('h1','Business scope and test evidence'),('p','UAT covers linked customer intent, actual contact, qualification, next actions, quotations, booking commitments, readiness, actual handover, financial completeness, reporting and authorized access. It checks observable business behavior and whether the agreed records and controls support the work.'),
 ('table',['Business area','Representative case coverage'],[
  ['Identity and permitted work','UAT01 to UAT04 preserve purchase intent, ownership and contact permission.'],
  ['Contact and next action','UAT05 to UAT12 separate actual events, drive outcomes, relevant tasks and independent flags.'],
  ['Quotes and bookings','UAT13 to UAT17 cover current terms, versions, repeat bookings and original promises.'],
  ['Readiness handover and finance','UAT18 to UAT25 distinguish dependencies, actual delivery, missing amounts and event history.'],
  ['Reporting access and full journey','UAT26 to UAT32 cover counts, cohorts, report revisions, permissions, usability and end-to-end work.']],[1.85,5.05]),
 ('h2','Retained baseline'),('p','The source has 80 distinct enquiries, with 60 mature and 20 recent at 28 November 2026 at 00:00 IST. Sixteen within-window deliveries give 16 ÷ 60 = 26.7%. Five selected gap categories contain 33 flags across 26 distinct opportunities. Baseline tests use an exact reset of that snapshot, without earlier case mutations.'),
 ('p','The 16 delivered sample transactions have ₹9.20 lakh total contribution and ₹57,500 mean contribution on their stated basis. These are different from vehicle prices and dealership profit. The separate four-outlet scenario with 900 deliveries and ₹3.60 crore profit before tax remains business context, not an expected UAT improvement.'),
 ('source','Detailed model and cost analysis and marketing campaign design remain separate workstreams. Technical load, recovery, capacity and retention tests supply prerequisite evidence; the business UAT pack does not report them as executed. [E01, E05, E06, E07, E40, E43]')],
 [
 ('h1','Participants and responsibilities'),('p','Business roles are proposed participants. Names, account grants, execution dates and acceptance authority require confirmation. The Business Analyst prepares and coordinates the cases and traceability; that role does not itself provide business sign-off.'),
 ('table',['Role','Proposed UAT responsibility'],[
  ['ST03 Sales consultants','Execute customer intent, activity, qualification, task, quotation and booking cases.'],
  ['ST02 Sales manager','Review operational fit, priorities, exceptions, commitment work and case outcomes.'],
  ['ST04 Finance coordinator; ST05 Finance controller','Check funding, financial completeness, contribution basis, corrections and reversal cases.'],
  ['ST06 Inventory and delivery','Check allocation, preparation, actual handover evidence and delivery records.'],
  ['ST08 Data analyst','Reconcile cohorts, populations, source counts and report definitions.'],
  ['ST07 CRM or IT team','Provide the controlled build, accounts, resets, technical evidence and defect investigation.'],
  ['ST01 Business authority or sponsor','Confirm the scope, review authority, exit criteria and final acceptance decision.'],
  ['ST10 Business Analyst','Maintain cases, expected outcomes, coverage, review records and defect or retest coordination.']],[2.0,4.9]),
 ('h2','Run context'),('p','Before execution, identify the run, environment, build, agreed baseline and rule versions, named testers, source fixture revision and evidence location. Use authorized business-role accounts. Retain separate run records and prior evidence when the build or expected outcomes change.'),
 ('source','Named business testers, role grants and acceptance authority remain for confirmation. [E11, E42, E44, E51]')],
 [
 ('h1','Entry conditions'),('p','All entry-readiness records are Not assessed. Record evidence, reviewer and date when assessed. An accepted exclusion also needs its decision reference. Entry evidence supports a human entry decision; it does not automatically authorize execution.'),
 ('table',['ID','Condition','Evidence to confirm'],[[x[0],x[1],x[2]] for x in READINESS],[.6,1.8,4.5]),
 ('source','Open source questions, A06, SD01 to SD06, quality parameters and solution dependencies remain open. UAT preparation does not resolve them. Execution dates and resource commitments remain unagreed. [E23, E35, E43, E44, E51]')],
 [
 ('h1','Case design test data and unresolved outcomes'),('p','Every case has a stable ID, proposed business role, precondition, fixture, three actions and step-specific expected results. The execution workbook keeps planned outcomes separate from tester inputs, actual results, evidence and defect or exception references.'),
 ('h2','Isolated data and reset'),('p','The fixture register distinguishes exact source copies from constructed test setups. Restore fresh data for independent cases. Baseline cohort, financial and issue-count tests must use the unchanged 80-record snapshot. New test enquiries, reversals or task edits from another case must not contaminate that baseline.'),
 ('p','FIX-NEW uses clearly separate synthetic test identifiers. FIX-ROLE requires agreed authorized and unauthorized accounts. FIX-TIME derives exact boundaries from the agreed calendar and precision. Prepare field mappings and reset evidence in the actual selected solution before execution.'),
 ('table',['Case','Unresolved expectation','Required review'],[
  ['UAT17','Booking when a delivery date is not supportable','Resolve SD01 and retain only the selected expected branch in the run baseline.'],
  ['UAT21','Handover with incomplete finance','Resolve A06 and SD02, then baseline the expected status and reporting behavior.'],
  ['UAT31','Business usability','Agree QP06 representative tasks, users, devices, access needs and measurable criteria.']],[.8,2.25,3.85]),
 ('h2','Test selection and priority'),('p','Review the case set against the selected scope, business risk and dependencies before agreeing execution priority. Proposed test priority remains Not agreed. A scope exclusion needs an authorized reason and its effect on coverage. A conditional or blocked case cannot be counted as passed.'),
 ('source','The source dataset remains unchanged. Test actions describe proposed isolated execution; they are not completed customer activity or live dealership records. [E05, E35, E40, E43, E44]')],
 [('h1','Contact and independent quotation checks')]+case_blocks('UAT05')+case_blocks('UAT12')+[
  ('source','Record actual outcomes and evidence in the Execution sheet when these cases run. Both cases currently remain Not executed. [E05, E45, E53]')],
 [('h1','Handover and financial rule checks')]+case_blocks('UAT19')+case_blocks('UAT21')+[
  ('source','UAT21 is conditional. Its alternative gate must be fully specified from the approved decision before execution; this plan does not select that rule. [E03, E23, E35, E44]')],
 [('h1','Financial and cohort reconciliation checks')]+case_blocks('UAT23')+case_blocks('UAT27')+[
  ('source','These are reference checks on the retained source population. Passing them would establish behavior on the test data, not increased sales or profit in an operating dealership. [E01, E05, E07]')],
 [
 ('h1','Execution records defects and retesting'),('p','Begin only after the recorded entry decision and reviewed run baseline. For each action, compare the actual business outcome with the expected result, retain evidence, and record the final case result. A formula checking the workbook is not an executed business test.'),
 ('table',['Result','Use'],[
  ['Not executed','No case execution has been recorded. This is the initial state of all 32 cases.'],
  ['Pass','The executed case meets its reviewed expected outcomes with complete evidence and run context.'],
  ['Fail','One or more expected outcomes are not met. Link the observed result and defect record.'],
  ['Blocked','Execution cannot complete because a required condition is unavailable. Retain reason and evidence.'],
  ['Not applicable','A documented authorized scope decision excludes the case. It is not a pass.']],[1.4,5.5]),
 ('h2','Defect record'),('p','Record a defect only from an actual observed discrepancy. Include the case and run, build and environment, expected and actual behavior, reproducible actions, evidence, business impact, agreed severity, assigned role and status. Severity reflects the observed impact under the agreed scheme; no defect or severity finding is pre-populated here.'),
 ('h2','Triage and retest'),('p','The relevant business role and technical team review the issue, scope the fix and record the resolution. Retest on the identified build with reset data and retained evidence. Review related cases where a shared rule or source changes. Retain the original failure and link the retest; do not overwrite it with a later pass.'),
 ('source','The execution, defect and acceptance templates have blank actuals. The workbook reports incomplete result records separately and shows Not run when no valid Pass or Fail result is recorded. [E19, E37, E45]')],
 [
 ('h1','Technical evidence and acceptance coverage'),('p','All 24 system behaviors have planned business UAT coverage. Access and usability quality also have direct business cases. Response, recovery, capacity and retention quality need reviewed technical prerequisite evidence; a business user is not being asked to perform a load or recovery test.'),
 ('table',['ID','Quality area','Acceptance route'],[
  ['PE01','Access QP01','Technical permission evidence plus UAT29 and UAT30 scoped business checks.'],
  ['PE02','Response QP02','Reviewed technical response evidence under the agreed volume and workload.'],
  ['PE03','Recovery QP03','Reviewed availability, recovery-time and acceptable data-loss-point evidence.'],
  ['PE04','Capacity QP04','Reviewed load, concurrency and duplicate-event evidence at the agreed scale.'],
  ['PE05','History QP05','Reviewed retention, retrieval and protected history evidence for the agreed duration.'],
  ['PE06','Usability QP06','Agreed task criteria and readiness evidence, then UAT31 with business users.']],[.65,1.4,4.85]),
 ('h2','Traceability'),('p','The registers retain all 14 source requirement rows and add planned UAT case links. Separate tables map all 30 system requirements to direct UAT or prerequisite evidence, and all seven business acceptance conditions to relevant cases. The links describe planned verification coverage and do not establish executed or accepted coverage.'),
 ('p','Business outcomes such as increased deliveries and earnings need later operating evidence and attributable costs. UAT checks whether the agreed work, controls and measurement basis are suitable; it does not demonstrate a financial improvement merely because a case passes.'),
 ('source','All six technical prerequisite records remain Not assessed. Source quality values remain unagreed, and existing source verification conditions remain Not executed. [E29, E31, E40, E43, E45, E50]')],
 [
 ('h1','Exit criteria and acceptance decision'),('p','Agree the exit criteria before execution. The proposed review requires a complete record for the selected in-scope cases, agreed expected outcomes met or individually accepted exceptions, resolved or explicitly accepted residual issues, reviewed technical prerequisites and traceable business evidence.'),
 ('h2','Pass rate and completeness'),('p','A pass rate uses recorded Pass results divided by recorded Pass plus Fail results. Blocked, Not executed and Not applicable cases are displayed separately. Execution coverage uses recorded Pass plus Fail results against the planned case count. A high rate on a partial run does not establish completion or acceptance.'),
 ('h2','Acceptance record'),('p','The authorized business reviewers record the run, build and baseline, evidence reviewed, decision, unresolved issues, accepted conditions, responsible follow-up roles and dated decision reference. The Sign-off sheet is a blank decision record. No business reviewer, signature, acceptance date or release approval has been supplied.'),
 ('h2','Conditional acceptance or rejection'),('p','If conditions remain, record their business effect, accepted exception reference and required resolution or monitoring. A rejection retains its reasons and required corrective work. The applicable release authority makes the release decision using UAT and the wider delivery evidence; a workbook summary does not make that decision.'),
 ('h2','Current status'),('p','The UAT plan and execution template are prepared for review. Thirty-two cases and 96 test actions have been designed. All cases remain Not executed, entry readiness and technical evidence remain Not assessed, and actual results, defects and sign-off records remain blank. Implementation, achieved benefit, execution schedule and budget remain unrecorded or unagreed.'),
 ('source','UAT preparation is the current BA focus. Configuration or build, earlier technical testing, business execution, acceptance and release each require their own evidence. [E29, E43, E44, E45, E51, E54]')]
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
put('docs/user_acceptance_testing_plan.md','\n'.join(md))
put('README.md','''# User Acceptance Testing

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: prepared for review; execution not started.** UAT planning follows the requirements and solution mapping work. Actual execution needs the agreed baseline, a working configured solution, relevant technical test evidence and a recorded entry decision.

- [UAT plan](Mahindra_Dealership_User_Acceptance_Testing_Plan.docx)
- [Test cases and execution workbook](Mahindra_Dealership_UAT_Test_Cases_and_Execution.xlsx)
- [Readable plan](docs/user_acceptance_testing_plan.md)
- [Thirty-two detailed case designs](registers/uat_test_cases.csv)
- [Ninety-six actions and expected results](registers/test_steps.csv)
- [Entry readiness](registers/entry_readiness.csv)
- [Technical prerequisite evidence](registers/technical_prerequisites.csv)
- [Test fixtures and reset rules](registers/test_fixtures.csv)
- [Requirements traceability](registers/requirements_traceability.csv)
- [System acceptance routes](registers/system_uat_coverage.csv)
- [Business acceptance coverage](registers/business_acceptance_coverage.csv)
- [Sources](registers/source_register.csv)

Use a separate workbook copy for each execution run. Record reviewed case versions, tester, build, environment, actual results, evidence and defect or exception references. Archive earlier failures and retests. Rebuilding creates a fresh planning template; preserve any completed run before regeneration.

All 32 cases are initially Not executed. UAT17 and UAT21 require rule decisions, and UAT31 requires agreed usability criteria. All 12 entry conditions and six technical prerequisites are Not assessed. The four technical quality areas of response, recovery, capacity and retention are prerequisite evidence rather than direct business test cases.

Validate from the repository root:

```bash
python3 ba/uat/scripts/validate_uat.py
```

Rebuild the plan and CSV designs with python-docx installed:

```bash
python3 ba/uat/scripts/build_uat.py
```

The workbook builder uses the bundled JavaScript artifact-tool runtime and the generated JSON design payload. See the repository reproduction guide. Source snapshots remain frozen until intentional evidence review. Render and inspect the plan and workbook after a content or layout change.

[Return to Business Analysis](../README.md)
''')
print(STEP/(NAME+'.docx'))
