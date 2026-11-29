"""Build BA Step 3 gap analysis and candidate requirements from preserved inputs.

Requires python-docx. No source CRM record, earlier BA document, live system,
stakeholder response, approval, campaign, or test execution is changed here.
"""
from pathlib import Path
import csv,json,hashlib,re
from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
STEP=Path(__file__).resolve().parents[1];PROJECT=STEP.parents[1]
NAME='Mahindra_BA_Step_03_Gap_Analysis_and_Requirements_Discovery'
for d in ['data','docs','registers','templates','validation']:(STEP/d).mkdir(exist_ok=True)
def readcsv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def put(name,t):(STEP/name).write_text(t.rstrip()+'\n',encoding='utf-8')
def csvwrite(name,rows,headers=None):
 with (STEP/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=headers or list(rows[0]));w.writeheader();w.writerows(rows)
CTX=json.loads((PROJECT/'data/shared_business_context.json').read_text())
CRM=json.loads((PROJECT/'bdm/step-03/data/crm_sample.json').read_text())
DIAG=json.loads((PROJECT/'bdm/step-04/data/diagnosis.json').read_text())
OLD_GAPS=readcsv(PROJECT/'ba/step-02/registers/gaps_and_hypotheses.csv')
OLD_Q=readcsv(PROJECT/'ba/step-02/registers/validation_questions.csv')
OLD_PROCESS=readcsv(PROJECT/'ba/step-02/registers/process_steps.csv')
# Record the owner's scope decision without converting it into dealership sign-off.
put('docs/workstream_decision.md','''# Workstream responsibilities

Business Analysis defines the business need, reviews the enquiry-to-delivery process, investigates gaps and documents candidate requirements and acceptance criteria.

Data Analysis covers model-performance comparisons, customer and funnel progression, availability, costs and earnings. Comparisons require consistent outlets, periods, exact variants and observation windows.

Marketing develops audience, message or offer proposals when validated customer and analytical findings support a marketing response. Operational constraints require review before campaign investment.

The detailed process scope covers XUV 3XO in one pilot operating unit. The original 80-record sample is independent of the four-outlet business scenario. Cross-model conclusions require a separate dataset covering the relevant models.

Status: documented workstream scope; analytical findings and requirement approval remain pending.
''')
# Preserve the source IDs already used in Step 2 and extend them for this step.
SOURCES=readcsv(PROJECT/'ba/step-02/registers/source_register.csv')
for row in [
 ['E12','Current-process register','ba/step-02/registers/process_steps.csv','P01 to P11 activities and validation boundaries','Reference process awaiting confirmation'],
 ['E13','Process gaps and hypotheses','ba/step-02/registers/gaps_and_hypotheses.csv','G01 to G05 record patterns and competing explanations','Synthetic observations; causes unverified'],
 ['E14','Current-process validation questions','ba/step-02/registers/validation_questions.csv','Carry Q01 to Q12 forward without closing them','All open; no stakeholder answers'],
 ['E15','Current-state process analysis','ba/step-02/docs/current_state_process_analysis.md','Review criteria and worked cases for requirements discovery','Prepared current-process review; no business baseline sign-off'],
 ['E16','Workstream responsibilities','ba/step-03/docs/workstream_decision.md','Detailed model and cost analysis belongs to Data Analysis; campaigns follow evidence','Documented scope; business review pending'],
]:SOURCES.append(dict(zip(['source_id','source_name','project_path','use_in_step_02','evidence_status'],row)))
for s in SOURCES:
 s['source_name']=re.sub(r'^(?:BA )?Step [1-4] ', '', s['source_name'])
 s['use_in_step_03']=s.pop('use_in_step_02')
csvwrite('registers/source_register.csv',SOURCES)
GAP_ADDITIONS={
 'G01':('Confirm actual handover and reconcile the recorded booking status before assigning a delay cause.','Finance and stock may be pending; apparently ready bookings may have stale status, other documentation or customer constraints.','Sales manager with finance, inventory and delivery owners','High','FR05;FR06','Q05;Q06','AC04;AC05'),
 'G02':('Retain an initial-attempt record and a separate conversation outcome, measured against a validated response clock.','Routing, owner availability, handover or incomplete logging may explain the missing attempt.','Sales manager and CRM administrator','High','FR02;FR06','Q03;Q04','AC02'),
 'G03':('Make the selected next task, owner and due date visible for each eligible open opportunity.','Contact may be unrecorded, buying timing may have changed, or ownership may be unclear.','Sales manager and sales consultants','High','FR03;FR06','Q04','AC03;AC06'),
 'G04':('Keep overdue next decisions visible and distinguish actual missed work from a stale task record.','Capacity, changed customer timing, handoff or incomplete completion logging may explain the overdue task.','Sales manager and sales consultants','High','FR03;FR06','Q04;Q13','AC06;AC09'),
 'G05':('Retain a current quote reference and its validity independently of the next task.','Quote-version practice, customer timing, configuration fit or competing terms may explain stalled progression.','Sales manager with finance controller','Medium','FR04;FR06','Q07;Q08','AC03'),
}
GAPS=[]
for g in OLD_GAPS:
 need,hyp,owner,priority,req,qs,ac=GAP_ADDITIONS[g['gap_id']]
 GAPS.append({'gap_id':g['gap_id'],'observed_sample_pattern':g['observed_sample_pattern'],'sample_cases':int(g['sample_cases']),'process_ids':g['process_ids'],'capability_to_validate':need,'competing_explanations':hyp,'evidence_request_ids':g['evidence_request_ids'],'proposed_owner':owner,'discovery_priority':priority,'candidate_requirement_ids':req,'open_question_ids':qs,'acceptance_example_ids':ac,'source_ids':'E05;E06;E13','finding_status':'Source-backed synthetic record pattern','cause_status':'Unverified','financial_loss_estimate':'Not established','business_validation':'Pending'})
