"""Check UAT preparation integrity; this does not execute business UAT."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, re, zipfile
import xml.etree.ElementTree as ET

U = Path(__file__).resolve().parents[1]
ROOT = U.parents[1]
checks = []

def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def check(name, passed):
    checks.append({'name': name, 'pass': bool(passed)})

def ids(value):
    return set(filter(None, value.split(';')))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

cases = rows(U/'registers/uat_test_cases.csv')
steps = rows(U/'registers/test_steps.csv')
execution = rows(U/'templates/execution_register.csv')
ready = rows(U/'registers/entry_readiness.csv')
prereqs = rows(U/'registers/technical_prerequisites.csv')
fixtures = rows(U/'registers/test_fixtures.csv')
trace = rows(U/'registers/requirements_traceability.csv')
coverage = rows(U/'registers/system_uat_coverage.csv')
bc = rows(U/'registers/business_acceptance_coverage.csv')
sources = rows(U/'registers/source_register.csv')
status = json.loads((U/'data/uat_status.json').read_text())
case_ids = {x['test_case_id'] for x in cases}
check('32 unique stable case identifiers', len(cases)==32 and case_ids=={f'UAT{i:02}' for i in range(1,33)})
check('96 nonempty action and expected-result pairs', len(steps)==96 and all(x['test_action'] and x['expected_result'] for x in steps))
check('Every case has exactly three ordered steps', all([x['step_number'] for x in steps if x['test_case_id']==cid]==['1','2','3'] for cid in case_ids))
check('Step text matches the canonical case design', all(x['steps']=='\n'.join(f"{s['step_number']}. {s['test_action']}" for s in steps if s['test_case_id']==x['test_case_id']) and x['expected_results']=='\n'.join(f"{s['step_number']}. {s['expected_result']}" for s in steps if s['test_case_id']==x['test_case_id']) for x in cases))
check('Conditional rule and usability designs remain explicit', {x['test_case_id'] for x in cases if x['design_status']=='Pending rule decision'}=={'UAT17','UAT21'} and {x['test_case_id'] for x in cases if x['design_status']=='Pending quality criteria'}=={'UAT31'})
check('All remaining cases are draft and priorities unagreed', all(x['design_status'] in {'Draft for review','Pending rule decision','Pending quality criteria'} and x['proposed_test_priority']=='Not agreed' for x in cases))
check('Nine source-copy or isolated constructed fixtures', len(fixtures)==9 and all(x['fixture_id'] in {f['fixture_id'] for f in fixtures} for x in cases) and all(x['readiness_status']=='Preparation not confirmed' and not x['prepared_by'] and not x['prepared_date'] for x in fixtures))
roles={x['stakeholder_id'] for x in rows(ROOT/'ba/step-01/registers/stakeholder_register.csv')}
system=rows(ROOT/'ba/system-requirements/registers/system_requirements.csv')
sys_ids={x['system_requirement_id'] for x in system}
bc_ids={x['business_acceptance_id'] for x in bc}
sd_ids={x['decision_id'] for x in rows(ROOT/'ba/system-requirements/registers/system_decisions.csv')}
check('All role requirement acceptance and decision links resolve', all(ids(x['proposed_business_role_ids'])<=roles and ids(x['system_requirement_ids'])<=sys_ids and ids(x['business_acceptance_ids'])<=bc_ids and ids(x['system_decision_ids'])<=sd_ids for x in cases))
ver_ids={x['verification_id'] for x in rows(ROOT/'ba/system-requirements/registers/verification_conditions.csv')}
sol_ids={x['solution_id'] for x in rows(ROOT/'ba/solution-mapping/registers/solution_mapping.csv')}
check('Source requirement solution and verification links resolve', all(ids(x['source_requirement_ids'])<={r['requirement_id'] for r in trace} and ids(x['solution_ids'])<=sol_ids and ids(x['verification_ids'])<=ver_ids for x in cases))
check('Every execution record remains unexecuted with blank actuals', len(execution)==32 and {x['test_case_id'] for x in execution}==case_ids and all(x['execution_status']=='Not executed' and all(not v for k,v in x.items() if k not in {'test_case_id','execution_status'}) for x in execution))
check('Twelve readiness records remain unassessed without evidence', len(ready)==12 and all(x['status']=='Not assessed' and all(not x[k] for k in ['evidence_reference','reviewer_name','review_date','decision_reference']) for x in ready))
check('Six quality prerequisite records remain unassessed', len(prereqs)==6 and {x['system_quality_id'] for x in prereqs}=={f'QUAL{i:02}' for i in range(1,7)} and all(x['status']=='Not assessed' and all(not x[k] for k in ['evidence_reference','reviewer_name','review_date','exception_or_decision_reference']) for x in prereqs))
check('No pre-populated defect or acceptance decisions', not rows(U/'templates/defect_register.csv') and not rows(U/'templates/acceptance_record.csv'))
original_trace=rows(ROOT/'ba/solution-mapping/registers/requirements_traceability.csv')
check('All 14 source traceability rows and statuses are preserved', len(trace)==14 and all(all(new[k]==v for k,v in old.items()) for old,new in zip(original_trace,trace)))
check('Planned traceability links contain known cases', all(ids(x['uat_case_ids'])<=case_ids and x['uat_status']=='Prepared for review; not executed' for x in trace))
check('All 30 SRS statements and original columns are preserved', len(coverage)==30 and all(all(new[k]==v for k,v in old.items()) for old,new in zip(system,coverage)))
check('All 24 system behaviors have direct planned UAT coverage', all(x['uat_case_ids'] and ids(x['uat_case_ids'])<=case_ids for x in coverage if x['system_requirement_id'].startswith('SYS')))
check('Quality acceptance routes distinguish business and technical evidence', all(x['technical_prerequisite_ids'] and (bool(x['uat_case_ids'])==(x['system_requirement_id'] in {'QUAL01','QUAL06'})) for x in coverage if x['system_requirement_id'].startswith('QUAL')))
original_bc=rows(ROOT/'ba/business-requirements/registers/business_acceptance.csv')
check('Seven business acceptance conditions retain their proposed status', len(bc)==7 and all(all(new[k]==v for k,v in old.items()) and new['uat_case_ids'] and ids(new['uat_case_ids'])<=case_ids for old,new in zip(original_bc,bc)))
check('54 source paths and frozen source hashes resolve', len(sources)==54 and {x['source_id'] for x in sources}=={f'E{i:02}' for i in range(1,55)} and all((ROOT/x['project_path']).is_file() for x in sources) and all(digest(ROOT/x['path'])==x['sha256'] for x in json.loads((U/'data/source_snapshot.json').read_text())['files']))
for rel,total in [('ba/step-03/registers/validation_questions.csv',20),('ba/business-requirements/registers/design_assumptions.csv',7),('ba/functional-requirements/registers/clarifications.csv',8),('ba/system-requirements/registers/system_decisions.csv',6),('ba/system-requirements/registers/quality_parameters.csv',6)]:
    rs=rows(ROOT/rel)
    check('Source open status preserved: '+Path(rel).stem,len(rs)==total and all(x.get('status','').startswith('Open') for x in rs))
check('No implementation executed results or business acceptance is claimed', all(status[k]==0 for k in ['completed_live_interviews','approved_requirements','acceptance_tests_executed','passed_tests','failed_tests','actual_results_recorded','defects_logged','acceptance_decisions_recorded']) and not status['implementation_completed'] and not status['measured_benefit'] and status['selected_implementation_option'] is None and status['readiness']=='Not assessed')
check('Status counts agree with UAT designs', status['planned_uat_cases']==len(cases) and status['test_steps']==len(steps) and status['entry_readiness_conditions']==len(ready) and status['technical_prerequisites']==len(prereqs) and status['test_fixtures']==len(fixtures))
docpath=U/'Mahindra_Dealership_User_Acceptance_Testing_Plan.docx'
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with zipfile.ZipFile(docpath) as z:
    tree=ET.fromstring(z.read('word/document.xml'))
    doc_text=' '.join(tree.itertext())
check('Plan explains planning versus actual business execution', 'Actual UAT follows a working configuration or build' in doc_text and 'system and integration testing' in doc_text)
check('Plan explains enquiry identifiers and keeps independent baselines', all(x in doc_text for x in ['OPP005 and OPP007 are enquiry IDs','80 distinct enquiries','60 mature and 20 recent','26.7%','33 flags across 26','₹9.20 lakh','₹57,500','₹3.60 crore']))
check('Professional plan avoids personal decision history and lesson numbering', not any(re.search(p,doc_text,re.I) for p in [r'project owner agreed',r'owner requested',r'moving on to step',r'step [123] artifacts']))
check('No paragraph border callout boxes', not tree.findall('.//w:pBdr',ns))

X={'x':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
bookpath=U/'Mahindra_Dealership_UAT_Test_Cases_and_Execution.xlsx'
with zipfile.ZipFile(bookpath) as z:
    book=ET.fromstring(z.read('xl/workbook.xml'))
    names=[x.attrib['name'] for x in book.findall('x:sheets/x:sheet',X)]
    strings=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        strings=[''.join(s.itertext()) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    sheets=[ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')) for i in range(1,8)]
    def cells(sheet):
        result={}
        for c in sheet.findall('.//x:sheetData/x:row/x:c',X):
            v=c.find('x:v',X);value=v.text if v is not None else ''
            if c.attrib.get('t')=='s':value=strings[int(value)]
            if c.attrib.get('t')=='inlineStr':value=''.join(c.find('x:is',X).itertext())
            result[c.attrib['r']]=value or ''
        return result
    ss,ex,design,cov,rd,defects,sign=map(cells,sheets)
    check('Seven workbook sheets provide separate planning and actual records',names==['UAT Summary','Execution','Test Design','Coverage','Readiness','Defects','Sign-off'])
    check('Workbook caches show 32 not executed zero Pass Fail and no acceptance', ss['B17']=='32' and ss['B18']=='32' and all(ss[f'B{i}']=='0' for i in range(19,25)) and ss['B25']=='Not run' and ss['E5']=='Evidence incomplete' and ss['E6']=='Not recorded')
    check('Workbook execution actuals and context are blank', all(ex[f'E{i}']=='Not executed' and ex[f'L{i}']=='Not executed' and all(not ex.get(f'{c}{i}') for c in ['D','F','G','H','I','J','K']) for i in range(7,39)) and all(not ss.get(f'B{i}') for i in range(4,14)))
    check('Workbook readiness and prerequisite actuals remain blank', all(rd[f'C{i}']=='Not assessed' and all(not rd.get(f'{c}{i}') for c in ['D','E','F','G']) for i in list(range(7,19))+list(range(24,30))))
    check('Workbook defects and sign-off decisions are blank', all(not defects.get(f'{c}{i}') for c in 'ABCDEFGHIJKLM' for i in range(7,17)) and all(not sign.get(f'{c}{i}') for c in 'BCDEFGHI' for i in range(7,11)))
    check('Workbook formula cells have no cached errors', not any(c.attrib.get('t')=='e' for sh in sheets for c in sh.findall('.//x:c',X)))
    check('Workbook has filters frozen identifiers and input validation', all(sh.find('x:sheetViews/x:sheetView/x:pane',X) is not None for sh in sheets[1:]) and all(sh.find('x:tableParts',X) is not None for sh in sheets[1:]) and all(sheets[i].find('x:dataValidations',X) is not None for i in [0,1,4,5,6]))
    check('Workbook code explanations and role names are present',ss.get('A30')=='UAT' and 'Sales consultants' in design['C7'] and 'not vehicle models' in ss['C31'])
    check('Temporary mechanics-test values are absent from exported workbook',not any(t in ''.join(z.read(p).decode('utf-8') for p in z.namelist() if p.endswith('.xml')) for t in ['QA-RUN','QA-BUILD','QA-ENV','QA tester','QA-DEFECT','QA temporary observation']))
qa=json.loads((U/'validation/workbook_checks.json').read_text())
check('Tracker input checks passed and all temporary entries were restored',qa['status']=='PASS' and qa['temporary_entries_restored'] and all(x['pass'] for x in qa['qa_checks']))
result={'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','purpose':'Artifact consistency and blank-run integrity; not business UAT execution','checks':checks,'planned_cases':32,'test_actions':96,'business_tests_executed':0}
(U/'validation').mkdir(exist_ok=True)
(U/'validation/uat_checks.json').write_text(json.dumps(result,indent=2)+'\n')
if result['status']!='PASS':
    raise SystemExit(json.dumps(result,indent=2))
print(json.dumps({'status':'PASS','checks_passed':len(checks),'planned_cases':32,'test_actions':96,'business_tests_executed':0}))
