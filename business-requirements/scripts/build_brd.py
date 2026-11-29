"""Build the business requirements document and its linked review registers.

Requires python-docx. Writes only this BRD deliverable; source records,
candidate requirements, existing diagrams and prior reports are preserved.
"""
from pathlib import Path
import csv,json,hashlib,shutil
from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

STEP=Path(__file__).resolve().parents[1];PROJECT=STEP.parents[1]
NAME='Mahindra_Dealership_Business_Requirements_Document'
for directory in ['data','docs','registers','templates','validation']:(STEP/directory).mkdir(exist_ok=True)
def readcsv(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def put(path,text):(STEP/path).write_text(text.rstrip()+'\n',encoding='utf-8')
def csvwrite(path,rows,headers=None):
 with (STEP/path).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=headers or list(rows[0]));w.writeheader();w.writerows(rows)

REQ_PATH=PROJECT/'ba/step-03/registers/candidate_requirements.csv'
REQS=readcsv(REQ_PATH);R={r['requirement_id']:r for r in REQS}
STAKEHOLDERS=readcsv(PROJECT/'ba/step-01/registers/stakeholder_register.csv')
RULES=readcsv(PROJECT/'ba/step-03/registers/business_rules.csv')
ASSUMPTIONS=readcsv(PROJECT/'ba/future-state/registers/design_assumptions.csv')
QUESTIONS=readcsv(PROJECT/'ba/step-03/registers/validation_questions.csv')
METRICS=readcsv(PROJECT/'ba/future-state/registers/measurement_plan.csv')
FUTURE=readcsv(PROJECT/'ba/future-state/registers/requirements_coverage.csv');FUTURE_BY_R={r['requirement_id']:r for r in FUTURE}
SOURCES=readcsv(PROJECT/'ba/future-state/registers/source_register.csv')
for s in SOURCES:s['use_in_brd']=s.pop('use_in_future_state')
for row in [
 ['E22','Proposed future-process activities','ba/future-state/registers/future_process.csv','Version 1.0; business review pending','Link requirements to F01 to F13 activities'],
 ['E23','Future-design assumptions','ba/future-state/registers/design_assumptions.csv','A01 to A07 open','Carry operating decisions and dependencies into BRD review'],
 ['E24','Proposed requirements coverage','ba/future-state/registers/requirements_coverage.csv','Fourteen candidates mapped; not approved','Retain process and draft acceptance links'],
 ['E25','Proposed measurement plan','ba/future-state/registers/measurement_plan.csv','Targets unagreed; post-change results unmeasured','Preserve baseline and measurement definitions'],
 ['E26','Future-state process design','ba/future-state/docs/future_state_process_design.md','Version 1.0; proposed for business review','Business process context and transition dependencies'],
 ['E27','Logical data and control needs','ba/future-state/registers/data_and_control_requirements.csv','Logical requirements; no migration performed','Required information and record controls'],
 ['E28','Proposed exception decisions','ba/future-state/registers/exception_decisions.csv','Nine proposed conditions; review pending','Contact, buying, quotation, handover and cancellation boundaries'],
]:SOURCES.append(dict(zip(['source_id','source_name','project_path','evidence_status','use_in_brd'],row)))
csvwrite('registers/source_register.csv',SOURCES)
snapshot=STEP/'data/source_snapshot.json'
if not snapshot.exists():put('data/source_snapshot.json',json.dumps({'purpose':'BRD version 1.0 input evidence snapshot; refresh requires review','files':[{'source_id':s['source_id'],'path':s['project_path'],'sha256':hashlib.sha256((PROJECT/s['project_path']).read_bytes()).hexdigest()} for s in SOURCES]},indent=2))
# Keep the canonical wording, IDs and status unchanged in the BRD copy.
shutil.copy2(REQ_PATH,STEP/'registers/candidate_requirements.csv')
shutil.copy2(PROJECT/'ba/step-03/registers/business_rules.csv',STEP/'registers/business_rules.csv')
shutil.copy2(PROJECT/'ba/future-state/registers/design_assumptions.csv',STEP/'registers/design_assumptions.csv')

