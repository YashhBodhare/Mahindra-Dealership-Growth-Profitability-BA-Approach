"""Build the proposed future-state report, maps and linked operating registers.

Requires python-docx and PyMuPDF. Writes only the future-state deliverable.
Existing source records, requirements and review statuses remain unchanged.
"""
from pathlib import Path
import csv,json,hashlib,html,xml.etree.ElementTree as ET
import fitz
from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

STEP=Path(__file__).resolve().parents[1];PROJECT=STEP.parents[1]
NAME='Mahindra_Dealership_Future_State_Process_Design'
for folder in ['data','docs','diagrams','registers','templates','validation']:(STEP/folder).mkdir(exist_ok=True)
def readcsv(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def put(path,text):(STEP/path).write_text(text.rstrip()+'\n',encoding='utf-8')
def csvwrite(path,rows,headers=None):
 with (STEP/path).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=headers or list(rows[0]));w.writeheader();w.writerows(rows)

REQS=readcsv(PROJECT/'ba/step-03/registers/candidate_requirements.csv')
OLD_Q=readcsv(PROJECT/'ba/step-03/registers/validation_questions.csv')
OLD_AC=readcsv(PROJECT/'ba/step-03/registers/acceptance_examples.csv')
DIAG=json.loads((PROJECT/'bdm/step-04/data/diagnosis.json').read_text())
CRM=json.loads((PROJECT/'bdm/step-03/data/crm_sample.json').read_text())
SOURCES=readcsv(PROJECT/'ba/step-03/registers/source_register.csv')
for s in SOURCES:s['use_in_future_state']=s.pop('use_in_step_03')
for row in [
 ['E17','Candidate requirements','ba/step-03/registers/candidate_requirements.csv','Candidate needs; business agreement pending','Preserve all 14 IDs and map proposed process coverage'],
 ['E18','Working rules','ba/step-03/registers/business_rules.csv','Source-defined rules; business confirmation pending','Identify operating conditions and unresolved parameters'],
 ['E19','Draft acceptance examples','ba/step-03/registers/acceptance_examples.csv','Ten draft examples; not executed','Link proposed behavior to observable review examples'],
 ['E20','Requirements validation questions','ba/step-03/registers/validation_questions.csv','Twenty open questions; no recorded answers','Retain the review dependencies and decision authority questions'],
 ['E21','Gap analysis and requirements discovery','ba/step-03/docs/gap_analysis_and_requirements_discovery.md','Version 1.1; requirements and causes under review','Use the professional problem, scope and evidence interpretation'],
]:SOURCES.append(dict(zip(['source_id','source_name','project_path','evidence_status','use_in_future_state'],row)))
csvwrite('registers/source_register.csv',SOURCES)
snap=STEP/'data/source_snapshot.json'
if not snap.exists():put('data/source_snapshot.json',json.dumps({'purpose':'Evidence snapshot for proposed future-state design version 1.0','files':[{'source_id':s['source_id'],'path':s['project_path'],'sha256':hashlib.sha256((PROJECT/s['project_path']).read_bytes()).hexdigest()} for s in SOURCES]},indent=2))

PROCESS_ROWS=[
 ['F01','Match the purchase intent and assign ownership','Sales consultant; sales manager assigns a substitute','New or repeated enquiry','Match customer and purchase intent; retain original timestamp and source; assign one accountable sales owner and verify contact permission.','Linked IDs, owner and contact-permission status','P01','FR01;SR01;SR02','A01;A03'],
 ['F02','Attempt contact and record the outcome','Sales consultant','Permitted contact with an assigned owner','Record actual first attempt separately from a conversation and a scheduled task; measure response against the validated staffed-time calendar.','Attempt timestamp and outcome; conversation evidence when it occurs','P02','FR02;SR01','A02;A03'],
 ['F03','Qualify needs and establish vehicle fit','Sales consultant with customer and test-drive coordinator','Substantive conversation','Confirm needs, budget, configuration and purchase timing. Record test-drive attendance or a permitted skip reason; record later timing or loss when appropriate.','Qualified needs and drive outcome or permitted skip; customer decision evidence','P03;P04','SR01;FR03','A04'],
 ['F04','Issue or reconfirm current quotation terms','Sales consultant with authorized commercial reviewer','Customer considering a priced offer','Verify exact configuration, itemized terms and validity. Reissue expired or changed terms through the agreed authority and retain prior versions.','Current quote ID, version, configuration, validity and authorization evidence','P05','FR04;SR01','A05'],
 ['F05','Record the customer decision','Sales consultant with customer','Offer reviewed or buying plans change','Record proceed, later timing, decline or unresolved decision. Revalidate terms before accepting a booking. Later timing retains a permitted next action; loss has a reason and date.','Decision and next task, Nurture timing, or Lost date and reason','P03;P06','SR01;FR03;FR04','A03;A05'],
 ['F06','Maintain the designated next action','Sales consultant; sales manager reviews exceptions','Eligible open opportunity, completed task or changed customer timing','Keep one designated open task with owner, due date and purpose. Complete tasks with evidence and agree the replacement or valid closure. Preserve due-date and ownership changes.','Relevant next-action ID and task history; missing or overdue exception when uncovered','P02;P03;P05;P06;P07;P10','FR03;SR01;SR02','A02;A03'],
 ['F07','Record the booking and delivery commitment','Sales consultant with finance and inventory owners','Customer accepts applicable terms and books','Link order, opportunity and quote. Record booking evidence and any original promise. Confirm feasibility with dependency owners; preserve the original and every revised promise.','Booked order, quote link, commitment basis and promise history','P07;P08;P09','FR05;SR03','A05'],
 ['F08','Confirm funding or payment readiness','Finance coordinator','Booking or earlier funding preparation','Verify the applicable funding or payment requirements. Record each outstanding item, evidence, responsible function and next review date.','Finance or payment status supported by evidence','P08','FR05;SR03','A05'],
 ['F09','Confirm allocation and vehicle readiness','Inventory and delivery coordinator','Requested configuration or booked order','Verify allocation, vehicle preparation and required documents. Record unresolved work independently of finance.','Allocation and readiness evidence, outstanding items and owner','P09','FR05;SR03','A05'],
 ['F10','Review delivery commitments and blockers','Sales manager with dependency owners','Pending readiness, a changed commitment or a promise past due','Review both funding and vehicle evidence, other dependencies and customer availability. Assign work and communicate a feasible commitment without erasing promise history.','Blocker review, accountable sales owner, dependency owners and communication evidence','P07;P08;P09;P10','FR05;FR06;SR02;SR03','A02;A05'],
 ['F11','Confirm handover and record delivery','Inventory and delivery coordinator with sales','Required dependencies resolved and customer available','Complete actual handover and retain evidence and actual date. Use the agreed authority to record Delivered or correct a stale status; readiness alone is insufficient.','Actual handover evidence and date; authorized status update','P10;P11','FR05;SR03','A05;A06'],
 ['F12','Reconcile financial completeness and history','Finance controller','Confirmed physical delivery or a financial correction','Reconcile required transaction inputs. Keep missing values distinct from zero and retain cancellation or reversal history. Preserve factual handover while financial reconciliation remains open.','Complete contribution or an explicit pending-finance item; retained event history','P07;P11','FR07;BR03;SR03','A06'],
 ['F13','Review all applicable exceptions','Sales manager with relevant process owners','Operational review or a newly identified issue','Retain all flags, count an opportunity once and assign one primary action. Review permissions, unanswered work, quotes and commitments using the agreed cadence and escalation rules.','Deduplicated work assignment with every remaining issue visible','P01;P02;P03;P05;P06;P07;P08;P09;P10;P11','FR06;SR02;BR02','A01;A02;A03'],
]
H=['future_process_id','activity','proposed_actor','trigger','proposed_action','completion_evidence','current_process_ids','candidate_requirement_ids','assumption_ids']
PROCESS=[dict(zip(H,row),status='Proposed for business review') for row in PROCESS_ROWS]
csvwrite('registers/future_process.csv',PROCESS)

