"""Build the BA Step 2 review pack from the preserved project sources.

Requires python-docx and PyMuPDF for Word output and diagram rasterization.
Creates reference process models and review registers; never records a live
interview, approval, CRM deployment or measured improvement.
"""
from pathlib import Path
from datetime import datetime
import csv,json,hashlib,html,re,zipfile
import xml.etree.ElementTree as ET
import fitz
from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
STEP=Path(__file__).resolve().parents[1]
PROJECT=STEP.parents[1]
NAME='Mahindra_BA_Step_02_Current_State_Process_Analysis'
for directory in ['data','docs','diagrams','registers','templates','validation']:(STEP/directory).mkdir(exist_ok=True)
D=json.loads((PROJECT/'data/shared_business_context.json').read_text())
CRM=json.loads((PROJECT/'bdm/step-03/data/crm_sample.json').read_text())
DIAG=json.loads((PROJECT/'bdm/step-04/data/diagnosis.json').read_text())
ASOF=datetime.fromisoformat(CRM['config']['as_of_ist'])
def readcsv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def csvwrite(name,rows,headers=None):
 h=headers or list(rows[0])
 with (STEP/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=h);w.writeheader();w.writerows(rows)
def put(name,text): (STEP/name).write_text(text.rstrip()+'\n',encoding='utf-8')
def inr(n):
 s=str(int(n));head=s[:-3];g=[]
 while head:g.insert(0,head[-2:]);head=head[:-2]
 return '₹'+','.join(g+[s[-3:]])
SOURCE_ROWS=[
 ['E01','Shared business context','data/shared_business_context.json','Public price inputs and illustrative group earnings; original sample kept separate','Project scenario and calculation source'],
 ['E02','BA Step 1 initiation and scope','ba/step-01/docs/initiation_and_scope.md','Proposed XUV 3XO pilot boundary and current-process next action','Preparation complete; business agreement pending'],
 ['E03','BDM reference stage rules','bdm/step-03/data/stages.csv','Stage names and proposed evidence gates','Proposed operating design; actual practice unconfirmed'],
 ['E04','BDM operating playbook','bdm/step-03/docs/bdm_operating_playbook.md','Reference sequence, ownership, follow-up and exception rules','Proposed operating design; actual practice unconfirmed'],
 ['E05','Original operational records','bdm/step-03/data/crm_sample.json','Linked customers opportunities activities quotes and orders','SYNTHETIC_OPERATIONS; source record facts only'],
 ['E06','BDM diagnosis','bdm/step-04/data/diagnosis.json','Overlapping case flags and selected case IDs','Derived from the same synthetic records'],
 ['E07','Sales metric contract','bdm/step-03/docs/metric_definitions.md','Enquiry cohorts, staffed time and delivered contribution','Proposed definitions applied to the sample'],
 ['E08','BDM role handoff','bdm/step-04/docs/role_handoff.md','Business behavior and acceptance examples to validate','Prepared handoff; not approved system requirements'],
 ['E09','Step 1 open questions','ba/step-01/registers/open_questions.csv','Q01 to Q12 remain the question baseline','Open; named role owners need confirmation'],
 ['E10','Official price register','data/official_price_register.csv','Named manufacturer ex-showroom prices checked 2026-11-28','Public reference; local on-road quotes uncollected'],
 ['E11','Step 1 stakeholder register','ba/step-01/registers/stakeholder_register.csv','ST01 to ST10 roles and evidence responsibilities','Proposed roles; author Yash Bodhare confirmed'],
]
source_headers=['source_id','source_name','project_path','use_in_step_02','evidence_status']
sources=[dict(zip(source_headers,r)) for r in SOURCE_ROWS]
csvwrite('registers/source_register.csv',sources)
STEPS=[
 ['P01','Capture the purchase enquiry','Sales consultant','New enquiry','Customer identity source permission and purchase intent','Create or match customer and opportunity; retain the original enquiry timestamp','Customer and OPP IDs linked to one accountable owner','New','Repeat enquiry; unclear permission; unavailable owner','E03;E04;E05','Q01;Q02;Q10'],
 ['P02','Attempt contact and record the response','Sales consultant','Contactable assigned enquiry','Enquiry time owner and permitted contact channel','Log the first attempt separately from a two-way conversation','Attempt outcome and conversation evidence; a future task is separate','New or Contacted','No answer; restricted follow-up; response target exceeded','E03;E04;E05;E07','Q03;Q04;Q10'],
 ['P03','Confirm needs and purchase timing','Sales consultant and customer','Two-way conversation','Budget usage configuration needs and purchase horizon','Record qualification and decide whether to progress nurture or close','Qualified intent or a recorded later-timing or loss outcome','Qualified or Nurture or Lost','Customer timing changes; budget or vehicle fit unresolved','E03;E04;E05','Q01;Q04'],
 ['P04','Arrange the test drive and record feedback','Sales consultant and test-drive coordinator','Relevant qualified intent','Requested configuration appointment and owner','Record appointment attendance and feedback as distinct events','Booked appointment and actual attended or no-show outcome','Test drive booked or Test drive completed','Cancellation or no-show; whether a drive is mandatory is unconfirmed','E03;E04;E05','Q04'],
 ['P05','Issue and maintain quotation terms','Sales consultant','Customer ready to consider a priced offer','Exact variant components validity and customer registration location','Issue a dated itemized offer and retain its current quote ID','Current dated quote linked to the opportunity','Quote sent','Expired terms; a task or unchanged customer intent does not renew the quote','E03;E04;E05','Q07;Q08'],
 ['P06','Record the customer decision','Customer with sales consultant','Quote reviewed','Current offer buying plans and reasons','Record proceed later timing or decline; keep one purchase intent','Booking decision or next contact date or loss reason','Quote sent or Nurture or Lost','No response; later timing; competitor offer not matched','E03;E04;E05','Q04;Q07'],
 ['P07','Create the booking and delivery commitment','Sales consultant','Customer books','Accepted quote booking record and promised delivery date','Link order to opportunity and quotation; retain promise and cancellation history','Booked order with linked evidence; still an open opportunity','Booked','Cancellation; unconfirmed delivery promise','E03;E04;E05','Q05;Q06'],
 ['P08','Confirm finance or payment readiness','Finance coordinator with sales','Booking needs funding review','Finance documents approval or applicable payment evidence','Verify required funding steps and record the actual dependency','Finance status with supporting evidence and responsible owner','Booked','Documents pending; financing may begin before booking','E03;E04;E05','Q06;Q08'],
 ['P09','Confirm vehicle allocation and readiness','Inventory and delivery coordinator','Requested configuration and booking','Stock and allocation records plus preparation status','Confirm the vehicle and remaining preparation or documentation','Allocation and readiness evidence; no automatic delivery outcome','Booked','Allocation pending; readiness recorded but handover unconfirmed','E03;E04;E05','Q05;Q06'],
 ['P10','Complete and confirm actual handover','Inventory and delivery coordinator with customer','Required delivery dependencies resolved','Order vehicle readiness customer availability and handover evidence','Confirm the actual handover date and reconcile any stale status','Actual delivery evidence or a specific unresolved blocker','Booked until handover is confirmed','Ready booking still open; stale status; another dependency','E03;E04;E05;E08','Q05;Q06'],
 ['P11','Reconcile the delivered record and economics','Sales consultant and finance controller','Actual handover confirmed','Delivery date realization acquisition cost incentives net ancillary income and variable costs','Record Delivered from handover evidence and reconcile contribution on a consistent basis','Delivered record and complete contribution or an explicit missing-economics issue','Delivered','Incomplete costs; cancellations or reversals; physical delivery and finance completeness are separate checks','E03;E04;E05;E07;E08','Q05;Q08;Q12'],
]
headers=['process_id','activity','proposed_actor','trigger','inputs','reference_action','output_or_evidence','related_stage','exception_to_validate','source_ids','step_01_question_ids']
process=[dict(zip(headers,r),validation_status='Reference model awaiting stakeholder confirmation') for r in STEPS]
csvwrite('registers/process_steps.csv',process)
HANDOFFS=[
 ['H01','Customer or enquiry channel','Sales consultant','Enquiry received','Customer ID opportunity ID original timestamp source and contact permission','One purchase intent is traceable and assigned','P01','E04;E05','Q01;Q02;Q10'],
 ['H02','Sales manager','Sales consultant','Owner assigned or reassigned','Opportunity ID assigned owner availability and due action','Accountability transfers without losing history','P01;P02','E04;E08','Q04'],
 ['H03','Sales consultant','Test-drive coordinator','Appointment agreed','Opportunity ID exact configuration owner appointment and attendance outcome','Scheduled and attended events remain distinct','P04','E03;E04;E05','Q04'],
 ['H04','Sales consultant','Finance coordinator','Funding check needed','Opportunity ID order ID customer requirements and pending documents','Finance dependency is evidenced and owned','P07;P08','E04;E05','Q06'],
 ['H05','Sales consultant','Inventory and delivery coordinator','Vehicle allocation needed','Opportunity ID order ID exact configuration promise and allocation','Delivery promise can be checked against actual readiness','P07;P09','E04;E05','Q05;Q06'],
 ['H06','Finance and inventory coordinators','Sales consultant','Dependency status changes','Order ID status evidence blocker and feasible next date','Customer commitment and next action reflect the current position','P08;P09;P10','E04;E05;E08','Q04;Q05;Q06'],
 ['H07','Inventory and delivery coordinator','Sales consultant and finance controller','Actual handover confirmed','Order ID actual date handover document and financial links','Delivered status and contribution reconcile to their separate evidence','P10;P11','E03;E05;E07','Q05;Q08;Q12'],
 ['H08','Customer with sales consultant','Sales manager and finance controller','Booking cancelled','Opportunity ID order ID cancellation date reason and reversal evidence','Order cancellation is retained; the opportunity closes with its reason','P06;P07;P11','E03;E04;E05','Q05;Q08'],
]
h=['handoff_id','from_role','to_role','trigger','information_to_transfer','completion_to_validate','process_ids','source_ids','step_01_question_ids']
csvwrite('registers/handoffs.csv',[dict(zip(h,r),status='Proposed handoff to validate') for r in HANDOFFS])
REQUESTS=[
 ['ER01','Sales plan and delivered-sales register','Dealer sponsor and data analyst','Outlet model period actual delivery date and target basis','Q01;Q09;Q11','Separate genuine sales gap from scenario assumptions','E01;E02'],
 ['ER02','CRM configuration and enquiry export','CRM administrator','Stable keys timestamps stage history owner and source fields','Q02;Q04;Q10','Confirm actual system and purchase-intent deduplication','E05;E08'],
 ['ER03','Staff roster routing and calendar','Sales manager','Opening hours holidays owner absence cover and routing history','Q03;Q04','Validate response timing and ownership','E04;E07'],
 ['ER04','Customer activities and tasks','Sales consultants and sales manager','First attempt conversation designated task due date completion and outcome','Q03;Q04','Check whether a record gap reflects actual contact or missed work','E04;E05'],
 ['ER05','Quote versions and local written offers','Sales manager and finance controller','Exact variant amounts validity approval evidence and current version','Q07;Q08','Check expired terms and fair quote comparison','E04;E05;E10'],
 ['ER06','Bookings cancellations and invoices','Sales manager and delivery coordinator','Linked quote order promise cancellation actual handover and evidence','Q05;Q06','Reconcile booked versus delivered status','E05;E08'],
 ['ER07','Funding and allocation timelines','Finance coordinator and inventory coordinator','Documents approval payment allocation and blocker timestamps','Q05;Q06','Identify outstanding dependencies before assigning a delay cause','E05;E06'],
 ['ER08','Delivered transaction finance records','Finance controller','Net realization acquisition incentives ancillary net income variable costs and reversals','Q08;Q12','Reconcile delivered contribution; preserve unknown inputs','E01;E05;E07'],
 ['ER09','Group expense statement','Finance controller','Same-period overhead depreciation finance costs and income recognition','Q12','Distinguish contribution from profit before tax','E01;E02'],
 ['ER10','Authorized staff and customer walkthroughs','Dealer sponsor and relevant process owners','Record examples permission participant role explanation and dated confirmation','Q01;Q04;Q10;Q11','Confirm process sequence alternate paths and practical causes','E02;E09;E11'],
]
h=['request_id','record_or_activity','proposed_provider','fields_or_details_needed','step_01_question_ids','question_it_resolves','source_ids']
csvwrite('registers/evidence_requests.csv',[dict(zip(h,r),request_status='Not requested from a live dealership',received_date='',reviewed_by='',validation_result='Pending') for r in REQUESTS])
QUESTIONS=readcsv(PROJECT/'ba/step-01/registers/open_questions.csv')
for q in QUESTIONS:
 q['step_02_focus']={
 'Q01':'Confirm pilot unit channels and entry-to-exit boundary',
 'Q02':'Walk through actual CRM keys timestamps permissions and stage events',
 'Q03':'Distinguish an attempt from a conversation; confirm calendar and target',
 'Q04':'Walk through reassignment a missed task a completed task and the next decision',
 'Q05':'Reconcile OPP005-style ready bookings against actual handover evidence',
 'Q06':'Compare OPP004-style pending dependencies with an apparently ready booking',
 'Q07':'Show quote version selection expiry refresh and authorization',
 'Q08':'Reconcile one delivered order and one cancellation with finance',
 'Q09':'Agree enquiry-cohort and delivery-period measurement separately',
 'Q10':'Confirm evidence access participants and any permitted customer research',
 'Q11':'Validate the delivery plan and actual model/outlet gap before attributing causes',
 'Q12':'Reconcile transaction contribution and same-period dealership profit',
 }[q['question_id']]
 q['answer_or_statement']='';q['confirmed_by']='';q['confirmation_date']='';q['status']='Open'
