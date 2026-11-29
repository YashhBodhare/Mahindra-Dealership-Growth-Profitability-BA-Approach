"""Validate solution relationships and evidence status without executing business tests."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import csv,json,hashlib

STEP=Path(__file__).resolve().parents[1];ROOT=STEP.parents[1]
checks=[]
def check(name,ok):checks.append({'name':name,'pass':bool(ok)})
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def rows(p):return readcsv(STEP/p)
def src(p):return readcsv(ROOT/p)
def ids(x):return set(filter(None,x.split(';')))
sol=rows('registers/solution_mapping.csv');S={x['solution_id']:x for x in sol}
options=rows('registers/implementation_options.csv');deps=rows('registers/dependencies.csv');D={x['dependency_id']:x for x in deps}
coverage=rows('registers/system_coverage.csv');trace=rows('registers/requirements_traceability.csv');cases=rows('registers/worked_cases.csv')
srs=src('ba/system-requirements/registers/system_requirements.csv');R={x['system_requirement_id']:x for x in srs}
oldtrace=src('ba/system-requirements/registers/requirements_traceability.csv');reqids={x['requirement_id'] for x in oldtrace}
ver=src('ba/system-requirements/registers/verification_conditions.csv');V={x['verification_id']:x for x in ver}
fsids={x['specification_id'] for x in src('ba/functional-requirements/registers/functional_behaviors.csv')}
metricids={x['metric_id'] for x in src('ba/future-state/registers/measurement_plan.csv')}
sd={x['decision_id'] for x in src('ba/system-requirements/registers/system_decisions.csv')}
fc={x['clarification_id'] for x in src('ba/functional-requirements/registers/clarifications.csv')}
roles={x['stakeholder_id'] for x in src('ba/step-01/registers/stakeholder_register.csv')}
check('Eight unique proposed changes',len(sol)==8 and set(S)=={f'SOL{i:02d}' for i in range(1,9)})
for x in sol:
    sid=x['solution_id'];sysids=ids(x['system_requirement_ids'])
    check(sid+' system links resolve',bool(sysids) and sysids<=set(R))
    check(sid+' gaps and dependencies resolve',ids(x['gap_ids'])<={f'G{i:02d}' for i in range(1,6)} and bool(ids(x['dependency_ids'])) and ids(x['dependency_ids'])<=set(D))
    check(sid+' requirement functional measure and verification links resolve',bool(ids(x['candidate_requirement_ids'])) and ids(x['candidate_requirement_ids'])<=reqids and ids(x['functional_specification_ids'])<=fsids and ids(x['metric_ids'])<=metricids and ids(x['verification_ids'])<=set(V))
    check(sid+' functional links derive from system links',ids(x['functional_specification_ids'])==set.union(*(ids(R[z]['functional_specification_ids']) for z in sysids)))
    check(sid+' verification links derive from system coverage',ids(x['verification_ids'])=={z['verification_id'] for z in ver if z['system_requirement_id'] in sysids})
    check(sid+' has process change and observable result',bool(x['proposed_response'] and x['process_and_people_change'] and x['proposed_observable_result']))
    check(sid+' remains proposed and unapproved',x['status']=='Proposed for solution and feasibility review' and x['implementation_priority']=='Not agreed' and not x['approved_by'] and not x['approval_date'])
check('All five observed gap IDs represented',set.union(*(ids(x['gap_ids']) for x in sol))=={f'G{i:02d}' for i in range(1,6)})
check('Supporting controls do not assert a new observed gap',all(not S[z]['gap_ids'] and 'Supporting' in S[z]['evidence_basis'] for z in ['SOL01','SOL06','SOL08']))
check('All thirty system requirements covered',len(coverage)==30 and {x['system_requirement_id'] for x in coverage}==set(R))
for old in srs:
    row=next(x for x in coverage if x['system_requirement_id']==old['system_requirement_id'])
    check(old['system_requirement_id']+' source statement and metadata preserved',all(row[k]==v for k,v in old.items()))
    check(old['system_requirement_id']+' solution and verification links agree',ids(row['solution_ids'])=={x['solution_id'] for x in sol if old['system_requirement_id'] in ids(x['system_requirement_ids'])} and ids(row['verification_ids'])=={x['verification_id'] for x in ver if x['system_requirement_id']==old['system_requirement_id']})
    check(old['system_requirement_id']+' verification remains unexecuted',row['verification_execution_status']=='Not executed')
check('All fourteen canonical requirement rows retained',len(trace)==14 and {x['requirement_id'] for x in trace}==reqids)
for old in oldtrace:
    row=next(x for x in trace if x['requirement_id']==old['requirement_id'])
    check(old['requirement_id']+' prior trace fields unchanged',all(row[k]==v for k,v in old.items()))
    check(old['requirement_id']+' solution links agree',bool(ids(row['solution_ids'])) and ids(row['solution_ids'])=={x['solution_id'] for x in sol if ids(old['system_requirement_ids'])&ids(x['system_requirement_ids'])})
check('Four alternatives remain unassessed and unselected',len(options)==4 and {x['option_id'] for x in options}=={f'OPT{i:02d}' for i in range(1,5)} and all(x['selected']=='False' and x['fit_assessment']=='Not assessed' and x['cost_status']==x['effort_status']=='Not estimated' and not x['cost_inr'] and not x['selected_by'] and not x['selection_date'] for x in options))
for x in options:check(x['option_id']+' common scope and evidence requirement present',ids(x['solution_scope'])==set(S) and bool(x['conditional_fit'] and x['constraint_or_tradeoff'] and x['evidence_needed']))
check('Eight dependencies remain open',len(deps)==8 and set(D)=={f'DEP{i:02d}' for i in range(1,9)} and all(x['status']=='Open' and not x['resolved_by'] and not x['resolution_date'] and not x['resolution_evidence'] for x in deps))
for x in deps:check(x['dependency_id']+' source and reviewer links resolve',bool(x['closure_evidence_needed']) and ids(x['system_decision_ids'])<=sd and ids(x['functional_clarification_ids'])<=fc and ids(x['review_role_ids'])<=roles)
check('All six source decision topics remain represented',set.union(*(ids(x['system_decision_ids']) for x in deps))==sd)
check('Booked and A06 rule dependencies retained','reference promised-date gate' in D['DEP05']['closure_evidence_needed'] and 'A06' in D['DEP06']['closure_evidence_needed'])
crm=json.loads((ROOT/'bdm/step-03/data/crm_sample.json').read_text());opp={x['opportunity_id']:x for x in crm['opportunities']};orders={x['opportunity_id']:x for x in crm['orders']}
check('Four worked cases preserve source identities',len(cases)==4 and {x['opportunity_id'] for x in cases}=={'OPP007','OPP005','OPP004','OPP016'})
for x in cases:check(x['case_id']+' links and pending execution retained',x['opportunity_id'] in opp and ids(x['solution_ids'])<=set(S) and ids(x['verification_ids'])<=set(V) and x['execution_status']=='Not executed' and not x['actual_result'])
check('OPP007 source has missing task and expired quote',opp['OPP007']['next_action_id'] is None and next(x for x in crm['quotes'] if x['quote_id']==opp['OPP007']['current_quote_id'])['valid_until_ist']<crm['config']['as_of_ist'])
check('OPP005 source readiness is not handover',opp['OPP005']['finance_status']=='Approved' and opp['OPP005']['stock_status']=='Allocated' and orders['OPP005']['delivered_at_ist'] is None)
check('OPP004 source has separate pending dependencies',opp['OPP004']['finance_status']=='Documents pending' and opp['OPP004']['stock_status']=='Allocation pending' and orders['OPP004']['delivered_at_ist'] is None)
check('OPP016 source future task is retained',opp['OPP016']['stage']=='New' and bool(opp['OPP016']['next_action_id']))
diag=json.loads((ROOT/'bdm/step-04/data/diagnosis.json').read_text())['summary']
check('Gap and financial source baseline retained',[diag[k] for k in ['overdue_booking','unattempted_breached','missing_action','overdue_action','expired_open_quote']]==[5,4,7,12,5] and diag['priority_unique']==26 and diag['followup_unique']==19 and diag['sample_delivered_contribution_total_inr']==920000 and diag['sample_average_delivered_contribution_inr']==57500)
sources=rows('registers/source_register.csv');snapshot=json.loads((STEP/'data/source_snapshot.json').read_text())
check('Forty-seven source entries match frozen paths',len(sources)==47 and len(snapshot['files'])==47 and {(x['source_id'],x['project_path']) for x in sources}=={(x['source_id'],x['path']) for x in snapshot['files']})
for x in snapshot['files']:check('Frozen source '+x['source_id']+' unchanged',(ROOT/x['path']).is_file() and hashlib.sha256((ROOT/x['path']).read_bytes()).hexdigest()==x['sha256'])
state=json.loads((STEP/'data/solution_status.json').read_text())
check('State counts agree',state['proposed_solution_count']==8 and state['implementation_option_count']==4 and state['open_dependency_count']==8 and state['canonical_requirement_count']==14 and state['system_requirement_count']==30 and state['worked_case_count']==4)
check('Selection approval execution and benefit remain unclaimed',state['selected_implementation_option'] is None and state['approved_requirements']==state['approved_solutions']==state['acceptance_tests_executed']==0 and not state['implementation_completed'] and not state['measured_benefit'] and state['cost_status']=='Not estimated' and state['budget_status']==state['delivery_schedule_status']=='Not agreed')
check('Source verification statuses remain unexecuted',all(x['execution_status']=='Not executed' for x in ver))
check('Blank solution review template',len((STEP/'templates/solution_review.csv').read_text().splitlines())==1)
with ZipFile(STEP/'Mahindra_Dealership_Solution_Mapping_and_Evaluation.docx') as z:
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};xml=ET.fromstring(z.read('word/document.xml'));text=' '.join(x.text or '' for x in xml.findall('.//w:t',ns))
    check('Word explains record and mapping codes near the start','OPP005 and OPP007 are enquiry record IDs' in text[:5000] and 'SOL identifies a proposed change' in text[:5000])
    check('Word includes all changes options and dependencies',all(x in text for x in set(S)|set(D)|{x['option_id'] for x in options}))
    check('Word preserves cohort and financial distinctions',all(x in text for x in ['26.7%','20 enquiries','33 issue flags','26 distinct opportunities','₹3.60 crore','₹57,500','Vehicle selling price is different']))
    check('Word preserves unselected alternatives and open gates','no option is selected' in text.lower() and 'reference Booked gate requires a promised date' in text and 'A06' in text)
    check('Word has no owner conversation or lesson sequence',not any(x in text.lower() for x in ['project owner agreed','project owner requested','step number','moving on to step','decisions i have taken']))
    check('Word has no paragraph borders',not xml.findall('.//w:pBdr',ns))
result={'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','checks_passed':sum(x['pass'] for x in checks),'checks':checks,'summary':{'proposed_changes':8,'unselected_options':4,'open_dependencies':8,'source_requirements':14,'system_requirements_covered':30,'unexecuted_verification_conditions':30,'unexecuted_worked_cases':4}}
(STEP/'validation').mkdir(exist_ok=True);(STEP/'validation/solution_checks.json').write_text(json.dumps(result,indent=2)+'\n')
if result['status']!='PASS':raise SystemExit(json.dumps([x for x in checks if not x['pass']],indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))
