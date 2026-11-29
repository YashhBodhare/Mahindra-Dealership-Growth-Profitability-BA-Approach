"""Validate proposed-process traceability, source preservation and diagram structure.

Uses the standard library. These checks are artifact checks, not executed UAT.
"""
from pathlib import Path
import csv,json,hashlib,re,zipfile
import xml.etree.ElementTree as ET
STEP=Path(__file__).resolve().parents[1];PROJECT=STEP.parents[1]
CHECKS=[]
def check(name,passed):
 CHECKS.append({'name':name,'pass':bool(passed)})
 if not passed:raise AssertionError(name)
def readcsv(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def rows(name):return readcsv(STEP/'registers'/name)
def ids(value):return set(value.split(';')) if value else set()
process=rows('future_process.csv');F={r['future_process_id']:r for r in process}
reqs=readcsv(PROJECT/'ba/step-03/registers/candidate_requirements.csv');R={r['requirement_id']:r for r in reqs}
qs=readcsv(PROJECT/'ba/step-03/registers/validation_questions.csv');Q={r['question_id']:r for r in qs}
acs=readcsv(PROJECT/'ba/step-03/registers/acceptance_examples.csv');AC={r['acceptance_id']:r for r in acs}
P={r['process_id'] for r in readcsv(PROJECT/'ba/step-02/registers/process_steps.csv')}
assumptions=rows('design_assumptions.csv');A={r['assumption_id']:r for r in assumptions}
sources=rows('source_register.csv');E={r['source_id']:r for r in sources}
check('Thirteen unique proposed activities',len(process)==len(F)==13 and set(F)=={f'F{i:02d}' for i in range(1,14)})
check('Fourteen source requirements remain candidates',len(R)==14 and all(r['status']=='Candidate awaiting business validation' and not r['approved_by'] and not r['approved_date'] and r['implementation_priority']=='Not agreed' for r in reqs))
for fid,p in F.items():
 check(fid+' has role trigger action evidence and proposed status',all(p[k] for k in ['proposed_actor','trigger','proposed_action','completion_evidence']) and p['status']=='Proposed for business review')
 check(fid+' links to valid source activities needs and assumptions',ids(p['current_process_ids'])<=P and ids(p['candidate_requirement_ids'])<=set(R) and ids(p['assumption_ids'])<=set(A))
check('Seven design assumptions remain open',len(A)==7 and all(r['status']=='Open; design assumption for review' and not r['confirmed_by'] and not r['confirmed_date'] for r in assumptions))
for aid,a in A.items():check(aid+' retains open-question links',bool(a['confirmation_needed']) and ids(a['open_question_ids'])<=set(Q))
check('All twenty source questions remain open',len(Q)==20 and all(q['status']=='Open' and not q['answer_or_statement'] and not q['confirmed_by'] for q in qs))
coverage=rows('requirements_coverage.csv')
check('Coverage maps every candidate once without approval',len(coverage)==14 and {r['requirement_id'] for r in coverage}==set(R) and all(r['source_requirement_status']=='Candidate awaiting business validation' and r['implementation_priority']=='Not agreed' for r in coverage))
for r in coverage:
 check(r['requirement_id']+' proposed activities and acceptance links resolve',bool(ids(r['future_process_ids'])) and ids(r['future_process_ids'])<=set(F) and ids(r['acceptance_example_ids'])<=set(AC))
controls=rows('gap_to_control.csv');expected={'G01':5,'G02':4,'G03':7,'G04':12,'G05':5}
check('Gap identities and counts preserved',len(controls)==5 and {r['gap_id']:int(r['source_case_count']) for r in controls}==expected)
diag=json.loads((PROJECT/'bdm/step-04/data/diagnosis.json').read_text())['summary']
check('Overlapping flags do not inflate distinct opportunities',sum(expected.values())==33 and diag['priority_unique']==26 and diag['followup_unique']==19)
for r in controls:check(r['control_id']+' links resolve',ids(r['future_process_ids'])<=set(F) and ids(r['candidate_requirement_ids'])<=set(R) and ids(r['acceptance_example_ids'])<=set(AC) and ids(r['assumption_ids'])<=set(A))
decisions=rows('exception_decisions.csv')
check('Nine unique proposed decision conditions',len(decisions)==len({r['decision_rule_id'] for r in decisions})==9 and all(r['status']=='Proposed rule; business confirmation pending' for r in decisions))
for r in decisions:check(r['decision_rule_id']+' trace resolves',ids(r['future_process_ids'])<=set(F) and ids(r['candidate_requirement_ids'])<=set(R) and ids(r['assumption_ids'])<=set(A))
for name in ['ownership_and_handoffs.csv','data_and_control_requirements.csv']:
 for r in rows(name):
  check(name+' process trace resolves '+str(list(r.values())[0]),ids(r['future_process_ids'])<=set(F))
  if 'candidate_requirement_ids' in r:check(name+' requirement trace resolves '+r['record_group'],ids(r['candidate_requirement_ids'])<=set(R))
  if 'assumption_ids' in r:check(name+' assumptions resolve '+r['role'],ids(r['assumption_ids'])<=set(A))
metrics=rows('measurement_plan.csv')
check('Six measures have no invented target or actual',len(metrics)==6 and all(r['target']=='To be agreed' and r['post_change_actual']=='Not measured' for r in metrics))
for r in metrics:check(r['metric_id']+' measure links resolve',ids(r['future_process_ids'])<=set(F) and ids(r['candidate_requirement_ids'])<=set(R))
check('Cohort and contribution baseline unchanged',diag['sample_delivered_contribution_total_inr']==920000 and diag['sample_average_delivered_contribution_inr']==57500 and '16 / 60 = 26.7%' in metrics[4]['source_baseline'])
check('Twenty one source references resolve',len(sources)==len(E)==21 and all((PROJECT/e['project_path']).is_file() for e in sources))
for entry in json.loads((STEP/'data/source_snapshot.json').read_text())['files']:
 check('Source hash unchanged '+entry['source_id'],hashlib.sha256((PROJECT/entry['path']).read_bytes()).hexdigest()==entry['sha256'])
model=json.loads((STEP/'data/process_model.json').read_text())
check('Two proposed activity and decision maps',len(model['maps'])==2 and model['status']=='Proposed for business review')
for m in model['maps']:
 nodes={n['id']:n for n in m['nodes']};edges=m['edges'];cellids=[n['id'] for n in m['nodes']]+[e['id'] for e in edges]
 check(m['id']+' cell IDs are unique',len(cellids)==len(set(cellids)))
 for n in nodes.values():
  check(m['id']+' '+n['id']+' geometry and process trace',n['x']>=0 and n['y']>=0 and n['x']+n['w']<=m['width'] and n['y']+n['h']<=m['height'] and ids(n['future_process_ids'])<=set(F))
 for e in edges:
  check(m['id']+' '+e['id']+' valid endpoints and geometry',e['from'] in nodes and e['to'] in nodes and len(e['points'])>=2 and all(0<=x<=m['width'] and 0<=y<=m['height'] for x,y in e['points']) and e['points'][-1]!=e['points'][-2])
 visited={m['nodes'][0]['id']}
 while True:
  new=visited|{e['to'] for e in edges if e['from'] in visited}
  if new==visited:break
  visited=new
 check(m['id']+' every node is reachable from the start',visited==set(nodes))
 for ext in ['svg','png']:check(m['id']+' '+ext+' exists',(STEP/'diagrams'/f"{m['id']}.{ext}").is_file())
tree=ET.parse(STEP/'diagrams/Mahindra_Dealership_Future_State_Process_Maps.drawio')
check('Editable map contains both diagrams',len(tree.getroot().findall('diagram'))==2)
for diagram,m in zip(tree.getroot().findall('diagram'),model['maps']):
 cells=diagram.findall('.//mxCell');check(m['id']+' editable IDs match geometry',len({c.get('id') for c in cells})==len(cells) and {c.get('id') for c in cells if c.get('vertex')=='1'}=={n['id'] for n in m['nodes']} and {c.get('id') for c in cells if c.get('edge')=='1'}=={e['id'] for e in m['edges']})
cases=json.loads((STEP/'data/case_walkthroughs.json').read_text());status=json.loads((STEP/'data/design_status.json').read_text())
check('Walkthroughs are proposed and source records not edited',cases['source_records_modified'] is False and len(cases['cases'])==4 and all(c['status']=='Illustrative design walkthrough; not executed' for c in cases['cases']))
check('No fabricated agreement implementation or results',status['requirements_approved']==status['live_interviews_completed']==status['acceptance_tests_executed']==0 and not status['implementation_completed'] and not status['benefit_measured'])
check('Blank review template remains blank',readcsv(STEP/'templates/process_review.csv')==[])
with zipfile.ZipFile(STEP/'Mahindra_Dealership_Future_State_Process_Design.docx') as z:
 ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};xml=ET.fromstring(z.read('word/document.xml'));text=' '.join(xml.itertext())
 for phrase in ['Problem statement','Business objective','OPP007','F01','A06','26.7%','33 issue flags','26 distinct opportunities','reference stage rules combine','proposed control change','Not executed']:
  check('Word retains '+phrase,phrase.lower() in text.lower())
 check('Report excludes personal conversation and lesson numbering',not re.search(r'project owner|owner agreed|user requested|step\s+[1-4]\b',text,re.I))
 check('Word contains two figures',sum(1 for _ in xml.iter('{http://schemas.openxmlformats.org/drawingml/2006/picture}pic'))==2)
 check('Word has no paragraph borders',not xml.findall('.//w:pBdr',ns))
check('A06 identifies the reference-gate change','reference Delivered entry rule' in A['A06']['confirmation_needed'])
summary={'future_activities':13,'gap_controls':5,'candidate_requirements_mapped':14,'open_source_questions':20,'design_assumptions':7,'exception_decisions':9,'measures':6,'editable_maps':2,'acceptance_tests_executed':0,'implementation_completed':False,'measured_benefit':False}
(STEP/'validation/future_state_checks.json').write_text(json.dumps({'status':'PASS','checks_passed':len(CHECKS),'summary':summary,'checks':CHECKS},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks_passed':len(CHECKS),'summary':summary},indent=2))
