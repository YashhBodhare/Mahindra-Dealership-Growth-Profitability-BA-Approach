"""Reconcile the BA Step 2 pack to its source records using the standard library."""
from pathlib import Path
from datetime import datetime,timedelta
import csv,json,re,hashlib,zipfile
import xml.etree.ElementTree as ET
STEP=Path(__file__).resolve().parents[1];PROJECT=STEP.parents[1]
checks=[]
def check(name,ok,detail=None):
 item={'name':name,'pass':bool(ok)}
 if detail is not None:item['detail']=detail
 checks.append(item)
 if not ok:raise AssertionError(name+': '+str(detail))
def csvread(rel):
 with (STEP/rel).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def dt(s):return datetime.fromisoformat(s) if s else None
crm=json.loads((PROJECT/'bdm/step-03/data/crm_sample.json').read_text())
ctx=json.loads((PROJECT/'data/shared_business_context.json').read_text());cutoff=dt(crm['config']['as_of_ist'])
contacts={x['customer_id']:x for x in crm['contacts']};acts={x['activity_id']:x for x in crm['activities']};quotes={x['quote_id']:x for x in crm['quotes']};orders={x['opportunity_id']:x for x in crm['orders']}
flags={k:set() for k in ['late_booking','no_first_attempt','missing_action','overdue_action','expired_quote']}
def staffed_minutes(start,end):
 day=start.replace(hour=0,minute=0,second=0);total=0
 while day<=end:
  if day.weekday()!=6:
   a=max(start,day.replace(hour=10));b=min(end,day.replace(hour=19));total+=max(0,(b-a).total_seconds()/60)
  day+=timedelta(days=1)
 return total
mature=[];delivered=[];contribution=0
for o in crm['opportunities']:
 oid=o['opportunity_id'];c=contacts[o['customer_id']];a=acts.get(o['next_action_id']);q=quotes.get(o['current_quote_id']);order=orders.get(oid)
 first=[x for x in crm['activities'] if x['opportunity_id']==oid and x['type']=='First attempt']
 open_=o['stage'] not in ['Delivered','Lost'] and c['enquiry_contact_permission']=='Allowed' and c['do_not_contact']=='No'
 if open_:
  if not first and staffed_minutes(dt(o['created_at_ist']),cutoff)>30:flags['no_first_attempt'].add(oid)
  if a is None or a['status']!='Open' or not a['scheduled_at_ist']:flags['missing_action'].add(oid)
  elif dt(a['scheduled_at_ist'])<cutoff:flags['overdue_action'].add(oid)
  if o['stage']=='Quote sent' and q and dt(q['valid_until_ist'])<cutoff:flags['expired_quote'].add(oid)
  if o['stage']=='Booked' and order and order['status']=='Booked' and dt(order['promised_delivery_at_ist'])<cutoff:flags['late_booking'].add(oid)
 created=dt(o['created_at_ist'])
 if cutoff>=created+timedelta(days=30):
  mature.append(oid)
  if order and order['status']=='Delivered' and created<=dt(order['delivered_at_ist'])<=created+timedelta(days=30):
   delivered.append(oid);contribution+=order['net_vehicle_realization_inr']-order['dealer_acquisition_cost_inr']+order['recognized_incentives_inr']+order['ancillary_net_income_inr']-order['variable_selling_delivery_cost_inr']
expected={'late_booking':5,'no_first_attempt':4,'missing_action':7,'overdue_action':12,'expired_quote':5}
for k,v in expected.items():check('Reproduced '+k,len(flags[k])==v,len(flags[k]))
check('Follow-up union is 19',len(flags['missing_action']|flags['overdue_action'])==19)
check('All issue flags union is 26',len(set().union(*flags.values()))==26)
check('33 overlapping flags are not 33 opportunities',sum(len(x) for x in flags.values())==33)
check('Original sample cohort is preserved',len(crm['opportunities'])==80 and len(mature)==60 and len(delivered)==16)
check('Original sample contribution is preserved',contribution==920000 and contribution/len(delivered)==57500)
process=csvread('registers/process_steps.csv');sources=csvread('registers/source_register.csv');qs=csvread('registers/validation_questions.csv')
process_ids={x['process_id'] for x in process};source_ids={x['source_id'] for x in sources};question_ids={x['question_id'] for x in qs}
check('Eleven process steps have unique IDs',len(process)==len(process_ids)==11)
check('Twelve Step 1 questions retained and open',question_ids=={f'Q{x:02d}' for x in range(1,13)} and all(x['status']=='Open' and not x['answer_or_statement'] and not x['confirmed_by'] and not x['confirmation_date'] for x in qs))
for row in sources:check(row['source_id']+' source path exists',(PROJECT/row['project_path']).is_file())
for row in process:
 check(row['process_id']+' traceable sources and questions',set(row['source_ids'].split(';'))<=source_ids and set(row['step_01_question_ids'].split(';'))<=question_ids)
 check(row['process_id']+' live validation remains pending',row['validation_status']=='Reference model awaiting stakeholder confirmation')
