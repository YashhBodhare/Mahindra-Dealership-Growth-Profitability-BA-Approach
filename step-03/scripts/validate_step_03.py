"""Check BA Step 3 provenance, discovery status and cross-document traceability.

These are document/data checks. They do not execute UAT or approve requirements.
Uses the Python standard library.
"""
from pathlib import Path
import csv,json,hashlib,zipfile,re
import xml.etree.ElementTree as ET
STEP=Path(__file__).resolve().parents[1];PROJECT=STEP.parents[1]
C=[]
def check(name,ok,detail=None):
 row={'name':name,'pass':bool(ok)}
 if detail is not None:row['detail']=detail
 C.append(row)
 if not ok:raise AssertionError(name+': '+str(detail))
def readcsv(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def rows(name):return readcsv(STEP/'registers'/name)
def ids(value):return set(value.split(';')) if value else set()
gaps=rows('gap_analysis.csv');reqs=rows('candidate_requirements.csv');rules=rows('business_rules.csv');acs=rows('acceptance_examples.csv');qs=rows('validation_questions.csv');sources=rows('source_register.csv');analysis=rows('analysis_requests.csv')
G={r['gap_id']:r for r in gaps};R={r['requirement_id']:r for r in reqs};A={r['acceptance_id']:r for r in acs};Q={r['question_id']:r for r in qs};S={r['source_id']:r for r in sources}
old_gaps={r['gap_id']:r for r in readcsv(PROJECT/'ba/step-02/registers/gaps_and_hypotheses.csv')};old_q={r['question_id']:r for r in readcsv(PROJECT/'ba/step-02/registers/validation_questions.csv')};P={r['process_id'] for r in readcsv(PROJECT/'ba/step-02/registers/process_steps.csv')}
diag=json.loads((PROJECT/'bdm/step-04/data/diagnosis.json').read_text());m=diag['summary']
expected={'G01':m['overdue_booking'],'G02':m['unattempted_breached'],'G03':m['missing_action'],'G04':m['overdue_action'],'G05':m['expired_open_quote']}
check('Gap IDs preserved',set(G)==set(old_gaps)==set(expected) and len(gaps)==5)
for gid,g in G.items():
 check(gid+' count matches Step 2 and source diagnosis',int(g['sample_cases'])==int(old_gaps[gid]['sample_cases'])==expected[gid])
 check(gid+' retains process trace',g['process_ids']==old_gaps[gid]['process_ids'] and ids(g['process_ids'])<=P)
 check(gid+' cause and loss remain unverified',g['cause_status']=='Unverified' and g['financial_loss_estimate']=='Not established' and g['business_validation']=='Pending')
 check(gid+' candidate and question links resolve',ids(g['candidate_requirement_ids'])<=set(R) and ids(g['open_question_ids'])<=set(Q) and ids(g['acceptance_example_ids'])<=set(A))
check('Overlapping flags remain distinct from customers',sum(int(r['sample_cases']) for r in gaps)==33 and m['priority_unique']==26 and m['followup_unique']==19)
check('Original contribution remains independent',m['sample_delivered_contribution_total_inr']==920000 and m['sample_average_delivered_contribution_inr']==57500)
check('Fourteen candidate requirements with unique IDs',len(reqs)==len(R)==14)
types={k:sum(r['type']==k for r in reqs) for k in ['Business requirement','Stakeholder requirement','Functional requirement','Nonfunctional requirement']}
check('Requirement classification is explicit',types=={'Business requirement':3,'Stakeholder requirement':3,'Functional requirement':7,'Nonfunctional requirement':1},types)
for rid,r in R.items():
 check(rid+' not approved',r['status']=='Candidate awaiting business validation' and r['approved_by']=='' and r['approved_date']=='' and r['implementation_priority']=='Not agreed')
 check(rid+' has rationale owner origin and discovery priority',all(r[k] for k in ['candidate_statement','rationale','proposed_owner','origin_class','priority_rationale']) and r['discovery_priority'] in ['High','Medium'])
 check(rid+' gap process source question and example links resolve',ids(r['gap_ids'])<=set(G) and ids(r['process_ids'])<=P and ids(r['source_ids'])<=set(S) and ids(r['open_question_ids'])<=set(Q) and ids(r['acceptance_example_ids'])<=set(A))
 check(rid+' parents resolve',ids(r.get('parent_requirement_ids',''))<=set(R) and rid not in ids(r.get('parent_requirement_ids','')))
# Parent links must not form a cycle or convert a functional need into its own justification.
def visit(rid,path):
 check('Acyclic requirement parent path '+'/'.join(path+[rid]),rid not in path)
 for parent in ids(R[rid].get('parent_requirement_ids','')):visit(parent,path+[rid])
for rid in R:visit(rid,[])
check('Supporting controls do not invent observed defects',all(R[rid]['gap_ids']=='' and 'control' in R[rid]['origin_class'].lower() for rid in ['FR01','FR07']))
check('Eight working rules are explicitly unapproved',len(rules)==8 and len({r['rule_id'] for r in rules})==8 and all(r['approval_status']=='Source-defined project rule; actual business confirmation pending' for r in rules))
for rule in rules:check(rule['rule_id']+' links resolve',ids(rule['candidate_requirement_ids'])<=set(R) and ids(rule['source_ids'])<=set(S) and ids(rule['open_question_ids'])<=set(Q))
check('Ten draft acceptance examples are unexecuted',len(acs)==len(A)==10 and all(a['status']=='Draft acceptance example' and a['execution_status']=='Not executed' and not a['reviewed_by'] and not a['review_date'] for a in acs))
for aid,a in A.items():check(aid+' contains observable conditions and valid links',all(a[k] for k in ['given','when','expected_result','evidence_basis']) and ids(a['candidate_requirement_ids'])<=set(R) and ids(a['source_ids'])<=set(S))
check('Twenty questions are unique and open',len(qs)==len(Q)==20 and set(Q)=={f'Q{i:02d}' for i in range(1,21)} and all(q['status']=='Open' and not q['answer_or_statement'] and not q['confirmed_by'] and not q['confirmation_date'] for q in qs))
for qid,old in old_q.items():check(qid+' original wording and evidence preserved',all(Q[qid][k]==old[k] for k in ['question','priority','proposed_owner','evidence_needed','step_02_focus']))
check('Detailed analysis work stays pending in Data Analysis',len(analysis)==5 and all(r['workstream_owner']=='Data Analyst with relevant business owners' and r['status']=='Requested analytical scope only; analysis not performed' for r in analysis))
check('DA04 is the detailed financial comparison request',next(r for r in analysis if r['analysis_request_id']=='DA04')['analysis_question']=='Comparable costs contribution and earnings')
for r in analysis:check(r['analysis_request_id']+' sources and questions resolve',ids(r['source_ids'])<=set(S) and ids(r['open_question_ids'])<=set(Q))
for r in sources:check(r['source_id']+' source path exists',(PROJECT/r['project_path']).is_file())
for r in json.loads((STEP/'data/source_snapshot.json').read_text())['files']:check('Input source unchanged '+r['path'],hashlib.sha256((PROJECT/r['path']).read_bytes()).hexdigest()==r['sha256'])
for template in ['stakeholder_findings.csv','requirement_review.csv']:check(template+' remains blank',len(readcsv(STEP/'templates'/template))==0)
model=json.loads((STEP/'data/discovery_model.json').read_text())
check('No invented interviews approvals or test results',model['completed_live_interviews']==0 and model['approved_requirement_count']==0 and model['acceptance_tests_executed']==0)
crm=json.loads((PROJECT/'bdm/step-03/data/crm_sample.json').read_text());ops={r['opportunity_id']:r for r in crm['opportunities']};orders={r['opportunity_id']:r for r in crm['orders']};quotes={r['quote_id']:r for r in crm['quotes']}
check('Worked cases retain original facts',ops['OPP005']['finance_status']=='Approved' and ops['OPP005']['stock_status']=='Allocated' and orders['OPP005']['delivered_at_ist'] is None and ops['OPP007']['next_action_id'] is None and quotes[ops['OPP007']['current_quote_id']]['valid_until_ist']=='2026-10-19T10:00:00')
with zipfile.ZipFile(STEP/'Mahindra_BA_Step_03_Gap_Analysis_and_Requirements_Discovery.docx') as z:
 ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};xml=ET.fromstring(z.read('word/document.xml'));text=' '.join(xml.itertext())
 for phrase in ['Problem statement','Business objective','Objective of the analysis','OPP and P','G01','FR03','NFR01','AC03','Data Analysis','26.7%','Campaign design and future-process design are outside the scope of this analysis','all 20 questions remain open','Not executed']:
  check('Word explains '+phrase,phrase.lower() in text.lower())
 all_visible_text=text+' '.join(ET.tostring(ET.fromstring(z.read(n)),encoding='unicode') for n in z.namelist() if n.startswith('word/footer') and n.endswith('.xml'))
 check('Report excludes conversation history and lesson numbering',not re.search(r'project owner|user requested|owner agreed|step\s+[1-4]\b',all_visible_text,re.I))
 check('Word has no paragraph border residue',not xml.findall('.//w:pBdr',ns))
 check('The BA document does not repeat detailed model-price rows',all(value not in text for value in ['₹9,99,900','₹17,78,834','₹25,94,000']))
summary={'sample_as_of_ist':crm['config']['as_of_ist'],'gaps':len(G),'issue_flags':33,'unique_affected_opportunities':26,'candidate_requirements':len(R),'requirement_types':types,'working_rules':len(rules),'draft_acceptance_examples':len(A),'acceptance_tests_executed':0,'open_questions':len(Q),'data_analysis_requests':len(analysis),'completed_live_interviews':0,'approved_requirements':0,'future_process_status':'Not designed; evidence and requirements review pending'}
(STEP/'validation/step_03_checks.json').write_text(json.dumps({'status':'PASS','checks_passed':len(C),'summary':summary,'checks':C},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks_passed':len(C),'summary':summary},indent=2))