csvwrite('registers/gap_analysis.csv',GAPS)
# High means investigate before future-state design. It is not an agreed delivery priority.
REQ_ROWS=[
 ['BR01','Business requirement','Improve completed vehicle sales while protecting contribution per sale and dealership earnings.','Preserve the commercial objective without promising an unsupported uplift.','G01;G02;G03;G04;G05','P01;P02;P03;P04;P05;P06;P07;P08;P09;P10;P11','E01;E02;E15','Existing project objective','Dealer sponsor','High','Business outcome and measurement must be clear before selecting a change.','Q01;Q09;Q11;Q12',''],
 ['BR02','Business requirement','Give process owners a reliable view of which customer decisions and delivery commitments need attention.','Record gaps and overlapping flags should support an accountable business review.','G01;G02;G03;G04;G05','P01;P02;P05;P06;P07;P10','E04;E06;E08;E15','BA interpretation of the handoff and sample','Dealer sponsor and sales manager','High','Needed to agree the operating problem and scope.','Q04;Q05;Q13',''],
 ['BR03','Business requirement','Evaluate any selected change with defined populations, observation windows, delivered outcomes and attributable additional costs.','A booking, list-price amount or planning scenario cannot establish an achieved benefit.','','P07;P10;P11','E01;E07;E08;E16','Project measurement need','Sponsor, finance controller and data analyst','High','Avoid a misleading business case; detailed calculations belong to Data Analysis.','Q08;Q09;Q12;Q17','AC07;AC08'],
 ['SR01','Stakeholder requirement','Sales consultants need to know the current customer intent, permitted next action and applicable quotation terms.','A task and a current offer support different parts of the buying decision.','G02;G03;G04;G05','P02;P03;P05;P06','E04;E08;E12;E13','Proposed stakeholder need; not an interview statement','Sales consultants and sales manager','High','Supports response, follow-up and quote discovery.','Q04;Q07;Q10','AC02;AC03'],
 ['SR02','Stakeholder requirement','Sales managers need to review all applicable exceptions while assigning one accountable primary action to each opportunity.','Overlapping issues should remain visible without inflating the customer workload.','G01;G02;G03;G04;G05','P01;P02;P05;P07;P10','E04;E06;E08','Proposed stakeholder need; not an interview statement','Sales manager','High','Primary operating priority must be validated before a queue design is selected.','Q04;Q13','AC09'],
 ['SR03','Stakeholder requirement','Finance, inventory and delivery owners need to distinguish outstanding dependencies, actual handover and financial completeness.','A ready status is not handover evidence; incomplete costs are a separate issue.','G01','P07;P08;P09;P10;P11','E05;E08;E12;E15','Proposed stakeholder need; not an interview statement','Finance controller and inventory delivery coordinator','High','Protects commitments and interpretation of apparently ready bookings.','Q05;Q06;Q08;Q12','AC04;AC05;AC07'],
 ['FR01','Functional requirement','Retain stable customer and purchase-opportunity IDs, original enquiry time and source; link repeat contacts about the same intent to that opportunity.','This supporting control preserves the denominator and record links; no duplicate-key defect is asserted.','','P01','E04;E05;E08;E12','Supporting control from the BDM handoff','Sales manager and CRM administrator','High','Correct record identity is a dependency for the other candidates.','Q01;Q02;Q10','AC01'],
 ['FR02','Functional requirement','Record the first contact attempt and its outcome separately from a future task and a substantive conversation, using the agreed staffing calendar and target for response reporting.','A scheduled task must not conceal an unattempted enquiry.','G02','P01;P02','E04;E05;E07;E08;E13','Candidate behavior inferred from source evidence','Sales manager and CRM administrator','High','Four sample enquiries remain unattempted beyond the proposed target.','Q03;Q04;Q16','AC02;AC10'],
 ['FR03','Functional requirement','Link the designated open next task to its opportunity, owner and due date; expose missing or overdue actions for eligible open opportunities.','Completing a task or scheduling unrelated work should not hide an uncovered next decision.','G03;G04','P02;P03;P05;P06','E04;E05;E08;E13','Candidate behavior inferred from source evidence','Sales manager and sales consultants','High','Seven missing and twelve overdue actions need a consistent interpretation.','Q04;Q10;Q13','AC03;AC06'],
 ['FR04','Functional requirement','Retain the current quote reference, exact configuration and validity; keep expiry visible for an open Quote sent opportunity independently of changes to its tasks.','A new task does not make an expired offer current.','G05','P05;P06','E04;E05;E08;E13','Candidate behavior inferred from source evidence','Sales manager and finance controller','High','Current terms must be established before a customer decision is treated as informed.','Q07;Q08;Q14','AC03'],
 ['FR05','Functional requirement','Keep booking, promised delivery, funding status, allocation, actual handover and cancellation evidence distinct; base Delivered status on confirmed handover.','Approved finance and allocated stock alone must not create a delivered outcome.','G01','P07;P08;P09;P10;P11','E03;E05;E08;E12;E13','Candidate behavior inferred from source evidence','Sales manager and inventory delivery coordinator','High','Five sample bookings are past promise, including three recorded as ready.','Q05;Q06;Q14','AC04;AC05;AC08'],
 ['FR06','Functional requirement','Retain every applicable issue flag for an opportunity and support a separately agreed primary work assignment without double-counting the opportunity.','Resolving one issue must leave any remaining issue visible.','G01;G02;G03;G04;G05','P01;P02;P05;P06;P07;P10','E06;E08;E13','Candidate operating visibility requirement','Sales manager','Medium','The primary queue rule needs an operating review; it is not a profit score.','Q04;Q13;Q15','AC03;AC09'],
 ['FR07','Functional requirement','Reconcile the required financial inputs for delivered transactions, distinguish missing amounts from genuine zero values, and retain cancellation and reversal history.','Physical delivery, contribution completeness and financial recognition need separate evidence; no new financial defect is claimed.','','P07;P10;P11','E05;E07;E08;E12','Supporting control from finance and metric definitions','Finance controller and data analyst','High','Comparable outcomes require complete definitions before benefit evaluation.','Q08;Q09;Q12;Q14','AC07;AC08'],
 ['NFR01','Nonfunctional requirement','Protect sensitive sales, quotation, handover and finance records through an agreed access model and reviewable change history.','Security and accountability are discovery topics; roles, retention and audit details remain to be established.','','P01;P05;P07;P10;P11','E02;E08;E11','Candidate quality need requiring explicit confirmation','CRM administrator and finance controller','Medium','Define authorization and evidence access before any system design is baselined.','Q10;Q14;Q16',''],
]
RH=['requirement_id','type','candidate_statement','rationale','gap_ids','process_ids','source_ids','origin_class','proposed_owner','discovery_priority','priority_rationale','open_question_ids','acceptance_example_ids']
for row in REQ_ROWS:
 if row[0]=='FR04':
  row[9]='Medium'
  row[10]='Review expiry alongside follow-up; applicable terms must be confirmed before a buying commitment.'