SCOPE_ROWS=[
 ['SC01','In scope','XUV 3XO purchase enquiries through booking and confirmed handover in one pilot operating unit','Business owner confirms the named unit, participants and operating boundary','BR01;BR02;SR01;SR02;SR03','A01'],
 ['SC02','In scope','Stable purchase-intent identity, source, sales ownership, actual contact and relevant next actions','Contact eligibility and response settings require review','FR01;FR02;FR03','A02;A03'],
 ['SC03','In scope','Current matched quotation terms, booking commitments, delivery dependencies and actual handover evidence','Quote authority, promise feasibility and handover rules require review','FR04;FR05','A05'],
 ['SC04','In scope','Exception visibility, financial completeness, retained event history and business measurement definitions','Separate physical delivery and financial completeness only after explicit agreement','FR06;FR07;BR03','A06'],
 ['SC05','In scope','Business access needs and reviewable changes to sensitive sales and finance records','Detailed roles, retention, availability and implementation feasibility remain to be specified','NFR01','A07'],
 ['SC06','Separate workstream','Detailed model performance, price, cost and profitability comparison','Data Analysis validates comparable models, periods, variants and financial definitions','BR03','A06'],
 ['SC07','Separate workstream','Audience, message, offer and paid-campaign design','Marketing proposals depend on validated customer and analytical findings','BR01','A01'],
 ['SC08','Outside this document','Selected vendor, screen design, physical schema, configuration, deployment and executed UAT','Detailed design and delivery follow agreed requirements and feasibility review','NFR01','A07'],
]
SCOPE=[dict(zip(['scope_id','boundary','coverage','qualification','requirement_ids','assumption_ids'],row),status='Proposed scope; business review pending') for row in SCOPE_ROWS]
csvwrite('registers/scope_boundaries.csv',SCOPE)

BC_ROWS=[
 ['BC01','Agree the outcome and evaluation basis','Define the eligible population, observation period, success target, delivered outcome, contribution basis and attributable additional costs before a benefit claim.','BR01;BR03','M05;M06','AC07;AC08','ST01;ST05;ST08','A01;A06'],
 ['BC02','Preserve identity and accountable exception review','Retain one opportunity per purchase intent, its original timestamp and source, every applicable issue flag and one accountable primary action.','BR02;SR02;FR01;FR06','M01;M02;M03;M04','AC01;AC09','ST02;ST07','A01;A03;A07'],
 ['BC03','Distinguish attempted contact from planned work','Record an actual first attempt and outcome separately from a substantive conversation or future task, using agreed response settings.','SR01;FR02','M01','AC02;AC10','ST02;ST03;ST07','A02;A03'],
 ['BC04','Keep a relevant next action and current terms','For eligible open cases, retain a designated task and independently validate the current quotation. Completing a task does not close the opportunity or renew an expired quote.','SR01;FR03;FR04','M02;M03','AC03;AC06','ST02;ST03;ST05','A02;A03;A05'],
 ['BC05','Use evidence for delivery commitments and handover','Retain all readiness dependencies and promise history. Record actual handover only from agreed evidence; approved finance and allocated stock alone are insufficient.','SR03;FR05','M04;M05','AC04;AC05;AC08','ST02;ST04;ST06','A05;A06'],
 ['BC06','Preserve financial completeness and event history','Distinguish missing financial inputs from zero, retain booking and cancellation history, and preserve factual handover independently under the agreed delivery and financial rule.','BR03;SR03;FR05;FR07','M05;M06','AC07;AC08','ST05;ST06;ST08','A06'],
 ['BC07','Agree access and change-history controls','Identify authorized roles and required history for changes to quote terms, ownership, tasks, promises, handover and financial inputs; define quality parameters before detailed design.','NFR01','', '', 'ST05;ST07','A07'],
]
H=['business_acceptance_id','business_condition','proposed_acceptance_basis','requirement_ids','metric_ids','draft_acceptance_example_ids','review_role_ids','assumption_ids']
BUSINESS_ACCEPTANCE=[dict(zip(H,row),status='Proposed for business review',execution_status='Not executed',approved_by='',approval_date='') for row in BC_ROWS]
csvwrite('registers/business_acceptance.csv',BUSINESS_ACCEPTANCE)
REVIEW_ROLES={'BR01':'ST01','BR02':'ST01;ST02','BR03':'ST01;ST05;ST08','SR01':'ST02;ST03','SR02':'ST02','SR03':'ST04;ST05;ST06','FR01':'ST02;ST07','FR02':'ST02;ST07','FR03':'ST02;ST03','FR04':'ST02;ST05','FR05':'ST02;ST04;ST06','FR06':'ST02','FR07':'ST05;ST08','NFR01':'ST05;ST07'}
TRACE=[]
for r in REQS:
 rid=r['requirement_id'];f=FUTURE_BY_R[rid]
 TRACE.append({'requirement_id':rid,'type':r['type'],'parent_requirement_ids':r['parent_requirement_ids'],'source_ids':r['source_ids'],'gap_ids':r['gap_ids'],'current_process_ids':r['process_ids'],'future_process_ids':f['future_process_ids'],'rule_ids':';'.join(x['rule_id'] for x in RULES if rid in x['candidate_requirement_ids'].split(';')),'business_acceptance_ids':';'.join(x['business_acceptance_id'] for x in BUSINESS_ACCEPTANCE if rid in x['requirement_ids'].split(';')),'draft_acceptance_example_ids':f['acceptance_example_ids'],'metric_ids':';'.join(x['metric_id'] for x in METRICS if rid in x['candidate_requirement_ids'].split(';')),'review_role_ids':REVIEW_ROLES[rid],'source_status':r['status'],'discovery_priority':r['discovery_priority'],'implementation_priority':r['implementation_priority'],'brd_status':'Proposed for business review','approved_by':'','approval_date':''})