csvwrite('registers/validation_questions.csv',QUESTIONS)
GAPS=[
 ['G01','Booking past promise','5','P07;P08;P09;P10','Customer commitments may be unreliable or the status may be stale','Funding allocation another dependency or unrecorded handover','ER06;ER07','E05;E06','OPP004;OPP005;OPP047;OPP063'],
 ['G02','No first attempt after proposed target','4','P01;P02','A customer may wait without an initial response','Routing availability logging or absence cover','ER02;ER03;ER04','E05;E06','OPP016;OPP036;OPP056;OPP076'],
 ['G03','Missing designated next action','7','P02;P03;P05;P06','The next customer decision may have no clear owner or date','Unlogged contact workload unclear ownership or inactive intent','ER04;ER10','E05;E06','OPP007'],
 ['G04','Overdue designated next action','12','P02;P03;P05;P06','An agreed next decision may be delayed or incompletely recorded','Capacity handoff due-date quality or logging practice','ER03;ER04;ER10','E05;E06',''],
 ['G05','Expired quote in open Quote sent stage','5','P05;P06','The customer may be considering terms that are no longer current','Quote version practice customer timing or unclear buying decision','ER05;ER10','E05;E06','OPP007'],
]
h=['gap_id','observed_sample_pattern','sample_cases','process_ids','possible_business_effect','competing_explanations_to_test','evidence_request_ids','source_ids','example_opportunity_ids']
csvwrite('registers/gaps_and_hypotheses.csv',[dict(zip(h,r),cause_status='Unverified hypothesis',financial_loss_estimate='Not established',scope='Synthetic sample only; categories overlap') for r in GAPS])
SESSIONS=[
 ['VR01','Scope and actual business baseline','Dealer sponsor and data analyst','Q01;Q09;Q10;Q11','ER01;ER02;ER10','Named unit evidence access scope and target basis'],
 ['VR02','Enquiry through quote walkthrough','Sales manager sales consultants and CRM administrator','Q02;Q03;Q04;Q07','ER02;ER03;ER04;ER05','Corrected first map actual routing task and quote rules'],
 ['VR03','Booking and handover walkthrough','Finance coordinator and inventory delivery coordinator','Q05;Q06','ER06;ER07','Corrected second map and reconciled ready and pending cases'],
 ['VR04','Contribution and profit reconciliation','Finance controller and data analyst','Q08;Q09;Q12','ER08;ER09','Agreed financial definitions missing-input treatment and periods'],
 ['VR05','Combined current-process review','Sponsor process owners and Business Analyst','Q01;Q04;Q05;Q09','ER01;ER04;ER06;ER10','Reviewed maps unresolved differences and recorded review decision'],
]
h=['review_id','session_purpose','proposed_participants','step_01_question_ids','evidence_request_ids','expected_output']
csvwrite('registers/review_status.csv',[dict(zip(h,r),status='Planned only',scheduled_date='',completed_date='',decision='',confirmed_by='') for r in SESSIONS])
DECISIONS=[
 {'decision_id':'BA2D01','date':'2026-11-28','decision':'Prepare BA Step 2 current-state process analysis','basis':'User requested the next BA step after BDM alignment; BA Step 1 names current-process validation as next','status':'Artifact preparation authorized','business_approval':'Not recorded'},
 {'decision_id':'BA2D02','date':'2026-11-28','decision':'Use two source-based reference maps with exception paths','basis':'Separate enquiry-to-booking work from finance allocation and actual handover','status':'Prepared for review','business_approval':'Stakeholder validation pending'},
 {'decision_id':'BA2D03','date':'2026-11-28','decision':'Retain existing finance figures and original CRM records','basis':'Preserve consistency and source reproducibility; no new volume margin or uplift assumptions','status':'Applied in preparation','business_approval':'Actual business baseline unverified'},
 {'decision_id':'BA2D04','date':'2026-11-28','decision':'Keep final current-state baseline open until owners review it','basis':'A draft based on teaching records cannot establish actual dealership practice','status':'Open business review','business_approval':'No sign-off recorded'},
]
csvwrite('registers/decision_log.csv',DECISIONS)
# Exact source joins for the four teaching walkthroughs.
CASES=[]
for oid in ['OPP004','OPP005','OPP007','OPP016']:
 o=next(x for x in CRM['opportunities'] if x['opportunity_id']==oid)
 q=next((x for x in CRM['quotes'] if x['quote_id']==o.get('current_quote_id')),None)
 a=next((x for x in CRM['activities'] if x['activity_id']==o.get('next_action_id')),None)
 order=next((x for x in CRM['orders'] if x['opportunity_id']==oid),None)
 diag=next(x for x in DIAG['rows'] if x['opportunity_id']==oid)
 CASES.append({'opportunity_id':oid,'stage':o['stage'],'sales_owner_id':o['owner_id'],'finance_status':o['finance_status'],'stock_status':o['stock_status'],'current_quote_id':o['current_quote_id'],'quote_valid_until_ist':q['valid_until_ist'] if q else None,'next_action_id':o['next_action_id'],'next_action_due_ist':a['scheduled_at_ist'] if a else None,'first_attempt_at_ist':diag['first_attempt_at_ist'],'order_id':order['order_id'] if order else None,'promised_delivery_at_ist':order['promised_delivery_at_ist'] if order else None,'actual_delivery_at_ist':order['delivered_at_ist'] if order else None,'first_attempt_working_minutes':diag['first_attempt_working_minutes'],'record_status':'Fact within original synthetic sample; actual dealership not validated'})