ASSUMPTION_ROWS=[
 ['A01','Confirm the pilot boundary, role coverage and review authority','Sponsor and sales manager','Q01;Q15;Q19','Confirm accountable owners, substitutes and the authority to accept the design.'],
 ['A02','Confirm response, review and escalation settings','Sales manager and CRM administrator','Q03;Q04;Q13;Q16','Validate 30 staffed minutes, Monday–Saturday 10:00–19:00, holidays, seven-day stage review and exception-review cadence. No new escalation deadline is assigned.'],
 ['A03','Confirm contact permission and open-task eligibility','Sales manager and relevant permission owner','Q04;Q10','Agree enquiry permission separately from marketing opt-in, do-not-contact handling and internal reviews for restricted cases.'],
 ['A04','Confirm test-drive and qualification exceptions','Sales manager and test-drive coordinator','Q04;Q15','Agree when a drive may be skipped, the reason and authority, and how no-shows or changed buying plans are recorded.'],
 ['A05','Confirm quotation, booking, promise and handover evidence','Sales manager with finance and delivery owners','Q05;Q06;Q07;Q14','Agree current-term authorization, promise feasibility, cancellation and authorized handover/status corrections.'],
 ['A06','Agree delivery and financial-completeness separation','Finance controller with sales and delivery owners','Q05;Q08;Q09;Q12;Q14','Review the proposed separation of actual handover from financial completeness, including the reference Delivered entry rule, event reporting and reversals.'],
 ['A07','Confirm access and implementation feasibility','CRM administrator with process owners','Q02;Q10;Q14;Q16;Q20','Review existing tools, role permissions, change history, controlled migration and the effort needed before implementation selection.'],
]
ASSUMPTIONS=[dict(zip(['assumption_id','review_topic','proposed_owner','open_question_ids','confirmation_needed'],row),status='Open; design assumption for review',confirmed_by='',confirmed_date='') for row in ASSUMPTION_ROWS]
csvwrite('registers/design_assumptions.csv',ASSUMPTIONS)

CONTROL_ROWS=[
 ['C01','G01','5','F07;F08;F09;F10;F11','Separate funding, vehicle readiness, promise history and actual handover.','FR05;FR06','AC04;AC05','A05;A06'],
 ['C02','G02','4','F01;F02;F13','Use an actual first-attempt record; review routing, owner availability and staffed time.','FR02;FR06','AC02;AC10','A01;A02;A03'],
 ['C03','G03','7','F05;F06;F13','Maintain the designated open task with purpose, owner and due date.','FR03;FR06','AC03;AC06','A02;A03'],
 ['C04','G04','12','F06;F13','Review overdue work and preserve task changes and actual completion evidence.','FR03;FR06','AC06;AC09','A02;A03'],
 ['C05','G05','5','F04;F05;F13','Validate current offer terms independently of the next task; retain quote history.','FR04;FR06','AC03','A05'],
]
CONTROLS=[dict(zip(['control_id','gap_id','source_case_count','future_process_ids','proposed_control','candidate_requirement_ids','acceptance_example_ids','assumption_ids'],row),status='Proposed control; effectiveness unmeasured') for row in CONTROL_ROWS]
csvwrite('registers/gap_to_control.csv',CONTROLS)

DECISION_ROWS=[
 ['DT01','Permission unknown or routine contact restricted','Keep the record and verify the permission basis; suppress routine contact while restricted. Internal review can remain assigned.','Retain the justified stage; no automatic Lost outcome','F01;F13','FR01;FR02;FR03;FR06','A03'],
 ['DT02','No answer to an actual first attempt','Record the attempt outcome and next permitted attempt. A future task alone does not satisfy the attempt requirement.','New until a substantive conversation is recorded','F02;F06','FR02;FR03','A02;A03'],
 ['DT03','Customer wants to buy later or declines','Record Nurture timing and a permitted next contact, or Lost with date and reason. Do not create a second purchase intent for the same enquiry.','Nurture or Lost according to the evidenced decision','F03;F05;F06','FR01;FR03;SR01','A03'],
 ['DT04','Drive missed or a drive is not required','Record the appointment outcome. Rebook when appropriate; progress without a completed drive only under an agreed skip rule and recorded reason.','No false Test drive completed event','F03;F06','SR01;FR03','A04'],
 ['DT05','Quote expired, configuration changed or terms unclear','Reconfirm buying plans and obtain current authorized matched terms. Keep earlier versions and any independent task issue.','Do not treat an expired offer as current','F04;F05;F06','FR03;FR04','A05'],
 ['DT06','Booked but one or more delivery dependencies are unresolved','Keep Booked; record all blockers and owners; review feasible dates and customer communication. Preserve original promises.','Booked with dependency evidence','F07;F08;F09;F10','FR05;FR06','A05'],
 ['DT07','Finance and allocation ready but handover unconfirmed','Verify actual handover records, other preparation and customer position. Record a specific next action.','Booked until actual handover is established','F10;F11;F06','FR05;FR03','A05'],
 ['DT08','Actual handover confirmed but financial input missing','Preserve physical delivery and its date; flag financial reconciliation. Never replace an unknown amount with zero. Review the reference entry-rule change before implementation.','Proposed Delivered with a separate financial-completeness flag','F11;F12','FR05;FR07;BR03','A06'],
 ['DT09','Booking cancelled before handover','Record cancellation date and reason, link the order to Lost, retain the original booking and enquiry cohort, and reconcile any reversal.','Order Cancelled; opportunity Lost; no delivered outcome','F05;F07;F12','FR05;FR07;BR03','A05;A06'],
]
DECISIONS=[dict(zip(['decision_rule_id','condition','proposed_response','stage_or_record_effect','future_process_ids','candidate_requirement_ids','assumption_ids'],row),status='Proposed rule; business confirmation pending') for row in DECISION_ROWS]
csvwrite('registers/exception_decisions.csv',DECISIONS)