csvwrite('registers/requirements_traceability.csv',TRACE)

MEASURE_OWNERS={'M01':'ST02;ST07','M02':'ST02','M03':'ST02;ST05','M04':'ST02;ST06','M05':'ST01;ST02;ST08','M06':'ST05;ST08'}
for row in METRICS:
 row['proposed_review_role_ids']=MEASURE_OWNERS[row['metric_id']]
 row['business_acceptance_ids']=';'.join(x['business_acceptance_id'] for x in BUSINESS_ACCEPTANCE if row['metric_id'] in x['metric_ids'].split(';'))
csvwrite('registers/success_measures.csv',METRICS)

RISK_ROWS=[
 ['RK01','Sample patterns may not explain actual operating causes','A preferred solution could address the wrong problem','Validate normal and exception cases against staff and customer evidence','ST02;ST03;ST06','Q01;Q04;Q05;Q06','A01;A05'],
 ['RK02','Incomplete contact, task or handover logging may resemble missed work','Operating performance and future comparisons could be misclassified','Reconcile activity and handover evidence; retain record history and consistent definitions','ST02;ST06;ST07;ST08','Q02;Q04;Q05;Q09','A02;A05;A06;A07'],
 ['RK03','Owner capacity or review cadence may be insufficient','Uncovered work and customer commitments may continue despite recorded tasks','Confirm owner coverage, substitutes, workload and escalation settings before implementation','ST01;ST02','Q03;Q04;Q13;Q15;Q16','A01;A02'],
 ['RK04','Handover and financial-completeness rules may conflict across records or reports','Delivered outcomes, contribution coverage and cohort measures could disagree','Resolve A06 with finance and delivery owners; align accepted rules, event definitions and reports','ST02;ST05;ST06;ST08','Q05;Q08;Q09;Q12;Q14','A05;A06'],
 ['RK05','Tool feasibility, access, migration effort, budget and schedule remain unconfirmed','The proposed scope may need revision before delivery','Assess existing tools and authorized data access; estimate effort and obtain resource and schedule decisions','ST01;ST07','Q02;Q10;Q14;Q15;Q16;Q20','A01;A07'],
]
RISKS=[dict(zip(['risk_id','risk','possible_business_effect','proposed_response','review_role_ids','open_question_ids','assumption_ids'],row),assessment_status='Open; likelihood and impact assessment pending') for row in RISK_ROWS]
csvwrite('registers/risks_and_dependencies.csv',RISKS)
csvwrite('templates/requirements_review.csv',[],['review_id','review_date','reviewer_name','role_id','authority_confirmed','document_version','requirement_ids','decision','conditions','condition_owner','evidence_reference','approval_date','next_review_date'])
put('data/brd_status.json',json.dumps({'version':'1.0','status':'Proposed for business review','canonical_requirement_ids':[r['requirement_id'] for r in REQS],'business_acceptance_ids':[r['business_acceptance_id'] for r in BUSINESS_ACCEPTANCE],'open_question_ids':[q['question_id'] for q in QUESTIONS],'design_assumption_ids':[a['assumption_id'] for a in ASSUMPTIONS],'approved_requirements':0,'approved_implementation_priorities':0,'completed_live_interviews':0,'acceptance_tests_executed':0,'implementation_completed':False,'measured_benefit':False,'budget_status':'Not agreed','delivery_schedule_status':'Not agreed'},indent=2))