put('data/case_walkthroughs.json',json.dumps({'as_of_ist':CRM['config']['as_of_ist'],'data_class':'SYNTHETIC_OPERATIONS','cases':CASES},indent=2))
# One geometry source supplies both editable diagrams and rendered Word figures.
def node(id,shape,x,y,w,h,lines,process_ids=''):
 return {'id':id,'shape':shape,'x':x,'y':y,'w':w,'h':h,'lines':lines,'process_ids':process_ids}
def edge(id,a,b,points,label='',label_x=None,label_y=None):
 return {'id':id,'from':a,'to':b,'points':points,'label':label,'label_x':label_x,'label_y':label_y}
MAPS=[
 {'id':'map_enquiry','name':'Enquiry to booking','width':820,'height':815,'source_ids':['E03','E04','E05'],'validation_status':'Reference sequence awaiting stakeholder confirmation',
 'nodes':[
 node('a1','box',240,15,340,70,['Sales','P01 Record enquiry and intent','Assign an accountable owner'],'P01'),
 node('restricted','box',615,15,190,90,['Sales','Restrict follow up','when permission','does not allow it'],'P01'),
 node('a2','box',240,115,340,70,['Sales','P02 Log the first attempt','Record any conversation separately'],'P02'),
 node('contact','diamond',340,205,140,84,['Two way','contact?'],'P02'),
 node('retry','box',15,200,190,95,['Sales','Record outcome','and the next','permitted attempt'],'P02'),
 node('a3','box',240,315,340,70,['Sales and customer','P03 Confirm needs and timing','Capture qualification'],'P03'),
 node('a4','box',240,410,340,70,['Sales and test drive coordinator','P04 Book drive and record','attendance and feedback'],'P04'),
 node('a5','box',240,505,340,70,['Sales','P05 Issue a dated quote','Retain current terms and quote ID'],'P05'),
 node('choice','diamond',340,605,140,84,['P06 Customer','decision'],'P06'),
 node('nurture','box',15,605,190,90,['Sales','Nurture','Record later timing','and next contact'],'P06'),
 node('lost','box',615,605,190,90,['Sales','Lost','Record date','and reason'],'P06'),
 node('a7','box',240,720,340,75,['Sales','P07 Record booking and promise','Continue to the delivery map'],'P07')],
 'edges':[
 edge('ae1','a1','a2',[(410,85),(410,115)]),
 edge('ae2','a1','restricted',[(580,50),(615,50)]),
 edge('ae3','a2','contact',[(410,185),(410,205)]),
 edge('ae4','contact','retry',[(340,247),(205,247)],'No',260,237),
 edge('ae5','retry','a2',[(110,200),(110,150),(240,150)]),
 edge('ae6','contact','a3',[(410,289),(410,315)],'Yes',433,308),
 edge('ae7','a3','a4',[(410,385),(410,410)]),
 edge('ae8','a4','a5',[(410,480),(410,505)]),
 edge('ae9','a5','choice',[(410,575),(410,605)]),
 edge('ae10','choice','nurture',[(340,647),(205,647)],'Later',266,636),
 edge('ae11','choice','lost',[(480,647),(615,647)],'Decline',544,636),
 edge('ae12','choice','a7',[(410,689),(410,720)],'Book',438,708)]},
 {'id':'map_delivery','name':'Booking to delivery','width':820,'height':795,'source_ids':['E03','E04','E05','E08'],'validation_status':'Reference sequence awaiting stakeholder confirmation',
 'nodes':[
 node('b0','box',240,15,340,75,['Sales','Booked order','Continue the same opportunity'],'P07'),
 node('cancel','box',15,15,190,95,['If customer cancels','Order Cancelled','Opportunity Lost','Keep date and reason'],'P07;P11'),
 node('b8','box',35,140,340,80,['Finance coordinator','P08 Check funding or payment','Record pending items and evidence'],'P08'),
 node('b9','box',445,140,340,80,['Inventory and delivery coordinator','P09 Check allocation','and vehicle readiness'],'P09'),
 node('ready','diamond',335,270,150,88,['Required items','ready?'],'P08;P09'),
 node('pending','box',610,267,195,100,['Sales and owners','Confirm the blocker','owner and','next decision date'],'P08;P09'),
 node('b10','box',240,390,340,80,['Delivery coordinator and customer','P10 Complete actual handover','Retain delivery evidence'],'P10'),
 node('handover','diamond',335,525,150,88,['Handover','confirmed?'],'P10'),
 node('status','box',15,520,190,100,['Sales and delivery','Keep Booked','Check actual status','and the next action'],'P10'),
 node('b11','box',240,665,340,90,['Sales and finance','P11 Record Delivered','Reconcile transaction contribution'],'P11')],
 'edges':[
 edge('be1','b0','cancel',[(240,52),(205,52)]),
 edge('be2','b0','b8',[(410,90),(410,125),(205,125),(205,140)]),
 edge('be3','b0','b9',[(410,90),(410,125),(615,125),(615,140)]),
 edge('be4','b8','ready',[(205,220),(205,245),(410,245),(410,270)]),
 edge('be5','b9','ready',[(615,220),(615,245),(410,245),(410,270)]),
 edge('be6','ready','pending',[(485,314),(610,314)],'No',540,302),
 edge('be7','pending','b9',[(708,267),(708,240),(785,240),(785,180)]),
 edge('be8','ready','b10',[(410,358),(410,390)],'Yes',435,380),
 edge('be9','b10','handover',[(410,470),(410,525)]),
 edge('be10','handover','status',[(335,569),(205,569)],'No',265,557),
 edge('be11','status','b10',[(110,520),(110,430),(240,430)]),
 edge('be12','handover','b11',[(410,613),(410,665)],'Yes',435,647)]},
]
# Show qualification exits as well as the later quotation decision.
for n in MAPS[0]['nodes']:
 if n['id'] in ['a4','a5','choice','nurture','lost','a7']:n['y']+=100