for row in csvread('registers/handoffs.csv'):check(row['handoff_id']+' links valid process steps',set(row['process_ids'].split(';'))<=process_ids)
for row in csvread('registers/gaps_and_hypotheses.csv'):check(row['gap_id']+' is a hypothesis rather than a confirmed cause',row['cause_status']=='Unverified hypothesis' and row['financial_loss_estimate']=='Not established')
reviews=csvread('registers/review_status.csv')
check('Five review sessions planned without fabricated dates or decisions',len(reviews)==5 and all(x['status']=='Planned only' and not x['scheduled_date'] and not x['completed_date'] and not x['decision'] and not x['confirmed_by'] for x in reviews))
check('Review decision template is empty',len(csvread('templates/review_decisions.csv'))==0)
walk=json.loads((STEP/'data/case_walkthroughs.json').read_text());byid={x['opportunity_id']:x for x in walk['cases']}
check('Four joined worked cases',set(byid)=={'OPP004','OPP005','OPP007','OPP016'})
for oid,row in byid.items():
 src=next(x for x in crm['opportunities'] if x['opportunity_id']==oid)
 for k in ['stage','finance_status','stock_status','current_quote_id','next_action_id']:check(oid+' '+k+' matches original',row[k]==src[k])
check('OPP005 needs handover rather than an assumed stock problem',byid['OPP005']['finance_status']=='Approved' and byid['OPP005']['stock_status']=='Allocated' and byid['OPP005']['actual_delivery_at_ist'] is None)
check('OPP007 retains both expired terms and missing task',dt(byid['OPP007']['quote_valid_until_ist'])<cutoff and byid['OPP007']['next_action_id'] is None)
check('OPP016 has no first attempt despite a future task',byid['OPP016']['first_attempt_at_ist'] is None and dt(byid['OPP016']['next_action_due_ist'])>cutoff)
model=json.loads((STEP/'data/process_model.json').read_text());draw=ET.parse(STEP/'diagrams/Mahindra_BA_Step_02_Process_Maps.drawio')
check('Two editable diagram pages',len(draw.getroot().findall('diagram'))==len(model['maps'])==2)
covered=set()
for m in model['maps']:
 ids={n['id'] for n in m['nodes']};check(m['id']+' node IDs unique',len(ids)==len(m['nodes']))
 check(m['id']+' connector references resolve',all(e['from'] in ids and e['to'] in ids for e in m['edges']))
 for n in m['nodes']:covered.update(n['process_ids'].split(';'))
 check(m['id']+' source register links resolve',set(m['source_ids'])<=source_ids)
 diagram=next(x for x in draw.getroot().findall('diagram') if x.get('id')==m['id'])
 cells=diagram.findall('.//mxCell');vertices={x.get('id') for x in cells if x.get('vertex')=='1'}
 check(m['id']+' editable nodes match source model',vertices==ids)
 check(m['id']+' editable connector targets resolve',all(x.get('source') in vertices and x.get('target') in vertices for x in cells if x.get('edge')=='1'))
 ET.parse(STEP/f'diagrams/{m["id"]}.svg')
 check(m['id']+' vector diagram and Word figure exist',(STEP/f'diagrams/{m["id"]}.png').is_file())
check('All eleven process steps appear on the diagrams',covered==process_ids)
snapshot=json.loads((STEP/'data/source_snapshot.json').read_text())
for item in snapshot['files']:
    check('Source snapshot unchanged '+item['path'],hashlib.sha256((PROJECT/item['path']).read_bytes()).hexdigest()==item['sha256'])
# The Word content must retain the core context and cases, with real car price separate from earnings.
with zipfile.ZipFile(STEP/'Mahindra_BA_Step_02_Current_State_Process_Analysis.docx') as z:
 text=' '.join(ET.fromstring(z.read('word/document.xml')).itertext())
 for term in ['Problem statement','Business objective','Objective of this BA step','OPP005','OPP007','OPP016','₹9,99,900','₹65,000','3.60','₹57,500','16 ÷ 60 = 26.7%','staff confirmation','No stakeholder sign-off']:
  check('Word content includes '+term,term.lower() in text.lower())
 # No paragraph border under the title.
 ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
 check('No title or paragraph border residue',not ET.fromstring(z.read('word/document.xml')).findall('.//w:pBdr',ns))
summary={'as_of_ist':crm['config']['as_of_ist'],'sample_enquiries':80,'mature_enquiries':60,'delivered_in_window':16,'delivered_conversion':16/60,'sample_contribution_inr':contribution,'sample_mean_inr':57500,'flag_counts':{k:len(v) for k,v in flags.items()},'distinct_affected_opportunities':26,'issue_flags':33,'process_steps':len(process),'handoffs':len(csvread('registers/handoffs.csv')),'planned_review_sessions':len(reviews),'completed_live_review_sessions':0,'current_process_business_signoff':'Pending'}
(STEP/'validation/step_02_checks.json').write_text(json.dumps({'status':'PASS','checks_passed':len(checks),'summary':summary,'checks':checks},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks_passed':len(checks),'summary':summary},indent=2))
