"""Validate functional-document relationships and review status, not live behavior."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import csv, json, hashlib

STEP=Path(__file__).resolve().parents[1]
ROOT=STEP.parents[1]
checks=[]
def check(name,condition):
    checks.append({'name':name,'pass':bool(condition)})
def rows(rel):
    with (STEP/rel).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def external(rel):
    with (ROOT/rel).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def ids(value):return set(filter(None,value.split(';')))
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
specs=rows('registers/functional_behaviors.csv')
clar=rows('registers/clarifications.csv')
scenarios=rows('registers/review_scenarios.csv')
data=rows('registers/logical_data_requirements.csv')
trace=rows('registers/requirements_traceability.csv')
sources=rows('registers/source_register.csv')
reqs=external('ba/business-requirements/registers/candidate_requirements.csv')
old_trace=external('ba/business-requirements/registers/requirements_traceability.csv')
req_ids={x['requirement_id'] for x in reqs}
spec_ids={x['specification_id'] for x in specs}
sets={
 'parent_requirement_ids':req_ids,
 'future_process_ids':{x['future_process_id'] for x in external('ba/future-state/registers/future_process.csv')},
 'business_acceptance_ids':{x['business_acceptance_id'] for x in external('ba/business-requirements/registers/business_acceptance.csv')},
 'business_rule_ids':{x['rule_id'] for x in external('ba/step-03/registers/business_rules.csv')},
 'assumption_ids':{x['assumption_id'] for x in external('ba/future-state/registers/design_assumptions.csv')},
 'review_role_ids':{x['stakeholder_id'] for x in external('ba/step-01/registers/stakeholder_register.csv')}
}
check('Thirteen unique proposed capabilities',spec_ids=={f'FS{i:02d}' for i in range(1,14)} and len(specs)==13)
check('Canonical requirement population retained',len(req_ids)==14)
for x in specs:
    sid=x['specification_id']
    for field,valid in sets.items():check(sid+' '+field+' links resolve',bool(ids(x[field])) and ids(x[field])<=valid)
    for field in ['trigger','preconditions','proposed_normal_behavior','proposed_exception_behavior','observable_result']:check(sid+' '+field+' present',bool(x[field].strip()))
    check(sid+' is proposed and priority unagreed',x['status']=='Proposed for business and feasibility review' and x['implementation_priority']=='Not agreed' and not x['approved_by'] and not x['approval_date'])
check('All functional and quality parents directly elaborated',{'FR01','FR02','FR03','FR04','FR05','FR06','FR07','NFR01'}<=set.union(*(ids(x['parent_requirement_ids']) for x in specs)))
check('Fourteen trace rows retain their requirement identity',{x['requirement_id'] for x in trace}==req_ids and len(trace)==14)
for old in old_trace:
    new=next(x for x in trace if x['requirement_id']==old['requirement_id'])
    check(old['requirement_id']+' existing trace fields unchanged',all(new[k]==v for k,v in old.items()))
    check(old['requirement_id']+' specification links resolve',bool(ids(new['specification_ids'])) and ids(new['specification_ids'])<=spec_ids)
    check(old['requirement_id']+' scenario links resolve',bool(ids(new['review_scenario_ids'])) and ids(new['review_scenario_ids'])<={x['scenario_id'] for x in scenarios})
check('Sixteen unique review scenarios',len(scenarios)==16 and {x['scenario_id'] for x in scenarios}=={f'SCN{i:02d}' for i in range(1,17)})
for x in scenarios:
    sid=x['scenario_id']
    check(sid+' specification links resolve',bool(ids(x['specification_ids'])) and ids(x['specification_ids'])<=spec_ids)
    check(sid+' requirements and acceptance resolve',ids(x['parent_requirement_ids'])<=req_ids and ids(x['business_acceptance_ids'])<=sets['business_acceptance_ids'])
    check(sid+' no execution claimed',x['execution_status']=='Not executed' and not x['actual_result'] and not x['executed_by'] and not x['execution_date'])
check('Each functional capability has a draft scenario',set.union(*(ids(x['specification_ids']) for x in scenarios))==spec_ids)
check('Eight clarifications remain open',len(clar)==8 and {x['clarification_id'] for x in clar}=={f'FC{i:02d}' for i in range(1,9)} and all(x['status']=='Open' and not x['decision'] and not x['decided_by'] and not x['decision_date'] for x in clar))
q=external('ba/step-03/registers/validation_questions.csv')
check('Twenty source questions remain open',len(q)==20 and all(x['status']=='Open' for x in q))
for x in clar:
    check(x['clarification_id']+' links resolve',ids(x['specification_ids'])<=spec_ids and ids(x['assumption_ids'])<=sets['assumption_ids'] and ids(x['source_question_ids'])<={z['question_id'] for z in q} and ids(x['review_role_ids'])<=sets['review_role_ids'])
check('Delivery gate change is explicit in FC06','reference Delivered gate' in next(x for x in clar if x['clarification_id']=='FC06')['decision_needed'])
check('Booking gate difference is explicit in FC05','reference Booked gate' in next(x for x in clar if x['clarification_id']=='FC05')['decision_needed'])
crm=json.loads((ROOT/'bdm/step-03/data/crm_sample.json').read_text())
sample_fields=set().union(*(set(x) for entity in ['contacts','opportunities','activities','quotes','orders'] for x in crm[entity]))
check('Seven logical data groups',len(data)==7)
for x in data:
    check(x['data_group_id']+' existing field references resolve',ids(x['existing_sample_fields'])<=sample_fields)
    check(x['data_group_id']+' functional links resolve',bool(ids(x['specification_ids'])) and ids(x['specification_ids'])<=spec_ids)
snapshot=json.loads((STEP/'data/source_snapshot.json').read_text())
check('Thirty-three unique sources retained',len(sources)==33 and len({x['source_id'] for x in sources})==33 and len(snapshot['files'])==33)
for x in snapshot['files']:check('Frozen source '+x['source_id']+' unchanged',(ROOT/x['path']).is_file() and digest(ROOT/x['path'])==x['sha256'])
check('Source register and snapshot paths agree',{(x['source_id'],x['project_path']) for x in sources}=={(x['source_id'],x['path']) for x in snapshot['files']})
state=json.loads((STEP/'data/specification_status.json').read_text())
check('Status counts agree',state['specification_count']==13 and state['canonical_requirement_count']==14 and state['review_scenario_count']==16 and state['open_clarification_count']==8 and state['source_question_count']==20 and state['design_assumption_count']==7)
check('Approvals execution implementation and benefits remain unclaimed',state['approved_requirements']==state['approved_specifications']==state['acceptance_tests_executed']==0 and not state['implementation_completed'] and not state['measured_benefit'])
check('Budget and schedule unagreed',state['budget_status']==state['delivery_schedule_status']=='Not agreed')
check('Blank functional review template',len((STEP/'templates/functional_review.csv').read_text().splitlines())==1)
check('Sample metric basis retained',crm['expected_metrics']['unique_enquiries']==80 and crm['expected_metrics']['mature_enquiries']==60 and crm['expected_metrics']['recent_enquiries']==20 and crm['expected_metrics']['delivered_30d']==16 and crm['expected_metrics']['sample_contribution_30d']==920000)
with ZipFile(STEP/'Mahindra_Dealership_Functional_Requirements_Specification.docx') as z:
    xml=ET.fromstring(z.read('word/document.xml'))
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    text='\n'.join(''.join(p.itertext()) for p in xml.findall('.//w:p',ns))
    # Parse text nodes separately for stable phrase checks across Word runs.
    text=' '.join(x.text or '' for x in xml.findall('.//w:t',ns))
    check('Word contains all functional IDs',all(s in text for s in spec_ids))
    check('Word explains record identifiers early','OPP005 and OPP007 identify enquiry records' in text[:4500])
    check('Word preserves financial distinctions','not a vehicle selling price' in text and '₹57,500' in text and '₹3.60 crore' in text)
    check('Word contains unresolved delivery and booking gates','unresolved business rule change' in text and 'reference Booked entry rule' in text)
    check('Word has no conversational owner narrative',not any(x in text.lower() for x in ['project owner agreed','project owner requested','step number','moving on to step','decisions i have taken']))
    check('Word has no paragraph borders',not xml.findall('.//w:pBdr',ns))
result={'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','checks_passed':sum(x['pass'] for x in checks),'checks':checks,'summary':{'capabilities':13,'candidate_requirements':14,'draft_scenarios':16,'open_clarifications':8,'source_questions_open':20,'design_assumptions_open':7,'executed_acceptance_tests':0}}
(STEP/'validation').mkdir(exist_ok=True)
(STEP/'validation/functional_checks.json').write_text(json.dumps(result,indent=2)+'\n')
if result['status']!='PASS':raise SystemExit(json.dumps([x for x in checks if not x['pass']],indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))