for e in MAPS[0]['edges']:
 if e['id'] in ['ae7','ae8','ae9','ae10','ae11','ae12']:
  e['points']=[(x,y+100) for x,y in e['points']]
  if e['label_y'] is not None:e['label_y']+=100
MAPS[0]['edges']=[e for e in MAPS[0]['edges'] if e['id']!='ae7']
MAPS[0]['nodes'].append(node('qualify','diamond',340,405,140,84,['Timing and','vehicle fit?'],'P03'))
MAPS[0]['edges'] += [
 edge('aq1','a3','qualify',[(410,385),(410,405)]),
 edge('aq2','qualify','a4',[(410,489),(410,510)],'Yes',435,506),
 edge('aq3','qualify','nurture',[(340,447),(110,447),(110,705)],'Later',260,435),
 edge('aq4','qualify','lost',[(480,447),(710,447),(710,705)],'No fit',555,435),
]
MAPS[0]['height']=915
# Recheck both types of readiness; do not route every blocker to inventory alone.
for e in MAPS[1]['edges']:
 if e['id']=='be7':e.update(to='b0',points=[(805,317),(815,317),(815,52),(580,52)])

# Cancellation branch label placed above the line, away from nodes.
MAPS[1]['edges'][0].update(label='')
put('data/process_model.json',json.dumps({'notation':'Simple activity and decision flow; not a formally validated BPMN model','maps':MAPS},indent=2))
def render_svg(m):
 svg=ET.Element('svg',{'xmlns':'http://www.w3.org/2000/svg','width':str(m['width']),'height':str(m['height']),'viewBox':f"0 0 {m['width']} {m['height']}"})
 ET.SubElement(svg,'rect',{'width':'100%','height':'100%','fill':'white'})
 defs=ET.SubElement(svg,'defs');marker=ET.SubElement(defs,'marker',{'id':'arrow','viewBox':'0 0 10 10','refX':'9','refY':'5','markerWidth':'7','markerHeight':'7','orient':'auto-start-reverse'});ET.SubElement(marker,'path',{'d':'M 0 0 L 10 5 L 0 10 z','fill':'#284C67'})
 for e in m['edges']:
  ET.SubElement(svg,'polyline',{'points':' '.join(f'{x},{y}' for x,y in e['points']),'fill':'none','stroke':'#284C67','stroke-width':'2.2','stroke-linejoin':'round'})
 # Draw explicit arrowheads because some document rasterizers omit SVG markers.
 for e in m['edges']:
  x1,y1=e['points'][-2];x2,y2=e['points'][-1]
  dx,dy=x2-x1,y2-y1;length=(dx*dx+dy*dy)**.5;ux,uy=dx/length,dy/length
  bx,by=x2-9*ux,y2-9*uy;px,py=-uy*4,ux*4
  ET.SubElement(svg,'polygon',{'points':f'{x2},{y2} {bx+px},{by+py} {bx-px},{by-py}','fill':'#284C67'})
 for n in m['nodes']:
  x,y,w,h=n['x'],n['y'],n['w'],n['h'];attrs={'fill':'#F4F7F9','stroke':'#AAB9C4','stroke-width':'1.5'}
  if n['shape']=='diamond':
   ET.SubElement(svg,'polygon',dict(attrs,points=f'{x+w/2},{y} {x+w},{y+h/2} {x+w/2},{y+h} {x},{y+h/2}'))
  else:ET.SubElement(svg,'rect',dict(attrs,x=str(x),y=str(y),width=str(w),height=str(h),rx='7'))
  font=17 if w<210 else 18;step=font+4
  start=y+h/2-(len(n['lines'])-1)*step/2+font*.32
  for j,line in enumerate(n['lines']):
   role=(j==0 and n['shape']!='diamond')
   txt=ET.SubElement(svg,'text',{'x':str(x+w/2),'y':str(start+j*step),'text-anchor':'middle','font-family':'Arial, sans-serif','font-size':str(15 if role else font),'font-weight':'bold' if role or n['shape']=='diamond' else 'normal','fill':'#435B6D' if role else '#111111'})
   txt.text=line
 for e in m['edges']:
  if not e['label']:continue
  x,y=e['label_x'],e['label_y'];txt=ET.SubElement(svg,'text',{'x':str(x),'y':str(y),'text-anchor':'middle','font-family':'Arial, sans-serif','font-size':'16','fill':'#284C67'});txt.text=e['label']
 return ET.tostring(svg,encoding='utf-8',xml_declaration=True)
mxfile=ET.Element('mxfile',{'host':'app.diagrams.net','agent':'Mahindra BA project','type':'device'})
for m in MAPS:
 name=m['id'];svg=render_svg(m);(STEP/f'diagrams/{name}.svg').write_bytes(svg)
 with fitz.open(stream=svg,filetype='svg') as doc:doc[0].get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(STEP/f'diagrams/{name}.png')
 diagram=ET.SubElement(mxfile,'diagram',{'id':m['id'],'name':m['name']});model=ET.SubElement(diagram,'mxGraphModel',{'dx':'820','dy':'815','grid':'1','gridSize':'10','guides':'1','tooltips':'1','connect':'1','arrows':'1','fold':'1','page':'1','pageScale':'1','pageWidth':'850','pageHeight':'1100','math':'0','shadow':'0'});root=ET.SubElement(model,'root');ET.SubElement(root,'mxCell',{'id':'0'});ET.SubElement(root,'mxCell',{'id':'1','parent':'0'})
 for n in m['nodes']:
  shape='rhombus' if n['shape']=='diamond' else 'rounded=1;arcSize=10'
  value='<div>'+ '<br>'.join(html.escape(x) for x in n['lines'])+'</div>'
  c=ET.SubElement(root,'mxCell',{'id':n['id'],'value':value,'style':f'{shape};whiteSpace=wrap;html=1;fillColor=#F4F7F9;strokeColor=#AAB9C4;fontColor=#111111;fontFamily=Arial;fontSize=17;align=center;verticalAlign=middle;','vertex':'1','parent':'1'})
  ET.SubElement(c,'mxGeometry',{'x':str(n['x']),'y':str(n['y']),'width':str(n['w']),'height':str(n['h']),'as':'geometry'})
 for e in m['edges']:
  c=ET.SubElement(root,'mxCell',{'id':e['id'],'value':e['label'],'style':'edgeStyle=none;rounded=0;html=1;endArrow=block;endFill=1;strokeColor=#284C67;fontColor=#284C67;fontSize=16;','edge':'1','parent':'1','source':e['from'],'target':e['to']});g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
  points=ET.SubElement(g,'Array',{'as':'points'})
  for x,y in e['points'][1:-1]:ET.SubElement(points,'mxPoint',{'x':str(x),'y':str(y)})