pages=[
[
 ('title','Mahindra Dealership\nBusiness Requirements Document'),
 ('subtitle','Sales Process and Delivery Controls'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0'),
 ('meta','Status  Proposed for business review'),
 ('h2','Purpose and business decision'),
 ('p','Define the business needs for improving XUV 3XO enquiry handling, follow-up, quotation control and delivery evidence in one pilot operating unit serving Mumbai–Thane. The document brings the proposed requirements, scope, operating rules and acceptance basis together for review by the sponsor and responsible process owners.'),
 ('h2','Problem statement'),
 ('p','The enquiry sample contains records with no recorded initial contact attempt, missing or overdue follow-up tasks, expired quotations and bookings past their promised delivery dates. These gaps make it harder to know which customer decision or commitment needs attention. The causes and actual business impact require confirmation.'),
 ('h2','Business objectives'),
 ('bullets',[
 'Improve completed vehicle sales while protecting contribution per vehicle and dealership earnings.',
 'Give responsible teams a reliable view of customer decisions, delivery commitments and work needing attention.',
 'Evaluate any selected change using consistent populations, observation periods, delivered outcomes and additional costs.',
 ]),
 ('h2','How to read the references'),
 ('definitions',[
 ('BRD','Business Requirements Document. It states what the business needs and the basis for reviewing the proposed change.'),
 ('OPP','One customer purchase opportunity. OPP005 and OPP007 are enquiry IDs, not vehicle models. Repeat contact about the same intent remains under the same opportunity.'),
 ('Requirements','BR identifies a business requirement, SR a stakeholder requirement, FR a functional requirement and NFR a nonfunctional requirement. All 14 remain candidates for review.'),
 ('Other references','G identifies a gap, P a current-process activity, F a proposed future activity, ST a stakeholder role, RULE a working rule and E an evidence source.'),
 ('Acceptance and review','BC identifies a proposed business acceptance condition, AC a draft acceptance example, M a measure, A a design assumption and Q an open question.'),
 ]),
 ('source','The proposed future-state process and candidate requirements are review inputs. Scope, implementation priorities, targets, budget and delivery schedule require agreement. [E17, E20, E23, E26]'),
],
[
 ('h1','Business context and evidence baseline'),
 ('p','The business scenario covers four hypothetical Mumbai–Thane outlets over an illustrative three-month period. It provides scale and an earnings context; it is separate from the 80-record XUV 3XO enquiry sample. [E01]'),
 ('table',['Group scenario measure','Illustrative value','Basis'],[
 ['Delivered vehicles','900 against a plan of 1,080','180-unit difference from the assumed plan.'],
 ['Dealer contribution','₹8.19 crore','Assumed contribution from the 900 deliveries.'],
 ['Profit before tax','₹3.60 crore','After assumed operating, depreciation and finance expenses.'],
 ],[2.05,1.65,3.2]),
 ('p','Vehicle selling price is different from dealer contribution. Contribution is deal earnings before shared expenses; profit before tax also deducts the stated operating, depreciation and finance costs. Actual dealer accounting revenue and purchase costs require validated inputs. Detailed model and cost comparison belongs to Data Analysis.'),
 ('h2','Operational sample'),
 ('p','The fixed sample cutoff is 28 November 2026 at 00:00 IST. Sixty of the 80 enquiries have a full 30-day observation window; 16 were delivered within that window. Delivered conversion is 16 ÷ 60 = 26.7%. The other 20 enquiries are too recent for that denominator. [E05, E07]'),
 ('table',['Recorded gap','Cases','Business review needed'],[
 ['G01  Bookings past promise','5','Reconcile handover, order status and dependencies.'],
 ['G02  No first attempt after proposed target','4','Check actual attempts, routing and response settings.'],
 ['G03  Missing designated next action','7','Confirm a relevant task, owner and due date.'],
 ['G04  Designated next action overdue','12','Review actual work and task history.'],
 ['G05  Expired open current quotation','5','Confirm buying plans and applicable current terms.'],
 ],[2.7,.7,3.5]),
 ('p','The five categories contain 33 issue flags across 26 distinct opportunities. They do not establish lost revenue, recoverable profit or the cause of the group plan gap. The 16 sample deliveries have ₹9.20 lakh contribution, averaging ₹57,500, on their separate sample basis. [E06, E07]'),
],
[
 ('h1','Scope and workstream boundaries'),
 ('h2','In scope'),
 ('bullets',[
 'One pilot operating unit and the XUV 3XO journey from purchase enquiry through booking and confirmed handover. The named unit and operating boundary require sponsor confirmation.',
 'Purchase-intent identity, original source and enquiry time, accountable sales ownership, actual contact and a relevant designated next action.',
 'Current matched quotation terms, booking records, promise history, finance or payment dependencies, allocation and actual handover evidence.',
 'Exception visibility, financial completeness, retained booking and cancellation history, business measurement definitions and access needs.',
 ]),
 ('h2','Separate analytical and marketing work'),
 ('p','Data Analysis covers detailed model-performance, pricing, cost and profitability comparison. It must compare consistent periods, outlets, exact variants and observation windows. The single-model enquiry sample cannot establish other models’ conversion or causes.'),
 ('p','Marketing develops audience, message or offer proposals from validated customer and analytical findings. Low sales volume alone does not establish a marketing problem or authorize a campaign.'),
 ('h2','Detailed design and implementation'),
 ('p','Vendor selection, screen layouts, physical database design, configuration, deployment and executed User Acceptance Testing are outside this BRD. Functional and technical specifications will define the agreed behavior in detail after the business scope, rules and feasibility are reviewed.'),
 ('h2','Process boundary'),
 ('p','The proposed process covers F01 to F13: ownership and permitted contact, qualification, current terms, the customer decision, next actions, booking, readiness checks, handover, financial completeness and exception review. The two future-state maps provide the detailed activity and decision context. [E22, E26]'),
 ('source','All scope boundaries remain proposed. Delivery budget, staffing capacity, implementation priorities and schedule require review before a delivery commitment.'),
],
[
 ('h1','Stakeholders and review responsibilities'),
 ('p','The roles below are proposed review participants. Named representatives and decision authority require confirmation; the Business Analyst prepares and coordinates the requirements review. [E11]'),
 ('table',['ID','Role','Business review responsibility'],[
 ['ST01','Commercial lead or sponsor','Confirm scope, resources, process ownership, success targets and review authority.'],
 ['ST02','Sales manager','Validate routing, ownership, staffing, follow-up, exception review and escalation.'],
 ['ST03','Sales consultants','Validate actual customer conversations, activities, tasks, quotes, appointments and workload.'],
 ['ST04','Finance coordinator','Validate customer funding or payment states, handoffs and pending documents.'],
 ['ST05','Finance controller','Validate contribution definitions, required costs, reversals and financial completeness.'],
 ['ST06','Inventory and delivery','Validate allocation, readiness, promise feasibility and actual handover evidence.'],
 ['ST07','CRM or IT representative','Assess access, record links, logging, change history and implementation feasibility.'],
 ['ST08','Data analyst','Validate chronology, denominators, cohort maturity and measure definitions.'],
 ['ST09','Customer representative and marketing','Validate buying needs, customer language, contact permission and marketing communication needs.'],
 ['ST10','Business Analyst','Prepare requirements, maintain traceability, organize review and record decisions and conditions.'],
 ],[.6,1.95,4.35]),
 ('h2','Authority and ownership'),
 ('p','The sponsor confirms who may agree business scope and requirements. Sales, finance and delivery owners review the rules affecting their work. CRM or IT assesses feasibility; the data analyst reviews measurement. Role participation does not by itself establish approval authority.'),
 ('p','Record reviewer names, authority, dates, requirement versions and outcomes in the requirements review record.'),
],
[
 ('h1','Business and stakeholder requirements'),
 ('p','Business requirements state the intended organizational outcome. Stakeholder requirements describe what the people involved need to accomplish. The following statements retain their existing IDs and wording. They remain proposed for business review. [E17]'),
 ('table',['ID','Requirement','Proposed review role'],[
 ['BR01',R['BR01']['candidate_statement'],'Sponsor'],
 ['BR02',R['BR02']['candidate_statement'],'Sponsor and sales manager'],
 ['BR03',R['BR03']['candidate_statement'],'Sponsor, finance controller and data analyst'],
 ['SR01',R['SR01']['candidate_statement'],'Sales consultants and manager'],
 ['SR02',R['SR02']['candidate_statement'],'Sales manager'],
 ['SR03',R['SR03']['candidate_statement'],'Finance, inventory and delivery owners'],
 ],[.7,4.3,1.9]),
 ('h2','Business value and success definition'),
 ('p','The intended value is clearer ownership of work, more reliable customer commitments and a defensible basis for evaluating completed sales and earnings. The 180-unit scenario difference is business context; it is not a committed recovery target or a forecast benefit.'),
 ('p','The sponsor, finance controller and data analyst must agree a feasible target, baseline, observation period and additional-cost basis before evaluating a selected change. The success-measure register defines the current measurement basis and leaves targets open.'),
],
[
 ('h1','Required business capabilities'),
 ('p','These functional requirements describe the behavior needed from the selected process or system at a business level. They do not select a CRM vendor, a particular screen or an automation design. Detailed exceptions and specifications will follow the agreed business rules. [E17, E22]'),
 ('table',['ID','Candidate requirement','Evidence to review'],[
 ['FR01',R['FR01']['candidate_statement'],'Stable IDs and original record links.'],
 ['FR02',R['FR02']['candidate_statement'],'Actual attempt and outcome; separate conversation and task.'],
 ['FR03',R['FR03']['candidate_statement'],'Relevant task, owner, due date and status.'],
 ['FR04',R['FR04']['candidate_statement'],'Current quote version, configuration and validity.'],
 ['FR05',R['FR05']['candidate_statement'],'Readiness, promise history and actual handover evidence.'],
 ['FR06',R['FR06']['candidate_statement'],'All flags and one accountable primary action.'],
 ['FR07',R['FR07']['candidate_statement'],'Financial completeness and retained event history.'],
 ],[.65,4.55,1.7]),
 ('h2','Supporting controls and observed gaps'),
 ('p','FR01 preserves purchase-intent identity and FR07 preserves financial interpretation and history. They are supporting controls from the handoff; they do not imply that an additional duplicate-record or missing-finance defect was observed in the original sample. The five recorded gaps retain G01 to G05.'),
],
[
 ('h1','Information and quality requirements'),
 ('h2','NFR01 Access and change history'),
 ('p',R['NFR01']['candidate_statement']),
 ('p','Agree who may view and change customer, quotation, commitment, handover and financial records. Keep the relevant before-and-after values, actor, date and supporting reason reviewable. The exact access model, retention and audit detail require business and IT review. [E17, A07]'),
 ('table',['Record group','Business information needed','Key control'],[
 ['Customer and opportunity','Stable IDs, original enquiry time and source, owner and contact permission.','One purchase intent with retained history.'],
 ['Contact and next action','Actual attempt, conversation outcome, designated task, purpose, owner and due date.','Distinguish activity performed from work scheduled.'],
 ['Quotation','Current quote reference, exact configuration, itemized terms, version and validity.','Keep offer validity independent of tasks.'],
 ['Order and readiness','Booking evidence, promise history, funding or payment, allocation and pending work.','Keep each dependency visible with its owner.'],
 ['Handover and finance','Actual handover date and evidence, required financial inputs, completeness and reversals.','Separate factual delivery and financial completeness under the agreed rule.'],
 ['Exception review','All applicable flags, primary assignment, accountable owner and review outcome.','One workload count per opportunity.'],
 ],[1.3,3.6,2.0]),
 ('h2','Quality parameters for detailed specification'),
 ('p','Define the required usability, availability, system response, retention and recovery expectations with the relevant owners. Confirm measurable criteria where they are needed before implementation. No numerical service target has been agreed. These topics remain open under Q14 and Q16.'),
 ('source','The information requirements are logical business needs. The selected tool, physical schema and interfaces require a separate feasibility and design review. [E27, A07]'),
],
[
 ('h1','Business rules and operating conditions'),
 ('h2','Purchase intent and contact'),
 ('definitions',[
 ('RULE01','One opportunity represents one purchase intent. Repeat contact remains an activity under that opportunity; retain the original enquiry time and source.'),
 ('RULE03','Routine follow-up depends on the opportunity status and validated contact permission. Enquiry contact permission and marketing opt-in have separate purposes.'),
 ('RULE04','Measure the first actual attempt separately from substantive conversation and next-task status. The staffed-time target and operating calendar require confirmation.'),
 ]),
 ('h2','Next actions and quotations'),
 ('definitions',[
 ('RULE05','The designated next action refers to the relevant open task with an owner and due date. Task completion does not itself close the opportunity.'),
 ('RULE06','An expired current quote remains expired after an unrelated task change. Obtain current authorized terms for the exact configuration before relying on them for a buying decision.'),
 ('RULE07','Retain every applicable issue flag and count each opportunity once in the workload view. Confirm the primary assignment and escalation rules with the sales manager.'),
 ]),
 ('h2','Delivery and financial interpretation'),
 ('definitions',[
 ('RULE02','Booked remains an open state. Finance and allocation readiness are separate from confirmed physical handover. The required handover evidence and status-change authority need agreement.'),
 ('RULE08','Keep delivered contribution, expense-based profit, bookings and cancellations on their stated bases. Preserve missing financial inputs, genuine zero values and original cohort membership.'),
 ]),
 ('p','The working settings are a first attempt within 30 staffed minutes, Monday–Saturday 10:00–19:00, and a seven-day stage review. Validate actual staffing, holidays and review arrangements before applying them. [E18, A02]'),
 ('h2','A06 Delivery and financial rule decision'),
 ('p','The reference Delivered entry rule combines physical delivery and complete financial inputs. The future-state proposal records confirmed handover and its actual date independently, with a separate financial-completeness flag. Finance, sales and delivery owners must agree the resulting status, event and reporting definitions before implementation. This rule decision remains open. [E03, E23]'),
],
[
 ('h1','Success measures and benefit evaluation'),
 ('p','Agree a target, owner, measurement period and eligible population before evaluating a selected change. The current baseline is a fixed sample snapshot; post-change actuals have not been measured. The six measures below retain the existing measurement plan. [E25]'),
 ('table',['Measure','Source baseline','Interpretation'],[
 ['M01  Unattempted response exceptions','4 enquiries','Use an actual first-attempt record and the agreed staffed-time target.'],
 ['M02  Next-action exceptions','7 missing; 12 overdue','Report missing and overdue work separately; retain task changes and earlier breaches.'],
 ['M03  Expired quotations','5 open Quote sent cases','Use the current quote and stated validity cutoff; a task update does not renew it.'],
 ['M04  Bookings past promise','5 open bookings','Keep original and revised promises and confirm actual handover.'],
 ['M05  Mature delivered conversion','16 / 60 = 26.7%','Require a full 30-day window after original enquiry; exclude the 20 recent enquiries.'],
 ['M06  Delivered contribution and financial completeness','₹9.20 lakh total; ₹57,500 mean','The 16 sample deliveries have complete inputs. Disclose any later incomplete financial coverage.'],
 ],[2.15,1.45,3.3]),
 ('h2','Comparable populations'),
 ('p','A cohort is a group of enquiries measured from their original enquiry dates. Keep lost and cancelled cases in that original group when calculating delivered conversion. A booking count, delivered count and contribution total require their own stated bases.'),
 ('h2','Benefit evaluation'),
 ('p','Compare equivalent populations and observation windows. Keep current actionable work separate from historical response or promise breaches. Include attributable additional intervention costs and explain uncertainty before claiming a business benefit.'),
 ('p','Dealer contribution is different from dealership profit. The group scenario, historical sample contribution and any future incremental benefit must remain distinct. The BRD establishes the evaluation basis; it makes no quantified improvement commitment.'),
],
[
 ('h1','Business acceptance and requirements traceability'),
 ('p','The conditions below define the proposed business acceptance basis. They require review before implementation and User Acceptance Testing. They are distinct from an executed test result or a signed business baseline.'),
 ('table',['ID','Proposed acceptance condition','Main requirement links'],[
 ['BC01','Agree the outcome, baseline, target, observation period and additional-cost basis.','BR01, BR03'],
 ['BC02','Preserve purchase-intent identity and all issue flags with one accountable primary action.','BR02, SR02, FR01, FR06'],
 ['BC03','Distinguish actual attempted contact from conversation and future tasks using agreed response settings.','SR01, FR02'],
 ['BC04','Retain a relevant designated task and independently establish current quotation terms.','SR01, FR03, FR04'],
 ['BC05','Retain readiness and promise evidence; establish actual handover before a delivered outcome.','SR03, FR05'],
 ['BC06','Preserve financial completeness, missing-versus-zero distinctions and booking or cancellation history under the agreed rule.','BR03, SR03, FR05, FR07'],
 ['BC07','Agree role access and change-history controls for sensitive records.','NFR01'],
 ],[.65,4.25,2.0]),
 ('h2','Use the existing acceptance examples'),
 ('p','AC01 to AC10 cover repeated contact, an unanswered enquiry with a future task, missing next actions, quote expiry, delivery readiness, cancellation, financial completeness, overlapping flags and response settings. Their execution status remains Not executed.'),
 ('p','For OPP007, a valid next task can resolve the missing-action issue while quote expiry remains. For OPP005, Approved finance and Allocated stock do not establish handover. These cases make BC04 and BC05 observable without assuming a cause or completed intervention.'),
 ('h2','Traceability'),
 ('p','The traceability register links all 14 requirements to sources, parent needs, gaps, current and proposed activities, working rules, review roles, business acceptance conditions and existing draft examples. Scope or rule changes must identify the affected links before a new version is baselined.'),
],
[
 ('h1','Assumptions risks and delivery dependencies'),
 ('h2','Design assumptions'),
 ('p','A01 to A07 remain open. They cover pilot scope and authority, response and escalation settings, contact permission, test-drive exceptions, quotation and handover evidence, delivery and financial-completeness separation, and implementation feasibility. The linked 20 validation questions remain open. [E20, E23]'),
 ('h2','Risks requiring review'),
 ('definitions',[
 ('RK01 Operating causes','The sample may not explain actual causes. Review normal and exception cases with sales and delivery roles before selecting a change.'),
 ('RK02 Record completeness','Unlogged contact or handover can resemble missed work. Reconcile source evidence and retain record history before comparing performance.'),
 ('RK03 Capacity and ownership','Recorded tasks may remain unattended if owner coverage and review capacity are insufficient. Confirm substitutes, workload and escalation arrangements.'),
 ('RK04 Delivery and finance definitions','Inconsistent rules could misclassify delivered outcomes or contribution coverage. Resolve A06 with finance, delivery and measurement owners.'),
 ('RK05 Feasibility and resources','Tool capability, access, migration effort, budget and schedule remain unconfirmed. Assess feasibility and resource needs before delivery commitments.'),
 ]),
 ('h2','Dependencies before implementation'),
 ('bullets',[
 'Confirm the pilot operating unit, accountable roles and authorized evidence access.',
 'Agree the selected requirements, working rules, acceptance conditions and measurement definitions.',
 'Assess current tool capability and the effect of changes on record links, historical data and reporting.',
 'Agree resources, implementation priorities, budget, schedule and the acceptance approach.',
 ]),
 ('p','Likelihood and impact ratings remain for assessment with the relevant roles. The risk register identifies proposed responses and reviewers; it does not represent an agreed delivery estimate or an implemented mitigation.'),
],
[
 ('h1','Review approval and change control'),
 ('h2','Business review'),
 ('bullets',[
 'The sponsor confirms the pilot boundary, decision authority and review participants.',
 'Sales, finance and delivery owners review the requirements against actual records, customer decisions, dependencies and the proposed process.',
 'CRM or IT and the data analyst review feasibility, access, record history and measurement. Resolve A06 explicitly before accepting the relevant delivery and finance rules.',
 'Record agreement, requested changes, unresolved conditions and their owners against the document version and affected requirement IDs.',
 ]),
 ('h2','Prioritization'),
 ('p','Discovery urgency in the source register describes what needs investigation first. Implementation priority remains Not agreed. Review priorities using customer commitments, business value, record integrity, dependencies, effort and available resources. Record the agreed method and rationale with the selected scope.'),
 ('h2','Change control'),
 ('p','For a proposed change, identify the business reason, source and affected requirement IDs. Assess scope, process, data, rules, access, measures, cost, schedule and acceptance impact. Route the decision to the confirmed authority, record any conditions, and update the BRD and traceability together. Retain the earlier version.'),
 ('h2','Approval record'),
 ('p','The requirements review record captures the reviewer name and role, confirmed authority, date, document version, requirement IDs, evidence, decision and conditions. Approval names and dates are unrecorded. Requirements and business acceptance conditions remain proposed for review.'),
 ('h2','After agreement'),
 ('p','Use the agreed business scope and rules to prepare proportionate functional and technical specifications, delivery planning and a controlled acceptance approach. Implementation, executed User Acceptance Testing and benefit evaluation require their own evidence and review outcomes.'),
 ('source','Current status: proposed for business review. Fourteen candidate requirements, seven business acceptance conditions, seven open design assumptions and 20 open validation questions are recorded. No implementation priority, budget or delivery schedule has been approved.'),
],
]

lines=[]
for blocks in pages:
 for b in blocks:
  kind=b[0]
  if kind in ('title','h1','h2'):lines +=[{'title':'# ','h1':'## ','h2':'### '}[kind]+b[1].replace('\n',' '),'']
  elif kind=='subtitle':lines +=['**'+b[1]+'**','']
  elif kind=='table':lines +=['| '+' | '.join(b[1])+' |','|'+'|'.join(['---']*len(b[1]))+'|']+['| '+' | '.join(row)+' |' for row in b[2]]+['']
  elif kind=='definitions':lines +=['**'+a+'.** '+text for a,text in b[1]]+['']
  elif kind=='bullets':lines +=['- '+text for text in b[1]]+['']
  else:lines +=[b[1],'']
put('docs/business_requirements_document.md','\n'.join(lines))
put('README.md','''# Business Requirements Document

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: proposed for business review.** The BRD consolidates the business need, scope, 14 existing candidate requirements, business rules, measurement basis and proposed acceptance conditions.

## Main documents

- [Business Requirements Document](Mahindra_Dealership_Business_Requirements_Document.docx)
- [Readable BRD](docs/business_requirements_document.md)
- [Proposed future-state design](../future-state/README.md)

The detailed scope remains the XUV 3XO enquiry-to-delivery process in one pilot operating unit. The illustrative four-outlet group scenario remains independent of the original 80-record sample. Detailed model and cost comparison belongs to Data Analysis; marketing proposals depend on validated findings.

## Registers

| Register | Purpose |
|---|---|
| [Candidate requirements](registers/candidate_requirements.csv) | Preserve all 14 canonical statements, IDs, source statuses and unagreed implementation priorities |
| [Requirements traceability](registers/requirements_traceability.csv) | Link sources, needs, gaps, process activities, rules, acceptance and review roles |
| [Scope boundaries](registers/scope_boundaries.csv) | Define the proposed business scope and separate workstreams |
| [Business acceptance](registers/business_acceptance.csv) | Seven proposed business conditions; no executed result |
| [Working rules](registers/business_rules.csv) | Preserve eight source-defined rules and their pending review conditions |
| [Success measures](registers/success_measures.csv) | Retain six baseline measures, review roles and unagreed targets |
| [Design assumptions](registers/design_assumptions.csv) | Preserve A01 to A07 and their open-question links |
| [Risks and dependencies](registers/risks_and_dependencies.csv) | Identify review needs, possible effects, responses and proposed reviewers |
| [Source register](registers/source_register.csv) | Exact paths, evidence status and BRD use |

Use the blank [requirements review record](templates/requirements_review.csv) to capture actual reviewer decisions. Names, authority, dates and outcomes remain unrecorded until the review occurs.

## Delivery and financial rule

The reference Delivered entry rule combines physical delivery and financial completeness. The proposed future-state separation remains open under A06. Resolve it with finance, sales, delivery and measurement owners before implementing a related status or report change.

The BRD does not approve a vendor, implementation priority, budget, schedule or measured improvement. Functional and technical specifications follow the agreed business scope and rules.

## Check and rebuild

From the project root:

```bash
python3 ba/business-requirements/scripts/validate_brd.py
```

To rebuild the report and registers with python-docx installed:

```bash
python3 ba/business-requirements/scripts/build_brd.py
```

The builder writes only the BRD deliverable and preserves prior sources. Source hashes are frozen; deliberate source refreshes require review. Render and inspect every Word page after a content change.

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
    d.core_properties.title='Mahindra Dealership Business Requirements Document'
    d.core_properties.subject='Business Analysis Report'
    d.core_properties.author='Yash Bodhare'
    d.core_properties.keywords='Mahindra, Business Analysis, Business Requirements Document'
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=footer.add_run('Business Requirements  |  '); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string('555555')
    f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE')
    fr=OxmlElement('w:r'); fpr=OxmlElement('w:rPr'); size=OxmlElement('w:sz'); size.set(qn('w:val'),'17'); fpr.append(size); fr.append(fpr)
    value=OxmlElement('w:t'); value.text='1'; fr.append(value); f.append(fr); footer._p.append(f)
    for n,blocks in enumerate(pages):
        if n: d.add_page_break()
        for block in blocks:
            kind=block[0]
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