COVERAGE={
 'BR01':('F02;F03;F04;F05;F06;F07;F08;F09;F10;F11;F12','Business outcome; no quantified improvement commitment',''),
 'BR02':('F01;F06;F10;F13','Visibility and accountable operating review','AC09'),
 'BR03':('F11;F12;F13','Separate delivered outcomes, financial completeness and attributable costs','AC07;AC08'),
 'SR01':('F01;F02;F03;F04;F05;F06','Current customer intent, contact and applicable terms','AC02;AC03'),
 'SR02':('F01;F06;F10;F13','One accountable primary action with all exceptions retained','AC09'),
 'SR03':('F07;F08;F09;F10;F11;F12','Distinct readiness, handover and financial evidence','AC04;AC05;AC07'),
 'FR01':('F01;F03;F05','Stable identity, original enquiry time and repeat-contact linkage','AC01'),
 'FR02':('F02;F13','Attempt, conversation, task and calendar kept distinct','AC02;AC10'),
 'FR03':('F02;F03;F05;F06;F10;F13','Designated next task and missing or overdue work','AC03;AC06'),
 'FR04':('F04;F05;F13','Current quote and independent validity','AC03'),
 'FR05':('F07;F08;F09;F10;F11;F12','Readiness, promise history, handover and cancellation separated','AC04;AC05;AC08'),
 'FR06':('F06;F10;F13','All flags retained with one primary assignment per opportunity','AC03;AC09'),
 'FR07':('F11;F12','Missing versus zero financial inputs and retained event history','AC07;AC08'),
 'NFR01':('F01;F04;F06;F07;F11;F12;F13','Role permissions and reviewable changes; detailed parameters pending',''),
}
TRACE=[{'requirement_id':r['requirement_id'],'requirement_type':r['type'],'future_process_ids':COVERAGE[r['requirement_id']][0],'design_coverage':COVERAGE[r['requirement_id']][1],'acceptance_example_ids':COVERAGE[r['requirement_id']][2],'source_requirement_status':r['status'],'implementation_priority':r['implementation_priority'],'review_status':'Proposed design coverage; not requirement approval'} for r in REQS]
csvwrite('registers/requirements_coverage.csv',TRACE)

ROLE_ROWS=[
 ['Sales consultant','Maintain customer intent, actual contact, current quote and designated task. Coordinate the customer commitment.','Attempt and conversation records; quote link; next task; booking and communication evidence','F01;F02;F03;F04;F05;F06;F07','A01;A03;A05'],
 ['Sales manager','Assign or replace the accountable owner; review all exceptions and resolve competing work.','Recorded primary assignment, unresolved flags and review outcome','F01;F06;F10;F13','A01;A02'],
 ['Finance coordinator and controller','Confirm funding or payment evidence and reconcile financial completeness and reversals.','Dependency update, required inputs, pending-finance item and correction history','F08;F12','A05;A06'],
 ['Inventory and delivery coordinator','Confirm vehicle allocation, readiness and actual handover evidence.','Allocation, preparation, outstanding dependency and actual handover record','F09;F10;F11','A05'],
 ['CRM administrator','Assess configured records, permissions, change history and exception views in the selected tool.','Feasibility review and controlled configuration plan','F01;F02;F04;F06;F11;F12;F13','A07'],
 ['Sponsor and process owners','Review scope, business rules, authority, resources and acceptance of the proposed design.','Documented review outcome and conditions','F01;F07;F11;F13','A01;A05;A06;A07'],
 ['Data analyst and marketing lead','Validate comparable measures and model analysis; develop marketing proposals from findings.','Cohort and financial definitions, model analysis and evidence for campaign proposals','F12;F13','A06'],
]
ROLES=[dict(zip(['role','proposed_responsibility','handoff_evidence','future_process_ids','assumption_ids'],row),status='Proposed role coverage; named owners pending') for row in ROLE_ROWS]
csvwrite('registers/ownership_and_handoffs.csv',ROLES)

DATA_ROWS=[
 ['Customer and opportunity','Stable customer and intent IDs; original enquiry time and source; owner; permission and do-not-contact status','Retain original source and enquiry time; separate enquiry contact permission from marketing opt-in','F01;F13','FR01;NFR01'],
 ['Contact and task','Actual attempt time and outcome; conversation reference; designated task ID, purpose, owner, due date and completion','Preserve task changes; a scheduled task is not attempted contact','F02;F06;F13','FR02;FR03;NFR01'],
 ['Quotation','Current quote ID and version; exact configuration; itemized terms; validity; approval evidence','Retain prior versions and independent expiry status','F04;F05','FR04;NFR01'],
 ['Order and readiness','Booking date; original and revised promises; funding or payment state; allocation; required readiness evidence; blockers and owners','Keep finance, inventory and other dependencies distinct; retain promise changes','F07;F08;F09;F10','FR05;NFR01'],
 ['Handover and finance','Actual handover date and evidence reference; status-change authority; required financial inputs; completeness flag; reversal history','Record factual handover separately from financial completeness; preserve missing values and genuine zeros','F11;F12','FR05;FR07;NFR01'],
 ['Exception review','All applicable flags; one primary action; accountable owner; review record and escalation reason','Count each opportunity once without suppressing other issues; retain the original breach history','F13','FR06;NFR01'],
]
DATA=[dict(zip(['record_group','logical_information_needed','proposed_control','future_process_ids','candidate_requirement_ids'],row),implementation_status='Logical information requirement; no schema migration performed') for row in DATA_ROWS]
csvwrite('registers/data_and_control_requirements.csv',DATA)