ET.indent(mxfile);(STEP/'diagrams/Mahindra_BA_Step_02_Process_Maps.drawio').write_bytes(ET.tostring(mxfile,encoding='utf-8',xml_declaration=True))
# Review templates contain no invented participants, statements or approvals.
put('templates/stakeholder_walkthrough.md','''# Current process walkthrough record

Complete one record for an actual review. Participant names, dates, statements and decisions remain blank until the review takes place.

Review ID and date:
Participant name and role:
Process steps and case or record references:
Permission and evidence access confirmed by:

## Walk through the work

Start with the original enquiry or booking. Ask the participant to show what happened, in which system, who acted next, and which record proves completion. Compare the normal path with an exception. Keep the customer's words separate from the analyst's interpretation.

## Evidence and statements

Record each statement with its speaker, date, source reference and status. Distinguish a demonstrated fact from a staff explanation or an assumption. Capture conflicting explanations and the record needed to resolve them.

## Review decision

Map corrections:
Questions answered and remaining:
Decision maker and authority:
Outcome agreed or agreed with conditions or revision needed:
Conditions and owner:
Actual follow-up date:
''')
csvwrite('templates/review_decisions.csv',[],['review_id','review_date','reviewer_name','role','authority_confirmed','artifact_and_version','decision','conditions','condition_owner','follow_up_date','evidence_reference'])
put('docs/diagram_guide.md','''# Using the process maps

The editable diagrams.net file contains two pages: Enquiry to booking and Booking to delivery. Open the drawio file in diagrams.net to edit the nodes and connectors. The SVG copies can be viewed at any size or added to a review board. No live Miro board has been created.

A box is an activity, a diamond is a decision, and an arrow shows the reference path. Roles are written inside the boxes. P01 to P11 identify process steps in the process register; they are different from OPP customer opportunity IDs.

These are source-based reference maps for validation. The existing BDM operating playbook describes a proposed flow. Staff walkthroughs must establish the actual sequence, systems, timing and exception rules before these are accepted as the dealership AS IS baseline.

The first map includes a test-drive path. Confirm whether that path is required for every purchase, and how no-shows or a skipped drive are handled. Nurture and Lost are alternative outcomes, not additional customer records.

The second map shows finance and stock checks side by side to distinguish the responsibilities. It does not establish that those checks start simultaneously or only after booking. Confirm their actual timing. A cancellation can occur while the booking remains open; record its date and reason.

Approved finance and allocated stock do not prove actual handover. Reconcile the handover evidence before recording Delivered. Finance completeness is a separate check; missing costs remain an explicit economics issue and do not erase an actual delivery.
''')
# The following blocks supply the readable analysis and the Word document.
model_rows=[[m['model']+' '+m['benchmark_variant'],inr(m['public_ex_showroom_price_per_car_inr']),str(m['assumed_units_delivered']),inr(m['assumed_contribution_per_car_inr']),f"{m['assumed_transaction_contribution_inr']/10000000:.2f}"] for m in D['models']]
model_rows.append(['Total','—','900','—','8.19'])
pages=[
 [
 ('title','Mahindra Dealership Current State Process Analysis'),
 ('subtitle','Business Analyst Step 2'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0'),
 ('meta','For the proposed dealership sponsor, sales manager and process owners'),
 ('p','We will establish how XUV 3XO purchase enquiries move through contact, qualification, quotation, booking and delivery in one pilot operating unit serving Mumbai–Thane. This document provides two process maps, the records to check and four worked cases for the review.'),
 ('h2','Problem statement'),
 ('p','The shared business scenario delivers 900 vehicles against an assumed three-month plan of 1,080. Separately, the enquiry sample shows missed follow-up, expired quotations and bookings past their promised dates. We need to understand what actually happens at each handoff before choosing a process or system change.'),
 ('p','The 180-unit gap is a reason to investigate. The sample does not establish its cause or a recoverable sales or profit amount.'),
 ('h2','Business objective'),
 ('p','Improve completed sales while protecting contribution per vehicle and the profit remaining after dealership expenses.'),
 ('h2','Objective of this BA step'),
 ('p','Document the current journey, responsible roles, data and exception paths; identify which statements need evidence; and prepare a review that can establish an agreed current-process baseline. The maps are reference models derived from the BDM records. Staff confirmation remains pending.'),
 ('h2','Codes and terms used in this document'),
 ('definitions',[
 ('OPP','A sales opportunity for one customer’s purchase intent. OPP005 and OPP007 are sample enquiry IDs. Repeat calls stay under the same opportunity.'),
 ('QUO and ORD','Quotation and order record IDs. QUO007 means quotation 007; ORD005 means order 005. These records link back to the customer opportunity.'),
 ('P01 to P11','Process step IDs used in the maps and process register. They identify work, not customers.'),
 ('AS IS','How the business currently works. This draft becomes a validated AS IS baseline only after process owners check it against actual practice.'),
 ('Next action','A specific task with an owner and due date. A task is separate from the quotation, booking and actual delivery evidence.'),
 ]),
 ],
 [
 ('h1','Business and financial context'),
 ('p','The group overview covers four hypothetical outlets over one illustrative three-month period. Prices below are official Mahindra Indian ex-showroom benchmarks for the named variants, checked on 28 November 2026. Units and dealer contribution remain teaching assumptions. [E01, E10]'),
 ('table',['Named benchmark variant','Car price INR','Units','Contribution per car INR','Total contribution ₹ crore'],model_rows,[2.25,1.25,.55,1.45,1.4]),
 ('p','The 900 vehicles have ₹137.39 crore listed-price vehicle value. This is not tax-exclusive dealer accounting revenue. Actual revenue and vehicle acquisition costs require finance records.'),
 ('h2','Contribution and profit are separate'),
 ('p','For XUV 3XO AX5 Petrol, ₹9,99,900 is the car-price benchmark. The ₹65,000 is assumed dealer contribution after vehicle acquisition and direct costs, including recognized related net income. It is the amount used for the earnings example. Profit before tax below is the remainder after the stated expenses; income tax has not been deducted.'),
 ('table',['Earnings calculation for the same three months','₹ crore'],[
 ['Assumed transaction contribution','8.19'],['Less operating overhead','3.90'],['Less depreciation','0.24'],['Less finance cost','0.45'],['Illustrative profit before tax','3.60'],
 ],[5.4,1.5]),
 ('p','The separate 80-enquiry process example has 60 enquiries with a full 30-day window and 16 deliveries in that window: 16 ÷ 60 = 26.7%. Their contribution is ₹9,20,000, averaging ₹57,500. These sample results do not reconcile to the 900 group deliveries. [E05, E07]'),
 ],
 [
 ('h1','Reference process from enquiry to booking'),
 ('p','Boxes show activities and diamonds show decisions. The roles inside the boxes are proposed responsibilities to validate. This map follows the BDM reference sequence, including the test-drive path. [E03, E04]'),
 ('diagram','diagrams/map_enquiry.png',6.9),
 ('source','Confirm permission rules, no-response handling, whether test drives are mandatory, and how missed appointments are managed. The current stage is a snapshot; it does not prove every prior step was completed.'),
 ],
 [
 ('h1','Reference process from booking to delivery'),
 ('p','Finance and stock checks have different owners. Their actual timing may overlap or start before booking. Recorded readiness still requires actual handover evidence before the opportunity is treated as Delivered. [E03, E04, E08]'),
 ('diagram','diagrams/map_delivery.png',6.9),
 ('source','The cancellation path applies while a booking is open. Confirm any further documentation or preparation checks with the owners. Missing financial inputs are a separate economics issue; preserve the actual handover date.'),
 ],
 [
 ('h1','Activities roles and handoffs to validate'),
 ('p','Each row links the reference activity to the person who should explain it and the evidence that demonstrates its outcome. The full register also records triggers, inputs, exceptions and open-question IDs.'),
 ('table',['Step','Activity','Proposed role','Output to check'],[
 ['P01','Record enquiry and intent','Sales consultant','Customer and opportunity IDs, original timestamp, owner and permission'],
 ['P02','Attempt contact','Sales consultant','Attempt outcome and separate two-way conversation'],
 ['P03','Qualify needs and timing','Sales and customer','Budget, usage, needs and purchase horizon'],
 ['P04','Arrange and record test drive','Sales and drive coordinator','Appointment, attendance and customer feedback'],
 ['P05','Maintain quotation terms','Sales consultant','Dated quote, validity and current quote ID'],
 ['P06','Record buying decision','Customer and sales','Proceed, later timing or a recorded loss reason'],
 ['P07','Create booking and promise','Sales consultant','Order linked to quote with promised date'],
 ['P08','Confirm funding','Finance coordinator','Approval or payment evidence and pending items'],
 ['P09','Confirm vehicle readiness','Inventory and delivery','Allocation and preparation evidence'],
 ['P10','Confirm handover','Delivery coordinator','Actual date and handover evidence'],
 ['P11','Reconcile delivery and earnings','Sales and finance','Delivered record and complete contribution or explicit missing inputs'],
 ],[.5,1.95,1.6,2.85]),
 ('h2','Validate every handoff'),
 ('p','Ask what is sent to the next role, which record links it to the same opportunity, who accepts responsibility and how completion is evidenced. An owner code or status label alone cannot answer those questions. H01 to H08 in the handoff register organize these checks.'),
 ],
 [
 ('h1','Sample findings and worked cases'),
 ('p','These findings are reproduced from the original synthetic sample at 28 November 2026, 00:00 IST. They establish record patterns for the exercise, not confirmed causes in a real dealership. [E05, E06]'),
 ('table',['Record pattern','Cases','What must be checked'],[
 ['Bookings past promised delivery','5','Actual handover status and the specific remaining dependency'],
 ['No first attempt after proposed target','4','Routing staff availability and whether a contact was logged'],
 ['Missing or overdue next actions','19','Seven missing plus 12 overdue tasks; confirm actual contact and next decision'],
 ['Expired quotes in open Quote sent stage','5','Current offer version terms and customer buying plans'],
 ['Distinct opportunities across the gaps','26','The categories overlap; 33 flags do not mean 33 customers'],
 ],[2.6,.6,3.7]),
 ('h2','OPP005 has readiness statuses but no recorded handover'),
 ('p','Finance is Approved and stock Allocated. Order ORD005 is still Booked, with a promised date of 23 October and no actual delivery date. Its next task is scheduled for 30 November. Check handover evidence, documentation and customer availability; do not infer a stock or finance shortage from this record.'),
 ('h2','OPP007 has two separate gaps'),
 ('p','Quote QUO007 expired on 19 October and there is no designated next action. Confirm the customer’s buying plans, establish current quotation terms and agree the next task. Adding a task does not renew the quote.'),
 ('h2','OPP004 and OPP016 show different checks'),
 ('p','OPP004 has finance documents and allocation pending; its promised date is 21 October. OPP016 remains New without a first attempt, even though a task exists for 28 November at 11:00. A future task does not resolve a missed initial response. The full source joins are supplied in the case walkthrough JSON.'),
 ],
 [
 ('h1','Validation plan and required documents'),
 ('p','Reviews VR01 to VR05 below are planned activities. Names, actual dates, statements and decisions remain blank until a review occurs. The sponsor first needs to confirm the unit, participants and authorized records. [E02, E09, E11]'),
 ('table',['Review','Participants to confirm','Documents or examples','Expected result'],[
 ['VR01 Scope and baseline','Sponsor and data analyst','Sales plan, actual outlet/model deliveries and access rules','Confirm the boundary and genuine business gap'],
 ['VR02 Enquiry through quote','Sales manager, consultants and CRM administrator','A normal journey plus missed-response, task and expired-quote cases','Correct map one and the contact, task and quote rules'],
 ['VR03 Booking and handover','Finance coordinator; inventory and delivery coordinator','A pending booking and a ready booking plus actual handover evidence','Correct map two and identify dependency ownership'],
 ['VR04 Finance reconciliation','Finance controller and data analyst','Delivered costs, reversals and a same-period expense statement','Agree contribution, profit and missing-input treatment'],
 ['VR05 Combined review','Sponsor, process owners and BA','Updated maps, answers and unresolved differences','Record the review decision with conditions and owners'],
 ],[1.05,1.65,2.1,2.1]),
 ('h2','Questions carry forward from Step 1'),
 ('p','Q01 to Q12 retain their original IDs and remain open. The Step 2 question register adds the process walkthrough needed for each answer. No invented interview response has been used to close a question.'),
 ('h2','Use evidence before selecting a cause'),
 ('p','A missing task can reflect missed work, unrecorded contact, workload or an inactive purchase. An overdue booking can reflect a dependency or a stale delivery status. Capture the participant’s explanation, check the linked record and retain competing explanations until the evidence resolves them.'),
 ('p','The evidence request register ER01 to ER10 specifies each record, provider and question. The walkthrough and review-decision templates are ready for use. No live meeting or customer contact is recorded.'),
 ],
 [
 ('h1','Measurement and review decision'),
 ('table',['Measure','Definition for this review','Owner to confirm'],[
 ['Delivered units','Count actual handovers in a stated delivery period by outlet and model. Compare with the same-period agreed plan.','Delivery owner and data analyst'],
 ['Delivered conversion','Delivered within 30 days of original enquiry divided by all enquiries with a full 30-day window. Keep the 20 recent sample enquiries outside the denominator.','Sales manager and data analyst'],
 ['Response and next action','Measure the first attempt separately from the conversation. Review missing tasks, overdue tasks and current quote validity separately.','Sales manager'],
 ['Contribution','Reconcile delivered realization less vehicle cost plus recognized incentives and net ancillary income less variable selling and delivery costs.','Finance controller'],
 ['Profit before tax','Deduct same-period overhead, depreciation and finance cost from contribution. Preserve unknown actual inputs.','Finance controller'],
 ],[1.2,4.2,1.5]),
 ('p','The 30-minute target, Monday–Saturday 10:00–19:00 calendar and seven-day stage review are inherited proposals. Confirm the actual roster, holidays, response definition and escalation rule before treating these as dealership policy. [E04, E07]'),
 ('h2','Completion criteria'),
 ('bullets',[
 'The sponsor confirms the unit, process owner and evidence access.',
 'Process owners check the normal route, exceptions and handoffs against records.',
 'The analyst records map corrections, answered questions and unresolved differences.',
 'Finance and the data analyst confirm definitions, periods and missing-input treatment.',
 'An authorized reviewer records agreement, agreement with conditions, or revision required.',
 ]),
 ('h2','Current decision status'),
 ('p','The Step 2 document, maps and supporting registers are prepared. The current-process business baseline remains open for validation; no stakeholder sign-off is recorded. After the review, use the agreed gaps to analyze causes and feasible changes before preparing the future process and detailed requirements.'),
 ],
 [
 ('h1','Sources and supporting files'),
 ('p','The evidence classes matter: public prices support price references; teaching assumptions support the group example; synthetic records support the case calculations; and BDM rules supply a reference flow. Actual practice still requires process-owner confirmation.'),
 ('table',['Source','Project record','Use'],[
 ['E01','Shared business context','Four outlets, 900 units, earnings and the separate original sample'],
 ['E02','BA Step 1 initiation and scope','Boundary, objectives and the current-process next action'],
 ['E03 and E04','BDM stage rules and playbook','Reference stages, responsibilities and exception handling'],
 ['E05 and E06','Original CRM sample and diagnosis','Reproducible case facts, counts and linked records'],
 ['E07 and E08','Metric contract and role handoff','Denominators, financial definitions and behavior to validate'],
 ['E09 and E11','Step 1 questions and stakeholders','Open questions, proposed roles and evidence providers'],
 ['E10','Official Mahindra price register','Named variants, URLs and the 28 November 2026 check date'],
 ],[1.15,2.7,3.05]),
 ('h2','What is supplied in the Step 2 folder'),
 ('bullets',[
 'Two editable process maps in one diagrams.net file, with SVG copies for review.',
 'Process and handoff registers linked to source IDs and Step 1 questions.',
 'Evidence requests, validation questions, gap hypotheses and review-status registers.',
 'Four source-linked case walkthroughs and blank stakeholder review templates.',
 'A readable analysis and reproducible checks; exact source paths and statuses are in source_register.csv.',
 ]),
 ('h2','How to use this step'),
 ('p','Start with the problem and definitions, then follow the two maps and compare the worked cases. Use the registers to plan actual walkthroughs. Save the reviewer’s corrections and decision before calling the process validated. Detailed requirements, CRM configuration and pilot execution are later activities.'),
 ],
]
# Markdown and Word share the same content to prevent inconsistent claims.
lines=[]
for blocks in pages:
 for b in blocks:
  kind=b[0]
  if kind in ['title','h1','h2','subtitle']:lines+= [('## ' if kind=='h1' else '### ' if kind=='h2' else '# ' if kind=='title' else '**')+b[1]+('**' if kind=='subtitle' else ''),'']
  elif kind=='table':
   lines+=['| '+' | '.join(b[1])+' |','|'+'|'.join(['---']*len(b[1]))+'|']
   lines+=['| '+' | '.join(row)+' |' for row in b[2]];lines.append('')
  elif kind=='diagram':lines+=[f'![Reference process map](../{b[1].replace(".png",".svg")})','']
  elif kind=='bullets':lines +=['- '+item for item in b[1]]+['']
  elif kind=='definitions':lines +=['**'+name+'.** '+text for name,text in b[1]]+['']
  else:lines +=[b[1],'']
put('docs/current_state_process_analysis.md','\n'.join(lines))
put('README.md','''# BA Step 2 Current State Process Analysis

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: document and reference maps prepared; stakeholder validation and current-process agreement pending.**

## Purpose

Establish how XUV 3XO enquiries progress to booking and delivery in one pilot operating unit serving Mumbai–Thane. Identify roles records handoffs and exceptions before selecting a process or system change. This continues the sequence set in BA Step 1.

The wider teaching context remains four outlets, 900 deliveries, ₹137.39 crore listed-price vehicle value, ₹8.19 crore contribution and ₹3.60 crore profit before tax over an illustrative three-month period. Official named-variant car prices are separate from assumed dealer earnings. The original 80-enquiry sample is independent of those group totals.

## Start here

- [Word analysis](Mahindra_BA_Step_02_Current_State_Process_Analysis.docx)
- [Readable analysis](docs/current_state_process_analysis.md)
- [Editable process maps](diagrams/Mahindra_BA_Step_02_Process_Maps.drawio)
- [Enquiry to booking SVG](diagrams/map_enquiry.svg)
- [Booking to delivery SVG](diagrams/map_delivery.svg)
- [Diagram guide](docs/diagram_guide.md)

OPP identifies a customer opportunity; P01 to P11 identify process activities. AS IS means current business practice. The reference maps await confirmation against actual practice. They are simple activity and decision flows; no formally validated BPMN or live Miro board is claimed.

## Working registers

| Register | Purpose |
|---|---|
| [Process steps](registers/process_steps.csv) | Actors triggers inputs outputs exception paths and sources |
| [Handoffs](registers/handoffs.csv) | Information and evidence passed between roles |
| [Evidence requests](registers/evidence_requests.csv) | Records required from each proposed provider |
| [Validation questions](registers/validation_questions.csv) | Carry Q01 to Q12 forward without inventing answers |
| [Gaps and hypotheses](registers/gaps_and_hypotheses.csv) | Separate observed sample patterns from possible causes |
| [Review status](registers/review_status.csv) | Five planned sessions with names dates and decisions still open |
| [Decisions](registers/decision_log.csv) | Preparation decisions and the unrecorded business approval |
| [Sources](registers/source_register.csv) | Exact project paths and evidence classifications |

## Cases and templates

The [case walkthroughs](data/case_walkthroughs.json) retain the original OPP004 OPP005 OPP007 and OPP016 source links. OPP005 needs handover reconciliation; OPP007 needs a task and current quotation terms; OPP016 shows why a future task does not resolve a missing initial attempt.

Use the [walkthrough template](templates/stakeholder_walkthrough.md) and [review decision template](templates/review_decisions.csv) when actual reviews occur. No staff statement meeting date or sign-off has been invented.

## Check and rebuild

From the project root:

```bash
python3 ba/step-02/scripts/validate_step_02.py
```

The validator uses the Python standard library. To regenerate the document diagrams and registers with python-docx and PyMuPDF installed:

```bash
python3 ba/step-02/scripts/build_step_02.py
```

Rebuilding does not change the original BDM sources or BA Step 1. Review rendered pages after any layout or content edit.

## Next decision

The process owners must confirm the maps and unresolved rules against actual records. Then analyze and prioritize the agreed gaps before producing the future process and proportionate requirements. Artifact preparation is complete; business validation is pending.

[Return to the BA workstream](../README.md)
''')

def shade(cell, color):
    pr=cell._tc.get_or_add_tcPr()
    node=OxmlElement('w:shd'); node.set(qn('w:fill'),color); pr.append(node)

def table(doc, headers, rows, widths):
    t=doc.add_table(rows=1, cols=len(headers))
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.autofit=False
    borders=OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        e=OxmlElement('w:'+edge); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'5'); e.set(qn('w:color'),'D9D9D9'); borders.append(e)
    t._tbl.tblPr.append(borders)
    for i,width in enumerate(widths): t.columns[i].width=Inches(width)
    for row_index, values in enumerate([headers]+rows):
        cells=t.rows[0].cells if row_index==0 else t.add_row().cells
        trpr=cells[0]._tc.getparent().get_or_add_trPr()
        keep=OxmlElement('w:cantSplit'); trpr.append(keep)
        if row_index==0:
            repeat=OxmlElement('w:tblHeader'); trpr.append(repeat)
        for i,value in enumerate(values):
            c=cells[i]; c.width=Inches(widths[i]); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            margins=OxmlElement('w:tcMar')
            for side,v in [('top',95),('bottom',95),('left',105),('right',105)]:
                x=OxmlElement('w:'+side); x.set(qn('w:w'),str(v)); x.set(qn('w:type'),'dxa'); margins.append(x)
            c._tc.get_or_add_tcPr().append(margins)
            shade(c, '17324D' if row_index==0 else ('F2F5F8' if row_index%2 else 'FFFFFF'))
            p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.08
            p.paragraph_format.keep_with_next=False
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER if widths[i]<0.8 else WD_ALIGN_PARAGRAPH.LEFT
            run=p.add_run(value); run.font.size=Pt(10.3); run.font.color.rgb=RGBColor.from_string('FFFFFF' if row_index==0 else '000000'); run.bold=row_index==0
    after=doc.add_paragraph(); after.paragraph_format.space_after=Pt(6); after.paragraph_format.space_before=Pt(0); after.paragraph_format.line_spacing=1
    after.paragraph_format.keep_with_next=True
    after.add_run().font.size=Pt(2)