REQS=[dict(zip(RH,r),status='Candidate awaiting business validation',implementation_priority='Not agreed',approved_by='',approved_date='') for r in REQ_ROWS]
PARENT_NEEDS={'BR01': '', 'BR02': '', 'BR03': '', 'SR01': 'BR01;BR02', 'SR02': 'BR02', 'SR03': 'BR01;BR03', 'FR01': 'BR02;SR01;SR02', 'FR02': 'BR01;BR02;SR01;SR02', 'FR03': 'BR01;BR02;SR01;SR02', 'FR04': 'BR01;SR01', 'FR05': 'BR01;BR02;SR03', 'FR06': 'BR02;SR02', 'FR07': 'BR03;SR03', 'NFR01': 'BR02;BR03;SR01;SR03'}
for req in REQS:req['parent_requirement_ids']=PARENT_NEEDS[req['requirement_id']]
csvwrite('registers/candidate_requirements.csv',REQS)
RULE_ROWS=[
 ['RULE01','One opportunity represents one purchase intent; repeat contacts remain activities on that opportunity.','Definition applied to the sample; actual deduplication criteria need confirmation.','FR01','E04;E05;E07','Q01;Q02'],
 ['RULE02','Booked is an open stage; confirmed handover supports Delivered. Finance readiness and allocation are separate statuses.','Reference stage rule; actual handover evidence and correction authority need agreement.','FR05','E03;E05;E08','Q05;Q06'],
 ['RULE03','Routine follow-up eligibility depends on opportunity status and the validated contact-permission rules.','The sample uses open, permitted and not-do-not-contact records; actual business permissions need validation.','FR02;FR03','E04;E05;E07','Q04;Q10'],
 ['RULE04','Measure first attempt separately from conversation and next-task status.','The proposed target is 30 staffed minutes, Monday–Saturday 10:00–19:00, with no assumed holidays; actual settings remain open.','FR02','E04;E07','Q03;Q16'],
 ['RULE05','A designated next action must refer to the relevant open task and due date. Completing it does not itself close the opportunity.','Missing and overdue states are distinct; actual replacement and escalation practice need confirmation.','FR03','E04;E05;E08','Q04;Q13'],
 ['RULE06','For an open Quote sent case, an expired current quotation remains expired after an unrelated task change.','The sample treats valid_until before the fixed cutoff as expired; confirm actual validity and authorization rules.','FR04','E04;E05;E08','Q07;Q14'],
 ['RULE07','An opportunity can have several issue flags but is counted once in a deduplicated workload view.','The BDM primary order is a proposal for operating review, not a calibrated financial ranking.','FR06','E06;E08','Q13;Q15'],
 ['RULE08','Keep delivered contribution, expense-based profit, booking events and cancellations on their own stated bases.','Preserve missing inputs and genuine zeros; retain original cohort membership after loss or cancellation.','BR03;FR07','E01;E05;E07;E08','Q08;Q09;Q12'],
]
H=['rule_id','working_rule','qualification_or_open_parameter','candidate_requirement_ids','source_ids','open_question_ids']
RULES=[dict(zip(H,r),approval_status='Source-defined project rule; actual business confirmation pending') for r in RULE_ROWS]
csvwrite('registers/business_rules.csv',RULES)
AC_ROWS=[
 ['AC01','FR01','The same customer repeats contact about the same purchase intent.','The additional contact is recorded.','The existing opportunity retains its original enquiry time and source, and the contact is an activity; the unique enquiry count does not increase.','Proposed duplicate-contact scenario; no such defect is claimed in the sample.','E04;E08'],
 ['AC02','FR02','OPP016 has no first-attempt record and has a future task at the fixed source cutoff.','The response view applies the proposed calendar and target.','The unattempted response exception remains visible even though a next task exists; a task is not counted as an attempt.','Original synthetic case; settings remain proposals.','E05;E06;E07'],
 ['AC03','FR03;FR04;FR06','OPP007 has no designated next task and its current quote has expired.','A valid future task is linked in a proposed test scenario.','The missing-task issue clears while the expired-quote issue remains until the applicable quote terms are updated through the agreed process.','Proposed change example only; original records are not edited.','E05;E06;E08'],
 ['AC04','FR05','OPP005 is Booked with Approved finance, Allocated stock and no actual handover date.','A reviewer examines its readiness statuses.','The record is not automatically marked Delivered; actual handover evidence and any outstanding dependency must be established.','Original synthetic case; no handover is inferred.','E05;E06;E08'],
 ['AC05','FR05','OPP004 is Booked with finance documents and allocation pending.','The overdue delivery commitment is reviewed.','Both dependencies remain visible with the responsible functions; a future task does not make the old promised date satisfied.','Original synthetic case; the delay cause is not assumed to be fully explained.','E05;E06'],
 ['AC06','FR03','An eligible open opportunity has a designated task.','That task is completed without another valid designated next task.','The opportunity is still open and appears as missing a next action; completion is not interpreted as delivery or loss.','Proposed boundary scenario, not a recorded production event.','E04;E08'],
 ['AC07','BR03;FR07','A delivered transaction has a required financial input missing; a separate example has a legitimate zero.','Contribution completeness is reviewed.','The missing input is identified as unknown and does not become zero; a legitimate zero remains numeric. The actual handover date is preserved.','Proposed finance boundary; the original 16 sample deliveries have complete inputs.','E05;E07;E08'],
 ['AC08','BR03;FR05;FR07','A booking is later cancelled.','Booking-cohort outcomes are reviewed.','The original booking event and cancellation date remain traceable; the case stays in the original enquiry cohort and is not counted as a delivery.','The sample reconciles 23 booking events to 16 deliveries, 5 open orders and 2 cancellations.','E05;E07'],
 ['AC09','FR06','Several issue flags relate to the same opportunity.','The workload is summarized and a primary action is assigned.','All flags remain available, each opportunity is counted once, and the sample can show 33 flags across 26 opportunities.','Source-count check; primary assignment rule remains subject to review.','E06;E08'],
 ['AC10','FR02','The response target and staffing calendar require business confirmation.','A target or calendar is agreed or changed.','The documented measurement basis changes consistently and the review distinguishes staffed time from elapsed calendar time; no unapproved target is silently treated as policy.','Proposed rule-validation example; no live calendar change made.','E04;E07'],
]
H=['acceptance_id','candidate_requirement_ids','given','when','expected_result','evidence_basis','source_ids']
ACS=[dict(zip(H,r),status='Draft acceptance example',execution_status='Not executed',reviewed_by='',review_date='') for r in AC_ROWS]
csvwrite('registers/acceptance_examples.csv',ACS)
QUESTIONS=[]
for q in OLD_Q:
 q=dict(q);q['step_03_focus']='Validate the relevant gap, rule or candidate requirement before agreement.';QUESTIONS.append(q)