METRIC_ROWS=[
 ['M01','Unattempted enquiries beyond the response target','Count eligible enquiries with no actual first-attempt record beyond the agreed staffed-time target','4 at the fixed sample cutoff','Keep current unanswered work separate from historical late-response breaches','F02;F13','BR02;FR02'],
 ['M02','Designated next-action exceptions','Count missing and overdue designated tasks separately for eligible open opportunities','7 missing; 12 overdue','Keep due-date history; rescheduling must not erase an earlier breach','F06;F13','BR02;FR03'],
 ['M03','Expired open quotations','Count open Quote sent cases with an expired current quote using the stated cutoff','5 at the fixed sample cutoff','A task update does not renew a quote; compare the same population and validity rule','F04;F13','FR04'],
 ['M04','Bookings past promised delivery','Count open booked orders past the stated promise without confirmed handover','5 at the fixed sample cutoff','Retain original and revised promises and report their bases separately','F07;F10;F11','FR05'],
 ['M05','Mature-cohort delivered conversion','Delivered within 30 days of original enquiry divided by enquiries observed for the complete 30 days','16 / 60 = 26.7%; 20 recent enquiries excluded','Retain lost and cancelled cases in the original enquiry denominator; agree actual handover/event alignment','F01;F11;F12','BR01;BR03;FR01;FR05'],
 ['M06','Delivered financial completeness and contribution','Report complete required financial inputs and contribution only on an explicit delivered population, with incomplete coverage disclosed','16 sample deliveries have complete inputs; contribution total ₹9.20 lakh; mean ₹57,500','Missing is unknown, not zero; contribution is not profit; include additional intervention costs in later benefit evaluation','F11;F12','BR03;FR07'],
]
METRICS=[dict(zip(['metric_id','measure','definition','source_baseline','interpretation_control','future_process_ids','candidate_requirement_ids'],row),target='To be agreed',post_change_actual='Not measured',baseline_as_of_ist=CRM['config']['as_of_ist']) for row in METRIC_ROWS]
csvwrite('registers/measurement_plan.csv',METRICS)

CASES=[
 {'opportunity_id':'OPP007','source_condition':'Quote sent, no designated next task, quote expired on 19 October','proposed_handling':'Confirm buying plans; assign a relevant task and independently obtain current authorized terms.','expected_distinction':'A valid task can clear G03 while G05 remains until current terms are established.','future_process_ids':'F04;F05;F06;F13','acceptance_example_ids':'AC03'},
 {'opportunity_id':'OPP005','source_condition':'Booked, finance Approved, stock Allocated, no actual handover date','proposed_handling':'Check actual handover evidence, other readiness work and customer availability; keep Booked until handover is established.','expected_distinction':'Readiness alone does not establish delivery; no stock or finance cause is assumed.','future_process_ids':'F10;F11;F06','acceptance_example_ids':'AC04'},
 {'opportunity_id':'OPP004','source_condition':'Booked, finance Documents pending and stock Allocation pending','proposed_handling':'Retain both dependencies and their owners, review feasibility and customer communication, and preserve the original promise.','expected_distinction':'A future task or revised promise does not make the earlier commitment satisfied.','future_process_ids':'F07;F08;F09;F10','acceptance_example_ids':'AC05'},
 {'opportunity_id':'OPP016','source_condition':'New, no first attempt at cutoff, future task at 11:00 on 28 November','proposed_handling':'Record a real permitted attempt when made and log its outcome separately from conversation and task status.','expected_distinction':'A future task is not an attempt; a later attempt resolves current work but does not erase the historical response breach.','future_process_ids':'F01;F02;F06;F13','acceptance_example_ids':'AC02;AC10'},
]
for c in CASES:c['status']='Illustrative design walkthrough; not executed'
put('data/case_walkthroughs.json',json.dumps({'as_of_ist':CRM['config']['as_of_ist'],'source_records_modified':False,'cases':CASES},indent=2))
put('data/design_status.json',json.dumps({'version':'1.0','status':'Proposed for business review','requirements_approved':0,'live_interviews_completed':0,'acceptance_tests_executed':0,'implementation_completed':False,'benefit_measured':False,'future_process_ids':[p['future_process_id'] for p in PROCESS],'assumption_ids':[a['assumption_id'] for a in ASSUMPTIONS],'open_question_ids':[q['question_id'] for q in OLD_Q]},indent=2))
csvwrite('templates/process_review.csv',[],['review_id','review_date','reviewer','role','authority_confirmed','future_process_ids','assumption_ids','evidence_reference','decision','conditions','condition_owner','next_review_date'])

def node(id,shape,x,y,w,h,lines,future_process_ids=''):
 return {'id':id,'shape':shape,'x':x,'y':y,'w':w,'h':h,'lines':lines,'future_process_ids':future_process_ids}
def edge(id,a,b,points,label='',label_x=None,label_y=None):
 return {'id':id,'from':a,'to':b,'points':points,'label':label,'label_x':label_x,'label_y':label_y}
