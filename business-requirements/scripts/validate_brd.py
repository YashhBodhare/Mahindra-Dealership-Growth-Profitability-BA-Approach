"""Check BRD evidence, requirements traceability and pending review status.

Standard library only. These are artifact checks, not executed UAT.
"""
from pathlib import Path
import csv,json,hashlib,re,zipfile
import xml.etree.ElementTree as ET
STEP=Path(__file__).resolve().parents[1];PROJECT=STEP.parents[1];CHECKS=[]
def check(name,ok):
 CHECKS.append({'name':name,'pass':bool(ok)})
 if not ok:raise AssertionError(name)
def csvread(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def rows(name):return csvread(STEP/'registers'/name)
def ids(value):return set(value.split(';')) if value else set()
reqs=rows('candidate_requirements.csv');R={r['requirement_id']:r for r in reqs};trace=rows('requirements_traceability.csv');T={r['requirement_id']:r for r in trace}
bc=rows('business_acceptance.csv');B={r['business_acceptance_id']:r for r in bc}
rules=rows('business_rules.csv');RULE={r['rule_id']:r for r in rules}
assumptions=rows('design_assumptions.csv');A={r['assumption_id']:r for r in assumptions}
metrics=rows('success_measures.csv');M={r['metric_id']:r for r in metrics}
sources=rows('source_register.csv');E={r['source_id']:r for r in sources}
stakeholders=csvread(PROJECT/'ba/step-01/registers/stakeholder_register.csv');ST={s['stakeholder_id']:s for s in stakeholders}
questions=csvread(PROJECT/'ba/step-03/registers/validation_questions.csv');Q={q['question_id']:q for q in questions}
AC={r['acceptance_id'] for r in csvread(PROJECT/'ba/step-03/registers/acceptance_examples.csv')}
F={r['future_process_id'] for r in csvread(PROJECT/'ba/future-state/registers/future_process.csv')}
P={r['process_id'] for r in csvread(PROJECT/'ba/step-02/registers/process_steps.csv')}
G={r['gap_id'] for r in csvread(PROJECT/'ba/step-03/registers/gap_analysis.csv')}
for copy,source in [('candidate_requirements.csv','ba/step-03/registers/candidate_requirements.csv'),('business_rules.csv','ba/step-03/registers/business_rules.csv'),('design_assumptions.csv','ba/future-state/registers/design_assumptions.csv')]:
 check(copy+' canonical bytes retained',(STEP/'registers'/copy).read_bytes()==(PROJECT/source).read_bytes())
check('Fourteen unique candidate requirements',len(reqs)==len(R)==14 and set(R)==set(T) and len(trace)==14)
types={kind:sum(r['type']==kind for r in reqs) for kind in ['Business requirement','Stakeholder requirement','Functional requirement','Nonfunctional requirement']}
check('Requirement classification retained',types=={'Business requirement':3,'Stakeholder requirement':3,'Functional requirement':7,'Nonfunctional requirement':1})
for rid,r in R.items():
 check(rid+' source status and implementation priority unapproved',r['status']=='Candidate awaiting business validation' and r['implementation_priority']=='Not agreed' and not r['approved_by'] and not r['approved_date'])
 t=T[rid]
 check(rid+' trace preserves canonical parents sources and gaps',t['parent_requirement_ids']==r['parent_requirement_ids'] and t['source_ids']==r['source_ids'] and t['gap_ids']==r['gap_ids'] and t['current_process_ids']==r['process_ids'])
 check(rid+' process evidence and review links resolve',ids(t['parent_requirement_ids'])<=set(R) and ids(t['source_ids'])<=set(E) and ids(t['gap_ids'])<=G and ids(t['current_process_ids'])<=P and ids(t['future_process_ids'])<=F and ids(t['review_role_ids'])<=set(ST) and ids(t['rule_ids'])<=set(RULE) and ids(t['draft_acceptance_example_ids'])<=AC and ids(t['metric_ids'])<=set(M))
 check(rid+' has proposed business acceptance coverage',bool(ids(t['business_acceptance_ids'])) and ids(t['business_acceptance_ids'])<=set(B) and all(rid in ids(B[b]['requirement_ids']) for b in ids(t['business_acceptance_ids'])))
 check(rid+' trace does not imply agreement',t['source_status']==r['status'] and t['implementation_priority']=='Not agreed' and t['brd_status']=='Proposed for business review' and not t['approved_by'] and not t['approval_date'])
check('Supporting controls are not invented observed defects',R['FR01']['gap_ids']==R['FR07']['gap_ids']=='')
check('Seven proposed business acceptance conditions',len(bc)==len(B)==7 and set(B)=={f'BC{i:02d}' for i in range(1,8)})
for bid,b in B.items():
 check(bid+' is unapproved and unexecuted',b['status']=='Proposed for business review' and b['execution_status']=='Not executed' and not b['approved_by'] and not b['approval_date'])
 check(bid+' links resolve',ids(b['requirement_ids'])<=set(R) and ids(b['metric_ids'])<=set(M) and ids(b['draft_acceptance_example_ids'])<=AC and ids(b['review_role_ids'])<=set(ST) and ids(b['assumption_ids'])<=set(A))
check('Eight rules preserve pending confirmation',len(rules)==8 and all(r['approval_status']=='Source-defined project rule; actual business confirmation pending' for r in rules))
check('Seven design assumptions remain open',len(A)==7 and all(a['status']=='Open; design assumption for review' and not a['confirmed_by'] and not a['confirmed_date'] for a in assumptions))
for a in assumptions:check(a['assumption_id']+' questions resolve',ids(a['open_question_ids'])<=set(Q))
check('Twenty existing questions remain open',len(Q)==20 and all(q['status']=='Open' and not q['answer_or_statement'] and not q['confirmed_by'] for q in questions))
old_metrics={r['metric_id']:r for r in csvread(PROJECT/'ba/future-state/registers/measurement_plan.csv')}
check('Six measures retain source baseline and definitions',len(M)==6 and all(all(row[k]==old_metrics[mid][k] for k in old_metrics[mid]) for mid,row in M.items()))
for mid,m in M.items():
 check(mid+' target and actual status retained',m['target']=='To be agreed' and m['post_change_actual']=='Not measured')
 check(mid+' business acceptance and owner links resolve',ids(m['business_acceptance_ids'])<=set(B) and ids(m['proposed_review_role_ids'])<=set(ST))
scope=rows('scope_boundaries.csv')
check('Eight scope boundaries remain proposed',len(scope)==8 and all(s['status']=='Proposed scope; business review pending' for s in scope))
for s in scope:check(s['scope_id']+' scope references resolve',ids(s['requirement_ids'])<=set(R) and ids(s['assumption_ids'])<=set(A))
risks=rows('risks_and_dependencies.csv')
check('Five risks await assessment',len(risks)==5 and all(r['assessment_status']=='Open; likelihood and impact assessment pending' for r in risks))
for risk in risks:check(risk['risk_id']+' references resolve',ids(risk['review_role_ids'])<=set(ST) and ids(risk['open_question_ids'])<=set(Q) and ids(risk['assumption_ids'])<=set(A))
check('Twenty eight source IDs are unique',len(sources)==len(E)==28)
for s in sources:check(s['source_id']+' path exists',(PROJECT/s['project_path']).is_file())
for s in json.loads((STEP/'data/source_snapshot.json').read_text())['files']:check(s['source_id']+' source hash unchanged',hashlib.sha256((PROJECT/s['path']).read_bytes()).hexdigest()==s['sha256'])
check('Review template contains no invented decisions',csvread(STEP/'templates/requirements_review.csv')==[])
status=json.loads((STEP/'data/brd_status.json').read_text())
check('Status preserves pending approval and delivery',status['status']=='Proposed for business review' and status['approved_requirements']==status['approved_implementation_priorities']==status['completed_live_interviews']==status['acceptance_tests_executed']==0 and not status['implementation_completed'] and not status['measured_benefit'] and status['budget_status']==status['delivery_schedule_status']=='Not agreed')
diag=json.loads((PROJECT/'bdm/step-04/data/diagnosis.json').read_text())['summary']
check('Source flag and contribution baseline unchanged',diag['priority_unique']==26 and diag['followup_unique']==19 and diag['sample_delivered_contribution_total_inr']==920000 and diag['sample_average_delivered_contribution_inr']==57500)
with zipfile.ZipFile(STEP/'Mahindra_Dealership_Business_Requirements_Document.docx') as z:
 ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};root=ET.fromstring(z.read('word/document.xml'));text=' '.join(root.itertext())
 for phrase in ['Problem statement','Business objectives','900','1,080','₹3.60 crore','33 issue flags','26 distinct opportunities','26.7%','20 enquiries','A06','reference Delivered entry rule','Not executed','Not agreed']:
  check('Word includes '+phrase,phrase.lower() in text.lower())
 for rid,r in R.items():check('Word includes canonical statement '+rid,r['candidate_statement'] in text)
 for bid in B:check('Word includes business acceptance '+bid,bid in text)
 check('Word excludes personal conversation and lesson numbering',not re.search(r'project owner|owner agreed|user requested|step\s+[1-4]\b',text,re.I))
 check('Word has no paragraph border residue',not root.findall('.//w:pBdr',ns))
summary={'candidate_requirements':14,'classification':types,'business_acceptance_conditions':7,'working_rules':8,'measures':6,'open_questions':20,'design_assumptions':7,'risk_items':5,'requirements_approved':0,'acceptance_tests_executed':0,'implementation_priority':'Not agreed','budget':'Not agreed','delivery_schedule':'Not agreed'}
(STEP/'validation/brd_checks.json').write_text(json.dumps({'status':'PASS','checks_passed':len(CHECKS),'summary':summary,'checks':CHECKS},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks_passed':len(CHECKS),'summary':summary},indent=2))