NEW_Q=[
 ['Q13','High','How should multiple issue flags and the primary work assignment be reviewed by each role?','Sales manager','Agreed workload counting escalation and primary assignment rules'],
 ['Q14','High','Which roles may change quote terms handover status and finance inputs, and what history must remain reviewable?','Sponsor CRM administrator and finance controller','Role and change-history review with authorized representatives'],
 ['Q15','High','Which candidate requirements are necessary for the first improvement, and what observable evidence will demonstrate acceptance?','Sponsor and process owners','Agreed scope priorities dependencies and acceptance examples'],
 ['Q16','Medium','Which actual calendar, response target, access, usability, availability and system response needs should be specified?','Sales manager and CRM administrator','Confirmed working rules and justified quality targets without invented numbers'],
 ['Q17','High','Which model-performance and cost questions should Data Analysis answer before a broader recommendation?','Data analyst and sponsor','Comparable model outlet period cohorts targets and financial definitions'],
 ['Q18','Medium','What evidence would justify a marketing campaign rather than an operational or offer-related response?','BDM marketing lead and sponsor','Validated customer barrier audience fit and operational readiness'],
 ['Q19','High','Who has authority to review agree and baseline the selected business and system requirements?','Dealer sponsor','Named decision authority and documented review route'],
 ['Q20','Medium','How will a later scope or requirement change be assessed and recorded?','Sponsor and Business Analyst','Agreed impact review decision owner and version control approach'],
]
for row in NEW_Q:
 q={k:'' for k in QUESTIONS[0]};q.update(dict(zip(['question_id','priority','question','proposed_owner','evidence_needed'],row)));q.update(status='Open',step_03_focus='Additional requirements discovery question.');QUESTIONS.append(q)