MAPS=[
 {'id':'future_enquiry','name':'Enquiry and customer decision','width':820,'height':845,'nodes':[
 node('a1','box',240,10,340,65,['Sales','F01 Match intent and assign owner','Retain source and original time'],'F01'),
 node('permission','diamond',335,100,150,80,['Contact','permitted?'],'F01'),
 node('restricted','box',615,100,190,85,['Sales manager','F13 Review permission','No routine contact'],'F13'),
 node('a2','box',240,210,340,65,['Sales','F02 Log actual first attempt','Record the outcome'],'F02'),
 node('conversation','diamond',335,305,150,80,['Substantive','contact?'],'F02'),
 node('retry','box',15,300,190,90,['Sales','F06 Agree next','permitted attempt'],'F06'),
 node('a3','box',240,415,340,75,['Sales and customer','F03 Qualify needs and timing','Drive outcome or permitted skip'],'F03'),
 node('a4','box',240,520,340,70,['Sales and authorized reviewer','F04 Issue or reconfirm quote','Check configuration and validity'],'F04'),
 node('reprice','box',615,515,190,85,['Sales','Expired or changed','Reprice and review'],'F04'),
 node('decision','diamond',335,620,150,90,['F05 Customer','decision'],'F05'),
 node('later','box',15,620,190,90,['Sales','F06 Nurture','Permitted next date'],'F05;F06'),
 node('lost','box',615,620,190,90,['Sales','Lost','Date and reason'],'F05'),
 node('a7','box',240,750,340,70,['Sales','F07 Record booking and promise','Continue to the delivery map'],'F07')],
 'edges':[
 edge('e_a01','a1','permission',[(410,75),(410,100)]),
 edge('e_a02','permission','restricted',[(485,140),(615,140)],'No',550,128),
 edge('e_a03','permission','a2',[(410,180),(410,210)],'Yes',435,201),
 edge('e_a04','a2','conversation',[(410,275),(410,305)]),
 edge('e_a05','conversation','retry',[(335,345),(205,345)],'No',270,332),
 edge('e_a06','retry','a2',[(110,300),(110,242),(240,242)]),
 edge('e_a07','conversation','a3',[(410,385),(410,415)],'Yes',435,407),
 edge('e_a08','a3','a4',[(410,490),(410,520)]),
 edge('e_a09','a4','reprice',[(580,555),(615,555)]),
 edge('e_a10','reprice','a4',[(710,515),(710,503),(580,503),(580,535)]),
 edge('e_a11','a4','decision',[(410,590),(410,620)],'Current',454,609),
 edge('e_a12','decision','later',[(335,665),(205,665)],'Later',270,653),
 edge('e_a13','decision','lost',[(485,665),(615,665)],'Decline',550,653),
 edge('e_a14','decision','a7',[(410,710),(410,750)],'Book',436,737)]},
 {'id':'future_delivery','name':'Booking and confirmed delivery','width':820,'height':840,'nodes':[
 node('b7','box',240,10,340,70,['Sales','F07 Booked order and promise','Keep the same opportunity'],'F07'),
 node('cancel','box',15,10,190,90,['If customer cancels','Order Cancelled','Opportunity Lost','Keep date and reason'],'F05;F07;F12'),
 node('b8','box',35,135,340,80,['Finance coordinator','F08 Confirm funding or payment','Keep pending items and evidence'],'F08'),
 node('b9','box',445,135,340,80,['Inventory and delivery coordinator','F09 Confirm allocation','Vehicle readiness and documents'],'F09'),
 node('ready','diamond',335,260,150,90,['F10 Required','items ready?'],'F10'),
 node('blockers','box',615,255,190,105,['Sales and owners','Review every blocker','Owner and next date','Preserve promise'],'F10;F06'),
 node('b11','box',240,390,340,80,['Delivery coordinator and customer','F11 Complete actual handover','Retain dated evidence'],'F11'),
 node('handover','diamond',335,505,150,85,['Handover','confirmed?'],'F11'),
 node('booked','box',15,500,190,100,['Sales and delivery','Keep Booked','F06 Next action','Check actual status'],'F06;F10'),
 node('delivered','box',240,630,340,70,['Authorized sales and delivery roles','F11 Record Delivered','From actual handover evidence'],'F11'),
 node('b12','box',240,740,340,75,['Finance controller','F12 Reconcile financial inputs','Retain cancellations and reversals'],'F12'),
 node('missing','box',615,740,190,85,['Finance','Missing input','Owner and due date','Keep actual delivery'],'F12')],
 'edges':[
 edge('e_b01','b7','cancel',[(240,45),(205,45)]),
 edge('e_b02','b7','b8',[(410,80),(410,110),(205,110),(205,135)]),
 edge('e_b03','b7','b9',[(410,80),(410,110),(615,110),(615,135)]),
 edge('e_b04','b8','ready',[(205,215),(205,240),(410,240),(410,260)]),
 edge('e_b05','b9','ready',[(615,215),(615,240),(410,240),(410,260)]),
 edge('e_b06','ready','blockers',[(485,305),(615,305)],'No',550,293),
 edge('e_b07','blockers','b7',[(805,305),(815,305),(815,45),(580,45)]),
 edge('e_b08','ready','b11',[(410,350),(410,390)],'Yes',435,377),
 edge('e_b09','b11','handover',[(410,470),(410,505)]),
 edge('e_b10','handover','booked',[(335,547),(205,547)],'No',270,535),
 edge('e_b11_return','booked','ready',[(110,500),(110,305),(335,305)]),
 edge('e_b12','handover','delivered',[(410,590),(410,630)],'Yes',435,617),
 edge('e_b13','delivered','b12',[(410,700),(410,740)]),
 edge('e_b14','b12','missing',[(580,778),(615,778)])]},
]
# Widen decisions for legible wrapped labels and keep edge anchors on their borders.
for m in MAPS:
 for n in m['nodes']:
  if n['shape']!='diamond':continue
  left,right=n['x'],n['x']+n['w'];n['x']-=15;n['w']+=30
  for e in m['edges']:
   for key,index in [('from',0),('to',-1)]:
    if e[key]!=n['id']:continue
    x,y=e['points'][index]
    if x==left:x-=15
    elif x==right:x+=15
    e['points'][index]=(x,y)
put('data/process_model.json',json.dumps({'notation':'Activity and decision flow with role labels','status':'Proposed for business review','maps':MAPS},indent=2))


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
   ET.SubElement(svg,'polygon',dict(attrs,points=f'{x+w/2},{y} {x+w},{y+h/2} {x+w/2},{y+h} {x},{y+h/2} {x+w/2},{y}'))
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
  shape='shape=rhombus' if n['shape']=='diamond' else 'shape=rectangle;rounded=1;arcSize=10'
  value='<div>'+ '<br>'.join(html.escape(x) for x in n['lines'])+'</div>'
  c=ET.SubElement(root,'mxCell',{'id':n['id'],'value':value,'style':f'{shape};whiteSpace=wrap;html=1;fillColor=#F4F7F9;strokeColor=#AAB9C4;fontColor=#111111;fontFamily=Arial;fontSize=17;align=center;verticalAlign=middle;','vertex':'1','parent':'1'})
  ET.SubElement(c,'mxGeometry',{'x':str(n['x']),'y':str(n['y']),'width':str(n['w']),'height':str(n['h']),'as':'geometry'})
 for e in m['edges']:
  c=ET.SubElement(root,'mxCell',{'id':e['id'],'value':e['label'],'style':'edgeStyle=none;rounded=0;html=1;endArrow=block;endFill=1;strokeColor=#284C67;fontColor=#284C67;fontSize=16;','edge':'1','parent':'1','source':e['from'],'target':e['to']});g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
  points=ET.SubElement(g,'Array',{'as':'points'})
  for x,y in e['points'][1:-1]:ET.SubElement(points,'mxPoint',{'x':str(x),'y':str(y)})
ET.indent(mxfile);(STEP/'diagrams/Mahindra_Dealership_Future_State_Process_Maps.drawio').write_bytes(ET.tostring(mxfile,encoding='utf-8',xml_declaration=True))