def create_document():
    d=Document(); sec=d.sections[0]
    sec.page_width=Inches(8.5); sec.page_height=Inches(11)
    sec.top_margin=Inches(.62); sec.bottom_margin=Inches(.62)
    sec.left_margin=Inches(.8); sec.right_margin=Inches(.8)
    sec.footer_distance=Inches(.28)
    styles=d.styles
    for name in ['Normal','Title','Subtitle','Heading 1','Heading 2','List Bullet','List Number','Caption']:
        st=styles[name]; st.font.name='Arial'; st.font.color.rgb=RGBColor(0,0,0)
        rpr=st.element.get_or_add_rPr()
        for x in list(rpr):
            if x.tag==qn('w:color') and x.get(qn('w:themeColor')): x.attrib.pop(qn('w:themeColor'))
    normal=styles['Normal']; normal.font.size=Pt(11)
    normal.paragraph_format.space_after=Pt(7); normal.paragraph_format.line_spacing=1.13
    normal.paragraph_format.widow_control=True
    for name,size,before,after in [('Title',23,0,10),('Subtitle',13,0,10),('Heading 1',18,0,12),('Heading 2',12.4,10,5)]:
        st=styles[name]; st.font.size=Pt(size); st.font.bold=name!='Subtitle'
        st.paragraph_format.space_before=Pt(before); st.paragraph_format.space_after=Pt(after)
        st.paragraph_format.keep_with_next=True
    for name in ['List Bullet','List Number']:
        styles[name].paragraph_format.space_after=Pt(5)
        styles[name].paragraph_format.line_spacing=1.1
    # Remove the default template's title rule and other paragraph border residue.
    for border in list(styles.element.iter(qn('w:pBdr'))):
        border.getparent().remove(border)
    styles['Subtitle'].font.italic=False
    numbering=d.part.numbering_part.element
    aid=max([int(x.get(qn('w:abstractNumId'))) for x in numbering.findall(qn('w:abstractNum'))]+[-1])+1
    nid=max([int(x.get(qn('w:numId'))) for x in numbering.findall(qn('w:num'))]+[0])+1
    abstract=OxmlElement('w:abstractNum'); abstract.set(qn('w:abstractNumId'),str(aid))
    level=OxmlElement('w:lvl'); level.set(qn('w:ilvl'),'0')
    for tag,value in [('start','1'),('numFmt','bullet'),('lvlText','•'),('lvlJc','left'),('suff','tab')]:
        e=OxmlElement('w:'+tag); e.set(qn('w:val'),value); level.append(e)
    ppr=OxmlElement('w:pPr'); tabs=OxmlElement('w:tabs'); tab=OxmlElement('w:tab')
    tab.set(qn('w:val'),'num'); tab.set(qn('w:pos'),'300'); tabs.append(tab); ppr.append(tabs)
    ind=OxmlElement('w:ind'); ind.set(qn('w:left'),'300'); ind.set(qn('w:hanging'),'300'); ppr.append(ind)
    level.append(ppr); abstract.append(level); numbering.append(abstract)
    num=OxmlElement('w:num'); num.set(qn('w:numId'),str(nid))
    reference=OxmlElement('w:abstractNumId'); reference.set(qn('w:val'),str(aid)); num.append(reference); numbering.append(num)
    d.core_properties.title='Mahindra Dealership Current State Process Analysis'
    d.core_properties.subject='Business Analyst Step 2'
    d.core_properties.author='Yash Bodhare'
    d.core_properties.keywords='Mahindra, Business Analyst, current process, handoff, validation'
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=footer.add_run('BA Step 2  |  '); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string('555555')
    f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE')
    fr=OxmlElement('w:r'); fpr=OxmlElement('w:rPr'); size=OxmlElement('w:sz'); size.set(qn('w:val'),'17'); fpr.append(size); fr.append(fpr)
    value=OxmlElement('w:t'); value.text='1'; fr.append(value); f.append(fr); footer._p.append(f)
    for n,blocks in enumerate(pages):
        if n: d.add_page_break()
        for block in blocks:
            kind=block[0]
            if kind=='diagram':
                p=d.add_paragraph()
                p.paragraph_format.space_after=Pt(7)
                p.add_run().add_picture(str(STEP/block[1]),width=Inches(block[2]))
                continue
            if kind=='table': table(d,*block[1:]); continue
            if kind=='link':
                p=d.add_paragraph();p.paragraph_format.space_after=Pt(8)
                hyperlink=OxmlElement('w:hyperlink')
                hyperlink.set(qn('r:id'),d.part.relate_to(block[2],RT.HYPERLINK,is_external=True))
                run=OxmlElement('w:r');pr=OxmlElement('w:rPr')
                color=OxmlElement('w:color');color.set(qn('w:val'),'1F4E79');pr.append(color)
                size=OxmlElement('w:sz');size.set(qn('w:val'),'19');pr.append(size)
                underline=OxmlElement('w:u');underline.set(qn('w:val'),'single');pr.append(underline)
                run.append(pr);text=OxmlElement('w:t');text.text=block[1];run.append(text)
                hyperlink.append(run);p._p.append(hyperlink)
                continue
            if kind in ('bullets','numbered','definitions'):
                for index,item in enumerate(block[1],1):
                    p=d.add_paragraph(style='Normal')
                    if kind=='numbered':
                        p.add_run(f'{index}  {item[0]}').bold=True
                        p.add_run('\n'+item[1]); p.paragraph_format.space_after=Pt(10)
                    elif kind=='definitions':
                        p.add_run(item[0]+'. ').bold=True; p.add_run(item[1]); p.paragraph_format.space_after=Pt(4)
                        for run in p.runs: run.font.size=Pt(10.3)
                    else:
                        p.paragraph_format.left_indent=Pt(15)
                        p.paragraph_format.first_line_indent=Pt(-15)
                        p.paragraph_format.space_after=Pt(5)
                        p.paragraph_format.tab_stops.add_tab_stop(Pt(15))
                        numpr=OxmlElement('w:numPr')
                        ilvl=OxmlElement('w:ilvl'); ilvl.set(qn('w:val'),'0'); numpr.append(ilvl)
                        numref=OxmlElement('w:numId'); numref.set(qn('w:val'),str(nid)); numpr.append(numref)
                        p._p.get_or_add_pPr().append(numpr)
                        p.add_run(item)
                continue
            st={'title':'Title','subtitle':'Subtitle','h1':'Heading 1','h2':'Heading 2'}.get(kind,'Normal')
            p=d.add_paragraph(block[1],style=st)
            if kind in ('meta','source'):
                for r in p.runs: r.font.size=Pt(9.3 if kind=='meta' else 9.2)
                p.paragraph_format.space_after=Pt(5 if kind=='meta' else 3)
                p.paragraph_format.line_spacing=1.07
    for border in list(d.element.iter(qn('w:pBdr'))):
        border.getparent().remove(border)
    d.save(STEP/(NAME+'.docx'))


if __name__=='__main__':
    create_document()
    print(STEP/(NAME+'.docx'))