csvwrite('registers/validation_questions.csv',QUESTIONS)
ANALYSIS_ROWS=[
 ['DA01','Model results against plan and trend','All five model groups in the shared scenario; same outlets and clearly stated periods','Delivered-sales register agreed model targets prior periods and variant definitions','Distinguish a small model segment from underperformance; do not infer failure from volume alone.','Q11;Q17','E01;E16'],
 ['DA02','Model-wise customer and funnel progression','Comparable acquisition cohorts with a common observation rule','Model and variant enquiries qualification appointments quotes bookings deliveries cancellations and customer reasons','Locate where progression differs, then test competing explanations with staff and customer evidence.','Q09;Q17','E05;E07;E16'],
 ['DA03','Availability and delivery dependencies','Requested configurations and same-period booking cohorts','Stock-out days allocation finance timelines promises actual handover and delay reasons','Separate demand constraints from supply, financing or stale status.','Q05;Q06;Q17','E05;E06;E16'],
 ['DA04','Comparable costs contribution and earnings','Explicit transaction and period basis; actual acquisition cost and net revenue remain unknown until supplied','Local exact-variant quotes realized amounts vehicle costs incentives net ancillary income variable costs overhead depreciation and finance costs','Perform the detailed price cost and profitability comparison in Data Analysis; keep assumptions and missing values visible.','Q08;Q12;Q17','E01;E07;E16'],
 ['DA05','Evidence for a marketing response','Validated audience and model-specific customer barrier with delivery readiness checked','Customer reasons qualified-demand patterns offer comparisons operational constraints and any later authorized campaign costs','Decide whether a campaign is appropriate and which audience message or offer should be tested; low sales alone is insufficient.','Q17;Q18','E04;E16'],
]
H=['analysis_request_id','analysis_question','comparison_basis','evidence_needed','decision_supported','open_question_ids','source_ids']
ANALYSIS=[dict(zip(H,r),workstream_owner='Data Analyst with relevant business owners',status='Requested analytical scope only; analysis not performed',marketing_dependency='Campaign design follows validated findings; no launch or budget approved') for r in ANALYSIS_ROWS]
csvwrite('registers/analysis_requests.csv',ANALYSIS)
DECISIONS=[
 {'decision_id':'BA3D01','date':'2026-11-28','decision':'Review the XUV 3XO enquiry-to-delivery process in one pilot operating unit','basis':'Current-process scope and evidence registers','status':'Scope documented; business review pending','business_signoff':'Pending'},
 {'decision_id':'BA3D02','date':'2026-11-28','decision':'Use Data Analysis for model and cost comparisons and validated findings for marketing proposals','basis':'Workstream responsibilities and analytical requests','status':'Documented analytical scope; findings pending','business_signoff':'Pending'},
 {'decision_id':'BA3D03','date':'2026-11-28','decision':'Validate causes, candidate requirements and implementation priorities before future-process design','basis':'Open evidence and requirements questions','status':'Review pending','business_signoff':'Pending'},
 {'decision_id':'BA3D04','date':'2026-11-28','decision':'Review observable acceptance examples against the selected requirements','basis':'Candidate requirements and working rules','status':'Draft acceptance examples; not executed','business_signoff':'Pending'},
]
csvwrite('registers/decision_log.csv',DECISIONS)
csvwrite('templates/stakeholder_findings.csv',[],['finding_id','review_date','speaker_name','role','statement_or_observation','evidence_reference','fact_statement_assumption_or_hypothesis','related_gap_ids','related_requirement_ids','confirmed_by','confirmation_date'])
csvwrite('templates/requirement_review.csv',[],['review_id','review_date','reviewer_name','role','authority_confirmed','requirement_ids_and_version','decision','conditions','condition_owner','evidence_reference','next_review_date'])
# Copy the four source cases as a review aid; do not generate new operational records.
CASES=json.loads((PROJECT/'ba/step-02/data/case_walkthroughs.json').read_text())
put('data/evidence_snapshot.json',json.dumps({'as_of_ist':CRM['config']['as_of_ist'],'data_class':'SYNTHETIC_OPERATIONS','metrics':DIAG['summary'],'case_walkthroughs':CASES['cases'],'business_validation':'Pending; record patterns and hypotheses kept separate'},indent=2))
put('data/discovery_model.json',json.dumps({'version':'1.1','gap_ids':[g['gap_id'] for g in GAPS],'requirement_ids':[r['requirement_id'] for r in REQS],'rules':[r['rule_id'] for r in RULES],'acceptance_ids':[a['acceptance_id'] for a in ACS],'question_ids':[q['question_id'] for q in QUESTIONS],'status':'Candidate requirements awaiting review','completed_live_interviews':0,'approved_requirement_count':0,'acceptance_tests_executed':0},indent=2))
SNAP=STEP/'data/source_snapshot.json'
if not SNAP.exists():put('data/source_snapshot.json',json.dumps({'purpose':'Input evidence snapshot for gap analysis version 1.1; source refresh requires review','files':[{'source_id':s['source_id'],'path':s['project_path'],'sha256':hashlib.sha256((PROJECT/s['project_path']).read_bytes()).hexdigest()} for s in SOURCES]},indent=2))
put('docs/elicitation_guide.md','''# Requirements discovery review guide

The five planned stakeholder review sessions cover the current process, gaps and candidate requirements. Record findings and evidence during each session.

## Begin with a record

Ask the participant to show a normal case, then an exception. Confirm what happened, who acted, what record proves it, and how the next owner knew the work was ready. Record the participant's exact explanation with its speaker and date before writing the analyst's interpretation.

## Separate the need from a proposed feature

For a suggestion such as more reminders, ask which customer decision or handoff is failing, whether the activity happened but was not logged, and what capacity or role constraint exists. Compare process, training, recording, reporting and system options after the need is understood. Do not turn a preferred tool into a requirement without a business reason.

## Use the worked cases

For OPP007, review the missing next task and expired quote independently. For OPP005, ask which evidence establishes handover despite the ready statuses. For OPP004, verify each outstanding dependency. For OPP016, distinguish a scheduled task from an actual first attempt.

## Review candidate requirements

Check that each statement names a business outcome, stakeholder need, observable function or quality need. Ask whether the proposed owner agrees, which rule values apply, which exceptions matter, and what an acceptable result would look like. Retain contradictory views with an owner and an evidence request.

## Record the decision

Use the blank findings and requirement-review templates. Confirm who has authority to agree the scope and selected requirements. Mark an item agreed only after the reviewer and evidence are recorded. Keep unanswered questions open and version any later change.

Q01 to Q12 are inherited. Q13 to Q20 add issue prioritization, access and change history, acceptance, quality targets, analytics, marketing evidence and review authority. All questions remain open for review.
''')
put('docs/workstream_handoff.md','''# Handoff between BA Data Analysis and Marketing

Responsibilities and scope are defined in the [workstream responsibilities](workstream_decision.md).

## Business Analysis

Retain the business problem and concise baseline, validate the current process, investigate gaps, discover and classify needs, and define how a selected change will be accepted. Candidate requirements await business validation. Future-process design follows the confirmed findings relevant to the selected scope.

## Data Analysis

Use [DA01 to DA05](../registers/analysis_requests.csv) to define the detailed model comparison, funnel analysis, availability review, customer-reason analysis and financial calculations. Compare the same outlets and periods, preserve model generations and exact variants, and keep enquiry cohorts separate from delivery periods.

The original 80-record XUV 3XO demonstration remains independent of the wider group scenario. It cannot estimate the other models' conversion or causes. Any additional illustrative dataset must be separately labelled and its delivery totals reconciled to the agreed scenario; actual data require authorization and validation.

## Marketing

Use validated audience, customer and offer findings to decide whether a campaign is appropriate. A low-volume model does not automatically receive advertising spend. Follow-up, availability, finance or handover issues may need operational action first. No audience, offer, channel budget or campaign launch has been selected here.

## Feedback to the future process

When an analytical finding changes a BA assumption or candidate requirement, record the source, affected IDs and required review. The future process should address the evidenced barrier. Quantitative findings may support a campaign, a process change, a different commercial action, or further investigation.
''')
# Shared body for the Word document and its readable Markdown copy.
pages=[
 [
 ('title','Mahindra Dealership Gap Analysis and Requirements Discovery'),
 ('subtitle','Business Analysis Report'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.1'),
 ('meta','For the proposed dealership sponsor, sales manager and process owners'),
 ('p','This analysis defines the business needs arising from the current enquiry-to-delivery process. It links recorded gaps to candidate requirements, questions for process owners and observable acceptance examples.'),
 ('h2','Problem statement'),
 ('p','The sample contains bookings past their promised delivery date, enquiries with no recorded contact attempt, missing or overdue follow-up tasks and expired quotations. These records show where the workflow needs review. The causes and suitable changes still need investigation.'),
 ('h2','Business objective'),
 ('p','Improve completed sales while protecting contribution per vehicle and dealership earnings. The illustrative business scenario covers four outlets, 900 deliveries against a plan of 1,080, and ₹3.60 crore profit before tax over an illustrative three-month period. [E01]'),
 ('h2','Objective of the analysis'),
 ('p','Link each gap to evidence, a proposed owner, a candidate requirement and an observable acceptance example. Requirements and implementation priorities await stakeholder validation.'),
 ('h2','Scope'),
 ('p','The detailed BA focus remains the XUV 3XO enquiry-to-delivery process in one pilot unit serving Mumbai–Thane. Detailed model comparison, pricing and cost calculations belong to Data Analysis. Marketing proposals will use validated findings. Campaign design and future-process design are outside the scope of this analysis. [E16]'),
 ('h2','Understand the codes before reading the registers'),
 ('definitions',[
 ('OPP and P','OPP007 is customer purchase opportunity 007. P01 is a process step.'),
 ('G and requirement codes','G01 identifies a gap. BR means business requirement, SR stakeholder requirement, FR functional requirement and NFR nonfunctional requirement. All are candidates for review.'),
 ('AC, Q and RULE','AC identifies a proposed acceptance example, Q an unanswered question and RULE a working rule to confirm. TO-BE means the future process after a change.'),
 ('E and DA','E identifies an evidence source; DA identifies a Data Analysis request.'),
 ]),
 ],
 [
 ('h1','Evidence and process gaps'),
 ('p','The fixed sample cutoff is 28 November 2026 at 00:00 IST. The original 80 enquiries include 60 with a full 30-day observation window and 16 deliveries in that window: 16 ÷ 60 = 26.7%. The other 20 are too recent for that denominator. This sample is independent of the 900-delivery group scenario. [E05, E07]'),
 ('table',['Gap','Recorded pattern','Cases','Process steps to review'],[
 ['G01','Booking past promised delivery','5','P07 to P10'],
 ['G02','No first attempt after the proposed target','4','P01 and P02'],
 ['G03','No designated next action','7','P02, P03, P05, P06'],
 ['G04','Designated next action overdue','12','P02, P03, P05, P06'],
 ['G05','Expired current quote in open Quote sent stage','5','P05 and P06'],
 ],[.55,3.55,.6,2.2]),
 ('p','The five categories contain 33 issue flags across 26 distinct opportunities. G03 and G04 together represent 19 opportunities. A customer case can have more than one issue; each issue must remain visible even when one primary work item is assigned. [E06, E13]'),
 ('h2','Observations and hypotheses'),
 ('definitions',[
 ('Recorded observation','OPP007 has no designated next task and its quotation is expired in the source snapshot.'),
 ('Possible explanation','The owner may have missed the work, failed to log contact, or encountered changed buying plans. None of these causes is confirmed.'),
 ('Candidate need','Sales needs a clear next decision and current quotation terms. A particular automation or CRM feature has not been selected.'),
 ]),
 ('h2','Evidence limitations'),
 ('p','The sample identifies records that require review. Staff walkthroughs and supporting records are needed to establish causes and business impact. The sample counts alone cannot quantify lost revenue or recoverable profit.'),
 ],
 [
 ('h1','Gap analysis and discovery priorities'),
 ('p','The proposed capabilities address gaps G01 to G05. The gap register links each gap to its source evidence, evidence requests and open questions. [E12, E13, E14]'),
 ('table',['Gap','Capability to validate','Proposed review owner'],[
 ['G01','Confirm actual handover and reconcile status; distinguish funding, stock and other dependencies.','Sales, finance, inventory and delivery owners'],
 ['G02','Record the first attempt separately from a task and a conversation; agree the response clock.','Sales manager and CRM administrator'],
 ['G03','Identify a specific next customer decision with one accountable owner and due date.','Sales manager and consultants'],
 ['G04','Review overdue work against actual contact, task completion and customer timing.','Sales manager and consultants'],
 ['G05','Retain current offer terms and validity independently of the next task.','Sales manager and finance controller'],
 ],[.55,4.35,2.0]),
 ('h2','Investigate competing explanations'),
 ('p','For G01, compare a pending finance/allocation case with a case that already looks ready. For G02, inspect routing, staff availability and logging. For G03 and G04, check whether contact occurred and whether the customer is still in market. For G05, examine quote versions, current terms and customer timing.'),
 ('h2','Validation priorities'),
 ('p','High means resolve the interpretation before selecting a future process or making a business commitment. Implementation priority, effort and budget remain open. G01 to G04 have High discovery priority; G05 has Medium discovery priority. Current quote terms are still required for an informed buying decision.'),
 ('p','Identity, financial completeness and access are supporting control requirements from the handoff. Their purpose and scope require review alongside the recorded process gaps.'),
 ],
 [
 ('h1','Worked examples of requirements discovery'),
 ('h2','OPP007 needs a next decision and current terms'),
 ('p','The case is Quote sent, its current quote expired on 19 October, and there is no designated next task. These are two recorded gaps. Ask the sales owner what happened, which customer contact exists and whether the buyer is still considering the purchase. [E05, E06]'),
 ('p','FR03 proposes a linked next task with an owner and due date. FR04 proposes a current quote reference and independent validity. AC03 checks that adding a task clears the missing-task issue while the expired-quote issue remains. The original sample is not changed by this example.'),
 ('h2','OPP005 needs actual handover evidence'),
 ('p','Finance is Approved and stock Allocated, but the order remains Booked after its promised date and has no actual handover date. Check the handover record, preparation, documentation and customer position. Do not conclude that stock or finance caused this delay. [E05, E06, E15]'),
 ('p','FR05 keeps readiness and actual delivery separate. AC04 checks that those two readiness statuses alone cannot mark the vehicle Delivered. The evidence that proves handover and the authority to correct status remain questions for the delivery owner.'),
 ('h2','OPP004 needs dependency confirmation'),
 ('p','Finance documents and allocation are both pending. FR05 and AC05 keep those dependencies visible. A future task does not satisfy an old delivery promise; the owners must confirm the actual outstanding work and feasible commitment.'),
 ('h2','OPP016 needs a first attempt rather than a task label'),
 ('p','The case is New without a logged first attempt, while a task exists for 28 November at 11:00. FR02 and AC02 distinguish that future task from contact that actually occurred. The response target and staffing calendar still need business confirmation.'),
 ('h2','How to record what is discovered'),
 ('p','Capture the participant’s statement with speaker, date and source. Keep the analyst’s interpretation separate. If explanations conflict, leave the related question open and identify the record or owner needed to resolve it. Record findings in the stakeholder findings register.'),
 ],
 [
 ('h1','Candidate business and stakeholder needs'),
 ('p','Business requirements describe the outcome the organization needs. Stakeholder requirements describe what the people involved need to accomplish. The statements below are proposed interpretations of the project objective and BDM handoff; they are not confirmed interview findings. [E01, E04, E08]'),
 ('p','Contribution means deal earnings before shared overhead. It is separate from the vehicle selling price. Profit before tax also deducts the stated operating, depreciation and finance expenses. [E01]'),
 ('table',['ID','Candidate need','Proposed review owner'],[
 ['BR01','Improve completed sales while protecting contribution and dealership earnings.','Dealer sponsor'],
 ['BR02','Provide a reliable view of customer decisions and delivery commitments needing attention.','Sponsor and sales manager'],
 ['BR03','Evaluate a selected change with consistent outcomes, populations, observation windows and attributable costs.','Sponsor, finance controller and data analyst'],
 ['SR01','Sales needs current customer intent, a permitted next action and applicable quote terms.','Sales consultants and manager'],
 ['SR02','Management needs all exceptions visible with one accountable primary action per opportunity.','Sales manager'],
 ['SR03','Delivery and finance owners need dependencies, handover and financial completeness distinguished.','Finance, inventory and delivery owners'],
 ],[.7,4.2,2.0]),
 ('h2','Success measure definition'),
 ('p','The sponsor, finance controller and data analyst need to define the measurement period, baseline, feasible improvement target and success measure. The 180-unit scenario gap is business context; it is not a committed recovery target.'),
 ('h2','How these needs will be reviewed'),
 ('p','Ask each proposed owner whether the need reflects actual work, whether it is within the pilot boundary and what would count as an acceptable outcome. Retain unresolved conditions and distinguish agreement on the business need from agreement on a specific solution.'),
 ],
 [
 ('h1','Candidate functional requirements'),
 ('p','Functional requirements describe the behavior needed from the selected process or system. The following candidates require review before solution design. [E08]'),
 ('table',['ID','Candidate behavior','Trace'],[
 ['FR01','Retain customer and purchase-intent IDs, original enquiry time and source; attach repeat contact to the existing intent.','P01 supporting control'],
 ['FR02','Separate first attempt, conversation and future task; apply the agreed calendar and response target.','G02; P01, P02'],
 ['FR03','Link the designated next task, owner, due date and status; expose missing and overdue actions.','G03, G04; P02, P03, P05, P06'],
 ['FR04','Retain the current quote, exact configuration and validity; keep expiry visible after a task update.','G05; P05, P06'],
 ['FR05','Separate booking, promise, funding, allocation, actual handover and cancellation; confirm handover before Delivered.','G01; P07 to P11'],
 ['FR06','Keep all issue flags while assigning and counting each opportunity once under an agreed work rule.','G01 to G05'],
 ['FR07','Reconcile delivered financial inputs; distinguish missing from zero and retain cancellations and reversals.','P07, P10, P11 supporting control'],
 ],[.6,4.7,1.6]),
 ('h2','Traceability is supplied in the register'),
 ('p','Each candidate row records its source, rationale, related gap and process steps, proposed owner, open questions and acceptance examples. Discovery priority is separate from an implementation commitment. Supporting controls are identified explicitly instead of being presented as new observed faults.'),
 ],
 [
 ('h1','Working rules and quality needs'),
 ('p','A working rule determines how a case is interpreted. The rules below are inherited from the project sources and remain subject to actual business confirmation.'),
 ('table',['Rule','Working interpretation','Confirm with'],[
 ['RULE01','One opportunity represents one purchase intent; repeat contacts remain activities.','Sales and CRM administrator'],
 ['RULE02','Booked remains open; confirmed handover supports Delivered.','Sales and delivery owner'],
 ['RULE03','Follow-up eligibility depends on status and validated contact permission.','Sales manager and sponsor'],
 ['RULE04','First attempt is separate from conversation and task; calendar and target are parameters.','Sales manager'],
 ['RULE05','An open case needs a designated next decision; task completion does not close the sale.','Sales manager'],
 ['RULE06','Quote validity is independent of changes to the next task.','Sales and finance'],
 ['RULE07','Keep every flag but count each opportunity once in workload summaries.','Sales manager'],
 ['RULE08','Delivery, contribution, profit, bookings and cancellations use their stated bases.','Finance and data analyst'],
 ],[.8,4.25,1.85]),
 ('h2','Response settings for validation'),
 ('p','The working assumptions are a first attempt within 30 staffed minutes, Monday–Saturday 10:00–19:00, and a seven-day stage review. Confirm the operating calendar, holidays and staffing before applying these settings. [E04, E07]'),
 ('h2','Access and change history requirements'),
 ('p','NFR01 proposes an agreed access model and reviewable change history for sensitive records. Confirm who may change quote terms, handover status and finance inputs. Roles, retention, audit detail, usability, availability and response-time targets require review.'),
 ],
 [
 ('h1','Proposed acceptance examples'),
 ('p','Acceptance examples make a candidate need observable. They are draft checks for later agreement. User Acceptance Testing (UAT) will assess the selected solution later. The register supplies ten examples with Given, When and expected-result fields; all execution statuses remain Not executed.'),
 ('table',['Example','Given and review action','Expected result to agree'],[
 ['AC02 FR02','OPP016 has no first attempt and a future task. Review response using the proposed clock.','The unattempted response issue remains visible; the future task is not counted as an attempt.'],
 ['AC03 FR03 FR04 FR06','OPP007 has no task and an expired quote. Link a valid future task in a proposed test.','The missing-task issue clears; the expired-quote issue stays until the quote terms are updated through the agreed process.'],
 ['AC04 FR05','OPP005 is Booked with approved finance, allocated stock and no actual handover date.','Readiness alone does not mark Delivered. Establish actual handover evidence and any remaining dependency.'],
 ['AC07 BR03 FR07','One delivered example has a required financial input missing; another has a legitimate zero.','Missing remains unknown and zero stays numeric. Preserve the actual delivery evidence separately.'],
 ],[1.0,2.75,3.15]),
 ('h2','Additional boundaries in the register'),
 ('p','AC01 covers repeat contact without a duplicate intent. AC05 covers both pending delivery dependencies. AC06 covers task completion without a replacement. AC08 retains cancellation and cohort history. AC09 checks overlapping flags and unique counts. AC10 covers confirmation of response settings.'),
 ('h2','Acceptance review'),
 ('p','The authorized owner must agree the business rule, data needed and expected outcome. Later implementation and UAT must show that the selected solution meets the agreed version, including exceptions. Acceptance status is Draft; review and execution remain pending.'),
 ],
 [
 ('h1','Discovery priorities and review questions'),
 ('p','High discovery priority applies where interpretation affects customer commitments, correct record identity, response or financial measurement. Medium marks a design choice needing review after the operating need is clear. These labels do not authorize development or spending.'),
 ('table',['Review topic','Questions','Proposed owner'],[
 ['Current work and evidence','Q01 to Q12 cover the current process. Confirm scope, system practice, calendar, handoffs, quotes, actual delivery and economics.','Current-process review owners'],
 ['Multiple issue flags','Q13 asks how primary assignment and escalation should work without hiding other issues.','Sales manager'],
 ['Access and change history','Q14 asks who may change terms, handover and finance evidence. Q16 asks which quality and timing needs must be specified.','CRM administrator and relevant owners'],
 ['Scope and acceptance','Q15 asks what belongs in the first improvement and which examples demonstrate acceptance.','Sponsor and process owners'],
 ['Analysis and marketing','Q17 defines the analytical comparison. Q18 asks which evidence would justify a marketing response.','Data analyst, BDM and marketing lead'],
 ['Authority and later changes','Q19 identifies the reviewer with authority. Q20 defines the impact review for a later change.','Sponsor and Business Analyst'],
 ],[1.3,3.75,1.85]),
 ('h2','Planned stakeholder reviews'),
 ('p','The five sessions VR01 to VR05 remain planned. Use the elicitation guide to walk through a normal case and an exception, ask neutral follow-up questions and confirm the participant’s understanding. Record participants, dates, evidence, findings and review outcomes when each session takes place.'),
 ('h2','Record findings before closing a question'),
 ('p','The findings template distinguishes observed evidence, stakeholder statements, assumptions and hypotheses. If an answer conflicts with another source, identify the evidence and decision owner needed to resolve it. All 20 questions remain open for review.'),
 ],
 [
 ('h1','Workstream responsibilities and review requirements'),
 ('p','Business Analysis defines the business need, process gaps, candidate requirements and acceptance criteria. Data Analysis assesses model performance, costs and the factors affecting sales. Marketing uses validated findings to develop appropriate campaign proposals.'),
 ('h2','Data analysis scope'),
 ('p','The analytical scope covers model results against targets and trends (DA01), customer and funnel progression (DA02), availability and delivery dependencies (DA03), costs and earnings (DA04), and evidence for a marketing response (DA05). These analyses are planned.'),
 ('p','Compare consistent outlets, periods, exact variants and observation windows. The 80-record XUV 3XO sample supports the process review; model-wide conclusions require a separate dataset covering the relevant models.'),
 ('h2','Marketing response criteria'),
 ('p','Low suitable demand or a misunderstood proposition may support an audience or message test after investigation. Poor follow-up, unavailable vehicles or unconfirmed handover may need operational action. A low sales count alone does not approve a campaign or budget.'),
 ('h2','Requirements review'),
 ('bullets',[
 'Confirm the current process and the evidence behind the gaps in the selected scope.',
 'Agree or revise candidate requirements, working rules and observable acceptance examples.',
 'Record the decision authority, conditions, unresolved dependencies and scope priorities.',
 'Use relevant analytical findings to select the change and then prepare the TO-BE process and formal requirements.',
 ]),
 ('p','Root causes, candidate requirements and implementation priorities require business review before the future process is finalized.'),
 ('h2','Evidence references'),
 ('source','The evidence register identifies the CRM records and diagnosis (E05 and E06), current-process analysis and registers (E12 to E15), and BDM handoff (E08). It provides the source paths and evidence status.'),
 ('source','Supporting registers link gaps, requirements, working rules, acceptance examples and open questions. Review templates support evidence collection and requirement decisions.'),
 ],
]
lines=[]
for blocks in pages:
 for b in blocks:
  k=b[0]
  if k in ['title','h1','h2']:lines +=[{'title':'# ','h1':'## ','h2':'### '}[k]+b[1],'']
  elif k=='subtitle':lines+=['**'+b[1]+'**','']
  elif k=='table':
   lines+=['| '+' | '.join(b[1])+' |','|'+'|'.join(['---']*len(b[1]))+'|']+['| '+' | '.join(row)+' |' for row in b[2]]+['']
  elif k=='bullets':lines+=['- '+x for x in b[1]]+['']
  elif k=='definitions':lines+=['**'+a+'.** '+text for a,text in b[1]]+['']
  else:lines+=[b[1],'']
put('docs/gap_analysis_and_requirements_discovery.md','\n'.join(lines))
put('README.md','''# Gap Analysis and Requirements Discovery

Prepared by Yash Bodhare | 28 November 2026 | Version 1.1

**Status: discovery materials prepared; causes, requirements and implementation priorities await business validation.**

## Purpose

Link the five recorded process gaps to clear questions, candidate requirements and proposed acceptance examples. The BA focus remains the XUV 3XO enquiry-to-delivery process in one pilot unit serving Mumbai–Thane.

Detailed model-performance comparison and cost analysis belong in Data Analysis. Marketing proposals follow validated findings. The analytical requests define the scope for subsequent investigation. Campaign and future-process design depend on the relevant findings.

## Start here

- [Word analysis](Mahindra_BA_Step_03_Gap_Analysis_and_Requirements_Discovery.docx)
- [Readable analysis](docs/gap_analysis_and_requirements_discovery.md)
- [Workstream responsibilities](docs/workstream_decision.md)
- [Requirements discovery guide](docs/elicitation_guide.md)
- [Data Analysis and Marketing handoff](docs/workstream_handoff.md)

OPP is a customer purchase opportunity. P identifies a process step and G a gap. BR is a business requirement, SR a stakeholder need, FR a function and NFR a quality need. AC identifies a draft acceptance example, Q a question and RULE a working rule. These codes have different purposes.

## Working registers

| Register | What it provides |
|---|---|
| [Gap analysis](registers/gap_analysis.csv) | G01 to G05, source counts, competing explanations, owners and candidate needs |
| [Candidate requirements](registers/candidate_requirements.csv) | 14 proposed business, stakeholder, functional and quality needs with traceability |
| [Working rules](registers/business_rules.csv) | Eight source-defined rules and the parameters still to confirm |
| [Acceptance examples](registers/acceptance_examples.csv) | Ten proposed checks; no execution or UAT pass is recorded |
| [Validation questions](registers/validation_questions.csv) | Q01 to Q12 retained, Q13 to Q20 added, all open |
| [Analysis requests](registers/analysis_requests.csv) | DA01 to DA05 for the separate Data Analysis workstream |
| [Decisions](registers/decision_log.csv) | Scope boundaries and pending review decisions |
| [Sources](registers/source_register.csv) | Exact project paths, source uses and evidence status |

High and Medium indicate discovery urgency. They are not agreed implementation priorities. No candidate is marked approved.

## Evidence and templates

The original records still show five overdue bookings, four unattempted enquiries, seven missing tasks, twelve overdue tasks and five expired open quotations. These overlap: 33 flags relate to 26 opportunities. Their causes and financial loss remain unverified.

The [evidence snapshot](data/evidence_snapshot.json) contains four cases from the current-process analysis. Use the blank [findings template](templates/stakeholder_findings.csv) and [requirement review template](templates/requirement_review.csv) during real reviews. Review findings and acceptance results remain pending.

## Check and rebuild

From the project root:

```bash
python3 ba/step-03/scripts/validate_step_03.py
```

The validator uses the Python standard library. To rebuild the Word document and supporting registers with python-docx installed:

```bash
python3 ba/step-03/scripts/build_step_03.py
```

Rebuilding preserves the original commercial and current-process source records. The source snapshot guard identifies an unreviewed source change. Render and review all Word pages after a document edit.

## Next decision

Review the current process, resolve evidence and authority questions, agree the selected needs and acceptance criteria, then use relevant analytical findings to design the future process and formal requirements. The candidate requirements and business rules await review.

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
    d.core_properties.title='Mahindra Dealership Gap Analysis and Requirements Discovery'
    d.core_properties.subject='Business Analysis Report'
    d.core_properties.author='Yash Bodhare'
    d.core_properties.keywords='Mahindra, Business Analyst, gap analysis, requirements discovery, portfolio'
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=footer.add_run('Gap Analysis  |  '); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string('555555')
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