pages=[
[
 ('title','Mahindra Dealership Future State Process Design'),
 ('subtitle','Proposed Enquiry to Delivery Process'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0'),
 ('meta','For dealership sales, finance, inventory and delivery stakeholders'),
 ('p','The proposed process gives each purchase opportunity an accountable owner, a relevant next action and a clear evidence trail from first contact to delivery. It addresses the recorded gaps through defined responsibilities and controls. Business rules and implementation choices remain subject to review.'),
 ('h2','Problem statement'),
 ('p','The sample contains enquiries with no recorded first attempt, missing or overdue follow-up tasks, expired quotations and bookings past their promised delivery dates. These issues can leave customer decisions and delivery commitments unattended. Their causes require confirmation through records and stakeholder review.'),
 ('h2','Business objective'),
 ('p','Improve completed vehicle sales while protecting dealer contribution and earnings. The illustrative business context covers four Mumbai–Thane outlets, 900 deliveries against a plan of 1,080, and ₹3.60 crore profit before tax over three months. These group figures are separate from the detailed enquiry sample. [E01]'),
 ('h2','Design objective and scope'),
 ('p','Define the proposed XUV 3XO enquiry-to-delivery process for one pilot operating unit. Show the roles, decisions, evidence, exceptions and measurements needed to address the five recorded gaps. Detailed model and cost comparison belongs to Data Analysis; marketing proposals use validated findings.'),
 ('h2','Reading the process references'),
 ('definitions',[
 ('OPP','A customer purchase opportunity. OPP007 identifies purchase enquiry 007; it is not a vehicle model or process activity.'),
 ('P and F','P01 to P11 identify the current-process reference activities. F01 to F13 identify activities in this proposed future process.'),
 ('G and requirements','G identifies a recorded gap. BR, SR, FR and NFR identify candidate business, stakeholder, functional and nonfunctional requirements.'),
 ('AC A and E','AC identifies a draft acceptance example, A a design assumption for review and E an evidence source. AS IS means the current process; TO BE means the proposed future process.'),
 ]),
 ('source','Status: proposed for business review. The current-process reference and 14 candidate requirements remain unapproved. The maps are activity and decision flows with role labels. [E17, E20, E21]'),
],
[
 ('h1','Process changes and their purpose'),
 ('p','The fixed sample cutoff is 28 November 2026 at 00:00 IST. The five gap categories contain 33 issue flags across 26 distinct opportunities; a single case can carry several issues. The design keeps every issue visible while assigning one primary action. [E05, E06]'),
 ('table',['Gap and sample cases','Proposed change','Main activities'],[
 ['G01  5 overdue bookings','Separate dependencies, promise history and actual handover; review apparently ready bookings.','F07 to F11'],
 ['G02  4 unattempted enquiries','Record actual first contact attempts and review ownership against an agreed response calendar.','F01, F02, F13'],
 ['G03  7 missing next actions','Maintain a designated open task with a clear purpose, owner and due date.','F05, F06, F13'],
 ['G04  12 overdue next actions','Review overdue work using actual contact and completion evidence; retain task changes.','F06, F13'],
 ['G05  5 expired open quotations','Check current matched terms independently of task status and retain quote history.','F04, F05, F13'],
 ],[1.4,4.0,1.5]),
 ('h2','Process controls before tool selection'),
 ('p','Sales maintains the customer record and next action. Finance and inventory provide their own readiness evidence. The sales manager reviews uncovered work and commitments. These responsibilities can be assessed using existing tools before selecting configuration changes or additional automation.'),
 ('p','Reminders alone cannot establish customer intent, refresh quotation terms or prove handover. The proposed workflow combines recording controls with review by the people responsible for the work.'),
 ('h2','Business rules requiring agreement'),
 ('p','The response calendar, exception-review cadence, permission rules, test-drive exceptions and status-change authority require confirmation. The design also proposes separating actual handover from financial completeness; that change needs explicit finance and process-owner review. [A01 to A07]'),
],
[
 ('h1','Enquiry and customer decision'),
 ('p','Boxes show activities and diamonds show decisions. The principal path follows permitted contact, qualification, current quotation terms and the customer decision. F06 maintains the next action; F13 supports exception review throughout.'),
 ('diagram','diagrams/future_enquiry.png',6.9),
 ('source','Later timing or a decline can be recorded at any customer conversation. A missed drive requires its actual outcome; a skipped drive requires an agreed exception rule. Quote renewal is independent of the next task. Restricted contact resumes only after permission is validated. [A03, A04, A05]'),
],
[
 ('h1','Booking and confirmed delivery'),
 ('p','Finance and vehicle readiness are checked independently and reviewed together. Preparation may begin before booking. A customer cancellation can occur while the order is still open; retain its date, reason and history.'),
 ('diagram','diagrams/future_delivery.png',6.9),
 ('source','A promise, approved finance and allocated stock do not establish actual delivery. The proposed separation of handover from financial completeness requires review of the reference Delivered entry rule. Missing finance inputs remain a separate reconciliation issue. [A05, A06]'),
],
[
 ('h1','Customer decisions and exception handling'),
 ('p','Record the outcome supported by the customer interaction or operating evidence. The same purchase intent retains its original enquiry timestamp and source. Repeated contact does not create an additional enquiry.'),
 ('table',['Condition','Proposed response','Record effect'],[
 ['Permission unclear or restricted','Verify the permission basis and assign an internal review where needed. Suppress routine contact while restricted.','Retain the record; no automatic loss.'],
 ['Attempt made but no answer','Log the actual attempt and its outcome; agree the next permitted attempt.','Remain New until substantive conversation.'],
 ['Customer plans to buy later','Record the buying horizon and permitted next contact. Review whether the configuration remains relevant.','Nurture with an appropriate next action.'],
 ['Customer declines or no suitable fit','Record the loss date, reason and supporting explanation.','Lost; routine chasing stops.'],
 ['Drive missed or not required','Record attendance or no-show accurately. Rebook when appropriate; apply a skip only under an agreed rule.','No false completed-drive event.'],
 ['Current quote expired or changed','Reconfirm buying plans and obtain current authorized terms for the exact configuration.','Retain quote history and other issues.'],
 ],[1.55,3.65,1.7]),
 ('h2','Booking and cancellation'),
 ('p','A booking links the same opportunity to the accepted quote and order evidence. Finance and allocation may still be pending. Record the basis and feasibility of the delivery commitment with dependency owners. A cancellation before handover retains the booking event and original enquiry cohort, and records the order as Cancelled and opportunity as Lost.'),
 ('source','The detailed decision register contains DT01 to DT09, including readiness, missing financial inputs and cancellation. All operating rules remain proposed for review.'),
],
[
 ('h1','Follow up and quotation controls'),
 ('h2','Maintain a meaningful next action'),
 ('p','The designated task identifies the next customer decision or delivery action, its owner and due date. When a task is completed, record the outcome and agree a replacement for an eligible open opportunity, or record the justified terminal outcome. An unrelated task does not provide follow-up coverage.'),
 ('p','Keep the original due date and later changes reviewable. A rescheduled task may change the current workload, but it must not erase an earlier missed commitment. Contact restrictions require an internal review route rather than an automatic sales-contact task.'),
 ('h2','Keep quote validity independent'),
 ('p','Retain the current quote reference, exact configuration, terms, validity and authorized changes. A new task does not renew an expired offer. Before a booking decision, confirm that the applicable quote still matches the requested vehicle and buying terms.'),
 ('table',['Record','Evidence needed','Independent check'],[
 ['Contact','Actual attempt timestamp and outcome; conversation evidence when it occurs.','Future task is not an attempt.'],
 ['Next action','Task ID, purpose, owner, due date, status and completion history.','Task completion does not close the sale.'],
 ['Quotation','Current version, configuration, itemized terms, validity and authority.','Task changes do not renew terms.'],
 ],[1.0,3.85,2.05]),
 ('h2','OPP007 and OPP016'),
 ('p','OPP007 has no designated task and an expired quote. Under the proposal, adding a valid task can resolve the missing-action issue while the expired-quote issue remains. Sales must still establish current terms and confirm buying plans.'),
 ('p','OPP016 has a future task but no recorded first attempt at the cutoff. A later actual attempt can resolve the unanswered work; its timestamp still shows whether the original response target was missed. Neither example changes the source sample. [AC02, AC03, AC10]'),
],
[
 ('h1','Delivery evidence and financial reconciliation'),
 ('h2','Review every delivery dependency'),
 ('p','Finance confirms the applicable funding or payment requirements. Inventory and delivery confirm allocation, preparation and required documentation. The sales owner coordinates the customer commitment. Record each outstanding dependency with its responsible function and next review date.'),
 ('p','If the promise is past due or feasibility changes, review the cause and communicate a supported commitment. Retain the original promise, revisions and communication history. A future task or revised date does not make the original promise satisfied.'),
 ('h2','OPP004 and OPP005'),
 ('p','OPP004 has finance documents and vehicle allocation pending. Both dependencies remain visible; each function supplies its evidence. The review must also consider any other outstanding work and customer availability.'),
 ('p','OPP005 has Approved finance and Allocated stock but no actual handover date. Verify the handover record, preparation, documentation and customer position. Keep Booked until actual handover is established. Readiness alone cannot create a delivered outcome. [AC04, AC05]'),
 ('h2','Confirm physical delivery separately from financial completeness'),
 ('p','The reference stage rules combine delivery evidence and complete finance inputs at Delivered entry. The proposed design records confirmed physical handover and its actual date independently, while finance reconciles missing inputs through a separate completeness flag. This is a proposed control change requiring agreement under A06; the reference rules are preserved.'),
 ('p','An unknown financial amount remains missing; a legitimate zero stays numeric. Reconcile complete delivered contribution on its stated basis and disclose incomplete coverage. Preserve booking, cancellation and reversal history without silently changing the original enquiry cohort. [AC07, AC08]'),
 ('source','Vehicle selling price, dealer contribution and dealership profit are different measures. Detailed cost and earnings comparison remains in Data Analysis; this design does not estimate an achieved financial benefit.'),
],
[
 ('h1','Ownership and handoff evidence'),
 ('p','One sales owner remains accountable for the customer opportunity. Finance, inventory and delivery own the evidence for their work. A manager review assigns a primary action without hiding other unresolved issues. Named owners and substitutes require confirmation.'),
 ('table',['Role','Proposed responsibility','Handoff evidence'],[
 ['Sales consultant','Maintain intent, actual contact, quote, next action and customer commitment.','Linked records, dated outcomes and communication.'],
 ['Sales manager','Assign coverage and review all exceptions and competing work.','Primary assignment and review outcome.'],
 ['Finance roles','Confirm funding or payment; reconcile financial completeness and reversals.','Dependency evidence and required inputs.'],
 ['Inventory and delivery','Confirm allocation, readiness and actual handover.','Readiness record and dated handover evidence.'],
 ['CRM administrator','Assess records, role permissions, change history and exception views.','Feasibility and configuration review.'],
 ['Sponsor and process owners','Review scope, rules, authority, resources and acceptance.','Recorded review outcome and conditions.'],
 ['Data analyst and marketing','Validate measures and model findings; develop evidence-based proposals.','Comparable analysis and campaign rationale.'],
 ],[1.25,3.6,2.05]),
 ('h2','Record controls'),
 ('p','Use stable links between customer, purchase opportunity, activities, designated task, current quote and order. Retain original timestamps and reviewable changes to ownership, due dates, quote terms, promises, handover and financial inputs. Limit sensitive changes to the agreed roles.'),
 ('p','The data register describes logical information needs. It is not an implemented database schema or a completed CRM configuration. Access roles, retention, audit detail and implementation feasibility remain review topics. [NFR01, A07]'),
],
[
 ('h1','Requirements coverage and measurement'),
 ('p','The design maps all 14 candidate requirements to proposed activities. BR and SR needs express the business outcome and stakeholder work; the functional and quality controls below support them. Requirements and implementation priorities remain under review.'),
 ('table',['ID','Proposed coverage','Review example'],[
 ['FR01','F01, F03, F05  Stable intent and original record links.','AC01'],
 ['FR02','F02, F13  Actual attempt, conversation and response clock.','AC02, AC10'],
 ['FR03','F02, F03, F05, F06, F10, F13  Relevant next task and exceptions.','AC03, AC06'],
 ['FR04','F04, F05, F13  Current matched quote and independent validity.','AC03'],
 ['FR05','F07 to F12  Commitments, readiness, handover and cancellation.','AC04, AC05, AC08'],
 ['FR06','F06, F10, F13  Every issue visible; one primary assignment.','AC03, AC09'],
 ['FR07','F11, F12  Financial completeness and retained event history.','AC07, AC08'],
 ['NFR01','Role access and reviewable changes across sensitive records.','Parameters pending.'],
 ],[.8,4.55,1.55]),
 ('h2','Measure the same population and time basis'),
 ('p','Track first-attempt exceptions, missing and overdue tasks, expired quotes, overdue delivery promises and mature-cohort delivered conversion. The source baseline is 16 deliveries from 60 enquiries observed for a complete 30 days: 26.7%. Twenty recent enquiries are excluded from that denominator.'),
 ('p','The 16 sample deliveries have ₹9.20 lakh contribution, averaging ₹57,500. This is separate from the group scenario and any future intervention cost. Keep current work counts separate from historical breaches, and disclose missing financial coverage. Targets require agreement; post-change results have not been measured.'),
 ('source','The coverage register links all 14 needs to activities and draft acceptance examples. The measurement plan defines six measures and their interpretation. Acceptance examples remain Not executed; no improvement result is recorded.'),
],
[
 ('h1','Design assumptions and transition requirements'),
 ('p','The following points require resolution before the proposal becomes an operating baseline. Seven design assumptions link the proposed operating choices to the 20 open validation questions.'),
 ('table',['ID','Review topic','Proposed review owner'],[
 ['A01','Pilot scope, role coverage and review authority.','Sponsor and sales manager'],
 ['A02','Response calendar, review cadence and escalation settings.','Sales manager and CRM administrator'],
 ['A03','Contact permission and open-task eligibility.','Sales manager and permission owner'],
 ['A04','Test-drive and qualification exceptions.','Sales manager and drive coordinator'],
 ['A05','Quote, booking, promise and handover evidence.','Sales, finance and delivery owners'],
 ['A06','Separate physical delivery from financial completeness.','Finance and process owners'],
 ['A07','Access, change history and implementation feasibility.','CRM administrator and process owners'],
 ],[.7,3.9,2.3]),
 ('h2','Controlled transition'),
 ('bullets',[
 'Review the current process and proposed maps with the responsible roles. Record evidence, corrections, the selected scope and review authority.',
 'Assess the existing tool, record links, owner coverage and changes needed. Reconcile original IDs, timestamps, tasks, quotes, bookings and promises before migration or configuration.',
 'Walk through normal and exception cases, including restricted contact, missing tasks, expired quotes, cancelled bookings and missing financial inputs. Agree acceptance evidence before testing.',
 'After design agreement, prepare proportionate formal requirements, role training and a controlled trial. Define observation periods, additional costs and evaluation rules before measuring results.',
 ]),
 ('h2','Review outcome'),
 ('p','Record agreement, requested changes or unresolved conditions with the authorized reviewers. Update affected requirements, rules, process references and acceptance examples together. Business review, implementation, User Acceptance Testing and benefit evaluation remain pending.'),
],
]

lines=[]
for blocks in pages:
 for block in blocks:
  kind=block[0]
  if kind in ('title','h1','h2'):lines +=[{'title':'# ','h1':'## ','h2':'### '}[kind]+block[1],'']
  elif kind=='subtitle':lines +=['**'+block[1]+'**','']
  elif kind=='table':lines +=['| '+' | '.join(block[1])+' |','|'+'|'.join(['---']*len(block[1]))+'|']+['| '+' | '.join(row)+' |' for row in block[2]]+['']
  elif kind=='diagram':lines +=['!['+Path(block[1]).stem.replace('_',' ')+'](../'+block[1]+')','']
  elif kind=='definitions':lines +=['**'+a+'.** '+b for a,b in block[1]]+['']
  elif kind=='bullets':lines +=['- '+text for text in block[1]]+['']
  else:lines +=[block[1],'']
put('docs/future_state_process_design.md','\n'.join(lines))
put('README.md','''# Future State Process Design

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: proposed for business review.** Candidate requirements, operating rules and implementation choices remain under review.

## Purpose

Define a proposed XUV 3XO enquiry-to-delivery process for one pilot operating unit serving Mumbai–Thane. The design addresses the five recorded gaps through clear ownership, next actions, current quotation terms, delivery evidence and exception review.

## Main deliverables

- [Future-state report](Mahindra_Dealership_Future_State_Process_Design.docx)
- [Readable analysis](docs/future_state_process_design.md)
- [Editable process maps](diagrams/Mahindra_Dealership_Future_State_Process_Maps.drawio)
- [Enquiry and customer-decision map](diagrams/future_enquiry.svg)
- [Booking and delivery map](diagrams/future_delivery.svg)

The maps use activities and decisions with role labels. F01 to F13 identify proposed activities; they are distinct from current-process P IDs and OPP customer records.

## Supporting registers

| Register | Coverage |
|---|---|
| [Future process](registers/future_process.csv) | Thirteen proposed activities with actors, triggers, evidence and traceability |
| [Gap to control](registers/gap_to_control.csv) | Five gaps linked to proposed controls and draft acceptance examples |
| [Exception decisions](registers/exception_decisions.csv) | Nine conditions covering permission, contact, buying plans, quotes, delivery and cancellation |
| [Requirements coverage](registers/requirements_coverage.csv) | All 14 candidate requirements mapped to proposed activities |
| [Ownership and handoffs](registers/ownership_and_handoffs.csv) | Proposed role responsibilities and evidence |
| [Data and controls](registers/data_and_control_requirements.csv) | Logical information needs; no schema migration performed |
| [Measurement plan](registers/measurement_plan.csv) | Six measures; targets and post-change actuals remain open |
| [Design assumptions](registers/design_assumptions.csv) | Seven review topics linked to the existing open questions |
| [Source register](registers/source_register.csv) | Exact paths, source uses and evidence status |

The [case walkthroughs](data/case_walkthroughs.json) explain proposed handling of OPP007, OPP005, OPP004 and OPP016 without editing source records. Use the blank [process review template](templates/process_review.csv) to record an actual review.

## Important design dependency

The reference Delivered rule combines physical delivery and complete finance inputs. The proposed design separates factual handover from financial completeness. Review this explicitly with finance and process owners under A06 before implementation; the earlier reference rule remains unchanged.

Detailed model and cost comparison remains in Data Analysis. Marketing proposals depend on validated findings. No deployment, executed acceptance test or measured benefit is recorded.

## Check and rebuild

From the project root:

```bash
python3 ba/future-state/scripts/validate_future_state.py
```

To rebuild with python-docx and PyMuPDF installed:

```bash
python3 ba/future-state/scripts/build_future_state.py
```

The builder writes only this deliverable. The source snapshot is frozen; deliberate source refreshes require review. Render and inspect every Word page after content changes.

[Return to Business Analysis](../README.md)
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
    d.core_properties.title='Mahindra Dealership Future State Process Design'
    d.core_properties.subject='Business Analysis Report'
    d.core_properties.author='Yash Bodhare'
    d.core_properties.keywords='Mahindra, Business Analysis, future state, process design'
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=footer.add_run('Future Process  |  '); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string('555555')
    f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE')
    fr=OxmlElement('w:r'); fpr=OxmlElement('w:rPr'); size=OxmlElement('w:sz'); size.set(qn('w:val'),'17'); fpr.append(size); fr.append(fpr)
    value=OxmlElement('w:t'); value.text='1'; fr.append(value); f.append(fr); footer._p.append(f)
    for n,blocks in enumerate(pages):
        if n: d.add_page_break()
        for block in blocks:
            kind=block[0]
            if kind=='diagram':
                p=d.add_paragraph();p.paragraph_format.space_after=Pt(7)
                run=p.add_run();run.add_picture(str(STEP/block[1]),width=Inches(block[2]))
                docpr=run._r.xpath('.//wp:docPr')[0]
                docpr.set('descr',Path(block[1]).stem.replace('_',' ')+' proposed activity and decision map')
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
