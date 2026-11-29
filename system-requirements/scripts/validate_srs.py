"""Check SRS integrity and relationships; this does not execute the proposed system."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import csv,json,hashlib

STEP=Path(__file__).resolve().parents[1];ROOT=STEP.parents[1]
checks=[]
def check(name,ok):checks.append({'name':name,'pass':bool(ok)})
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def rows(rel):return readcsv(STEP/rel)
def src(rel):return readcsv(ROOT/rel)
def ids(x):return set(filter(None,x.split(';')))
req=rows('registers/system_requirements.csv');R={x['system_requirement_id']:x for x in req}
interfaces=rows('registers/interface_contracts.csv');params=rows('registers/quality_parameters.csv')
access=rows('registers/proposed_access_model.csv');dec=rows('registers/system_decisions.csv')
ver=rows('registers/verification_conditions.csv');trace=rows('registers/requirements_traceability.csv')
sources=rows('registers/source_register.csv');snap=json.loads((STEP/'data/source_snapshot.json').read_text())
fs=src('ba/functional-requirements/registers/functional_behaviors.csv');F={x['specification_id']:x for x in fs}
canon=src('ba/business-requirements/registers/candidate_requirements.csv');C={x['requirement_id']:x for x in canon}
roles={x['stakeholder_id'] for x in src('ba/step-01/registers/stakeholder_register.csv')}
accept={x['business_acceptance_id'] for x in src('ba/business-requirements/registers/business_acceptance.csv')}
assumptions=src('ba/future-state/registers/design_assumptions.csv');A={x['assumption_id'] for x in assumptions}
oldtrace=src('ba/functional-requirements/registers/requirements_traceability.csv')
fc=src('ba/functional-requirements/registers/clarifications.csv');FC={x['clarification_id'] for x in fc}
scn={x['scenario_id'] for x in src('ba/functional-requirements/registers/review_scenarios.csv')}
check('Thirty unique system requirements',len(req)==30 and set(R)=={f'SYS{i:02d}' for i in range(1,25)}|{f'QUAL{i:02d}' for i in range(1,7)})
check('Twenty-four system behaviors and six quality requirements',sum(x['requirement_type']=='System behavior' for x in req)==24 and sum(x['requirement_type']=='System quality' for x in req)==6)
for x in req:
    rid=x['system_requirement_id']
    check(rid+' functional links resolve',bool(ids(x['functional_specification_ids'])) and ids(x['functional_specification_ids'])<=set(F))
    check(rid+' parent acceptance and assumption links resolve',bool(ids(x['parent_requirement_ids'])) and ids(x['parent_requirement_ids'])<=set(C) and ids(x['business_acceptance_ids'])<=accept and ids(x['assumption_ids'])<=A)
    check(rid+' parent needs derive from its functional basis',ids(x['parent_requirement_ids'])==set.union(*(ids(F[z]['parent_requirement_ids']) for z in ids(x['functional_specification_ids']))))
    check(rid+' has statement and verification basis',x['proposed_statement'] and x['fit_criterion'] and x['verification_method'])
    check(rid+' proposed and unapproved',x['status']=='Proposed for business and technical review' and x['implementation_priority']=='Not agreed' and not x['approved_by'] and not x['approval_date'])
    check(rid+' quality parameter agrees with type',(x['quality_parameter_id'] in {z['quality_parameter_id'] for z in params}) if x['requirement_type']=='System quality' else not x['quality_parameter_id'])
check('All thirteen functional capabilities elaborated',set.union(*(ids(x['functional_specification_ids']) for x in req))==set(F) and len(F)==13)
check('Canonical fourteen requirement rows retained',len(trace)==14 and {x['requirement_id'] for x in trace}==set(C))
for old in oldtrace:
    x=next(z for z in trace if z['requirement_id']==old['requirement_id'])
    check(x['requirement_id']+' prior trace fields unchanged',all(x[k]==v for k,v in old.items()))
    check(x['requirement_id']+' system and verification links resolve',bool(ids(x['system_requirement_ids'])) and ids(x['system_requirement_ids'])<=set(R) and bool(ids(x['verification_ids'])) and ids(x['verification_ids'])<={z['verification_id'] for z in ver})
check('Six logical interfaces with unique IDs',len(interfaces)==6 and {x['interface_id'] for x in interfaces}=={f'IF{i:02d}' for i in range(1,7)})
for x in interfaces:
    check(x['interface_id']+' contracts have valid requirements and pending transport',bool(ids(x['system_requirement_ids'])) and ids(x['system_requirement_ids'])<=set(R) and x['transport_and_actual_system']=='Not selected' and 'pending' in x['status'])
check('Six quality parameters remain unagreed and unmeasured',len(params)==6 and {x['quality_parameter_id'] for x in params}=={f'QP{i:02d}' for i in range(1,7)} and all(x['threshold_or_policy']=='Not agreed' and x['measured_result']=='Not measured' and x['status']=='Open' and not x['agreed_by'] and not x['agreement_date'] for x in params))
for x in params:check(x['quality_parameter_id']+' reviewer and decision links resolve',ids(x['review_role_ids'])<=roles and ids(x['decision_ids'])<={z['decision_id'] for z in dec})
check('Eight role proposals remain unapproved',len(access)==8 and len({x['stakeholder_id'] for x in access})==8 and all(x['stakeholder_id'] in roles and x['status']=='Proposed for role and business review' and not x['approved_by'] and not x['approval_date'] for x in access))
check('Six system decision topics remain open',len(dec)==6 and {x['decision_id'] for x in dec}=={f'SD{i:02d}' for i in range(1,7)} and all(x['status']=='Open' and not x['decision'] and not x['decided_by'] and not x['decision_date'] for x in dec))
for x in dec:check(x['decision_id']+' source and review links resolve',ids(x['functional_clarification_ids'])<=FC and ids(x['assumption_ids'])<=A and ids(x['system_requirement_ids'])<=set(R) and ids(x['review_role_ids'])<=roles)
check('Booked and Delivered gate decisions retained','reference Booked' in dec[0]['decision_needed'] and 'A06' in dec[1]['decision_needed'])
check('Thirty verification conditions cover all system requirements',len(ver)==30 and len({x['verification_id'] for x in ver})==30 and {x['system_requirement_id'] for x in ver}==set(R))
for x in ver:
    check(x['verification_id']+' links and evidence resolve',x['system_requirement_id'] in R and ids(x['functional_specification_ids'])<=set(F) and ids(x['existing_review_scenario_ids'])<=scn and bool(x['proposed_expected_evidence']))
    check(x['verification_id']+' is unexecuted',x['execution_status']=='Not executed' and not x['actual_result'] and not x['executed_by'] and not x['execution_date'])
check('Source question and clarification populations remain open',len(src('ba/step-03/registers/validation_questions.csv'))==20 and all(x['status']=='Open' for x in src('ba/step-03/registers/validation_questions.csv')) and len(A)==7 and len(fc)==8 and all(x['status']=='Open' for x in fc))
check('Thirty-nine source entries agree with their frozen snapshot',len(sources)==39 and len(snap['files'])==39 and {(x['source_id'],x['project_path']) for x in sources}=={(x['source_id'],x['path']) for x in snap['files']})
for x in snap['files']:check('Frozen source '+x['source_id']+' unchanged',(ROOT/x['path']).is_file() and hashlib.sha256((ROOT/x['path']).read_bytes()).hexdigest()==x['sha256'])
state=json.loads((STEP/'data/system_specification_status.json').read_text())
check('SRS counts agree with status record',state['total_system_requirements']==30 and state['system_behavior_count']==24 and state['system_quality_count']==6 and state['logical_interface_count']==6 and state['proposed_access_role_count']==8 and state['verification_condition_count']==30 and state['canonical_requirement_count']==14 and state['functional_capability_count']==13)
check('No approvals execution implementation or measured benefits claimed',state['approved_requirements']==state['approved_system_requirements']==state['acceptance_tests_executed']==0 and not state['implementation_completed'] and not state['measured_benefit'] and state['budget_status']==state['delivery_schedule_status']=='Not agreed')
check('Blank system review template',len((STEP/'templates/system_review.csv').read_text().splitlines())==1)
with ZipFile(STEP/'Mahindra_Dealership_System_Requirements_Specification.docx') as z:
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    xml=ET.fromstring(z.read('word/document.xml'));text=' '.join(x.text or '' for x in xml.findall('.//w:t',ns))
    check('Word explains SRS record codes and proposed language','System Requirements Specification' in text[:2200] and 'OPP005 and OPP007 identify enquiry records' in text[:4500] and 'shall expresses a proposed' in text[:3500])
    check('Word includes behavior and quality coverage',all(x in text for x in R))
    check('Word financial and cohort distinctions retained','₹3.60 crore' in text and '₹57,500' in text and 'not a vehicle selling price' in text and '26.7%' in text and '20 recent enquiries' in text)
    check('Word time boundaries and batch receipts explicit','timestamp plus 30 days is at or before the cutoff' in text and 'applied, duplicate with no new effect, rejected or pending review' in text)
    check('Word gate decisions remain explicit','reference rule requires a promised date' in text and 'reference Delivered gate combines' in text and 'SD02' in text)
    check('Word has no conversational owner or lesson narrative',not any(x in text.lower() for x in ['project owner agreed','project owner requested','moving on to step','step number','decisions i have taken']))
    check('Word contains no paragraph borders',not xml.findall('.//w:pBdr',ns))
result={'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','checks_passed':sum(x['pass'] for x in checks),'checks':checks,'summary':{'system_behaviors':24,'quality_requirements':6,'logical_interfaces':6,'open_system_decisions':6,'quality_parameters_unagreed':6,'verification_conditions_unexecuted':30}}
(STEP/'validation').mkdir(exist_ok=True);(STEP/'validation/srs_checks.json').write_text(json.dumps(result,indent=2)+'\n')
if result['status']!='PASS':raise SystemExit(json.dumps([x for x in checks if not x['pass']],indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))
