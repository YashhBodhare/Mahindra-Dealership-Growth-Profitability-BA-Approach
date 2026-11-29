"""Build the BA initiation document and its supporting review registers.

Run with a Python environment containing python-docx. Existing BDM files are
inputs and are never rewritten by this script.
"""
from pathlib import Path
import csv
import json
from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

STEP = Path(__file__).resolve().parents[1]
PROJECT = STEP.parents[1]
NAME = 'Mahindra_BA_Step_01_Project_Initiation_and_Scope'

# The same content supplies the Word document and the readable Markdown copy.
pages = [
 [
  ('title', 'Mahindra Dealership Project Initiation and Scope'),
  ('subtitle', 'Business Analyst Step 1'),
  ('meta', 'Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.0'),
  ('meta', 'Audience: proposed dealership sponsor and functional leads'),
  ('p', 'We propose a focused review of how Mahindra XUV 3XO enquiries become delivered vehicles in Mumbai–Thane. This document defines the business need, the boundaries of the Business Analyst work and the evidence needed to proceed.'),
  ('h2', 'Problem statement'),
  ('p', 'The BDM case study contains enquiries with no recorded first contact attempt, missing or overdue follow-up tasks, expired quotations and bookings past their promised delivery date. These gaps make it difficult to establish who should act next, which offer is current and whether a booked vehicle has actually been handed over.'),
  ('p', 'The dealership needs a consistent way to verify each case and manage the work between sales, finance, inventory and delivery. The frequency and causes of these issues in an actual dealership still require validation.'),
  ('h2', 'Business objective'),
  ('p', 'Improve the progression of genuine customer enquiries to delivered vehicles while controlling avoidable follow-up gaps, delivery delays and the cost of the improvement.'),
  ('h2', 'BA objective for Step 1'),
  ('p', 'Prepare a clear basis for the investigation: agree what process to examine, identify the people responsible, list the evidence to obtain and propose how success will be measured. Step 1 is complete when the relevant business owners confirm this scope and record any conditions.'),
  ('h2', 'Decision requested from the business sponsor'),
  ('p', 'Confirm the proposed investigation scope, nominate the process owner and arrange access to the people and records needed for validation. CRM spending, system changes and a pilot launch require later decisions.'),
  ('meta', 'Independent portfolio case study. Operational examples are labelled SYNTHETIC_OPERATIONS. Business review and implementation remain pending.'),
 ],
 [
  ('h1', 'Evidence behind the proposed investigation'),
  ('p', 'The BDM operational sample is a constructed example, labelled SYNTHETIC_OPERATIONS, with a cutoff of 28 November 2026 at 00:00 IST. It identifies useful cases to investigate; it does not establish actual dealership performance. [S2–S4]'),
  ('h2', 'The starting sales baseline'),
  ('p', 'The sample contains 80 distinct purchase enquiries. Sixty have been observed for a full 30 days after the original enquiry, and 16 of those reached delivery within that time. The example delivery rate is therefore 16 ÷ 60 = 26.7%. The other 20 enquiries are too recent for that calculation. [S3]'),
  ('table', ['Observed record gap', 'Cases', 'What the BA must verify'], [
    ['Booking past its promised delivery date', '5', 'Actual handover, record accuracy and outstanding dependencies'],
    ['No first attempt after the proposed response window', '4', 'Routing, staff availability and whether a response was logged'],
    ['Missing or overdue designated next action', '19', 'Actual customer contact, task ownership and the next decision'],
    ['Expired quote on an open Quote sent opportunity', '5', 'Current terms, customer intent and quote version rules'],
    ['Distinct opportunities affected across these gaps', '26', 'One work item per opportunity, retaining all relevant issue flags'],
  ], [2.20, 0.70, 4.00]),
  ('p', 'The four gap categories overlap. Their counts total 33 issue flags across 26 distinct opportunities. Adding the category counts would overstate the number of customers requiring review. [S4]'),
  ('h2', 'Example of a follow up gap'),
  ('p', 'OPP007 has an expired quotation and no designated next action. Assigning a follow-up task would address one gap. Sales must also confirm the customer’s buying plans and establish current quotation terms. [S2, S4]'),
  ('h2', 'Example of a delivery status gap'),
  ('p', 'OPP005 shows approved finance and allocated stock but remains Booked after its promised date. The BA must check handover records and speak with the delivery owner before deciding whether delivery failed, another dependency remains or the status needs updating. [S2, S4]'),
 ],
 [
  ('h1', 'Scope of the BA work'),
  ('p', 'The proposed starting scope is one dealership operating unit serving Mumbai–Thane, focused on XUV 3XO purchase enquiries. The sponsor must confirm the actual branch, covered enquiry sources and responsible teams.'),
  ('p', 'The process starts when an enquiry is received and its original time is recorded. It ends with confirmed vehicle handover or a recorded lost or cancelled outcome. Test drives, quotations, booking, finance and stock handoffs fall within this boundary.'),
  ('table', ['Process area', 'Work included in the BA investigation'], [
    ['Enquiry receipt and assignment', 'Validate duplicate handling, the first-response clock, owner assignment and absence cover.'],
    ['Qualification and test drive', 'Understand customer needs, purchase timing, appointment outcomes and rescheduling.'],
    ['Follow up', 'Validate the designated next action, due date, completion outcome and escalation.'],
    ['Quotation and booking', 'Validate current quote versions, validity, booking evidence and cancellation handling.'],
    ['Finance stock and delivery', 'Confirm dependency ownership, promised dates, actual handover and status updates.'],
    ['Records and measurement', 'Agree record keys, event evidence and consistent definitions for delivery and contribution.'],
  ], [1.70, 5.20]),
  ('h2', 'Work outside the current scope'),
  ('bullets', [
    'Running paid campaigns, setting vehicle prices or authorizing broad discounts.',
    'Purchasing stock, approving customer credit or changing the manufacturer’s production processes.',
    'Replacing the full CRM, building integrations or rolling changes out across a dealer network.',
    'Launching the reminder pilot or claiming a measured sales or profit improvement.',
  ]),
  ('h2', 'What is produced at this step'),
  ('p', 'Step 1 produces this initiation and scope document, an initial stakeholder register, open questions, a decision log and a validation plan. Detailed current and future process maps, the BRD, system requirements and UAT assets follow after scope confirmation. HubSpot remains a reference from the BDM work; the current CRM and any solution choice require validation. [S1]'),
 ],
 [
  ('h1', 'People and responsibilities'),
  ('p', 'The roles below are proposed for validation. Yash Bodhare prepared this artifact. Dealership representatives have not yet been named or recorded as having approved the scope.'),
  ('table', ['Role', 'Responsibility in this investigation'], [
    ['Dealer commercial lead or sponsor', 'Confirm the business need, scope, process owner, resources and eventual success targets.'],
    ['Sales manager', 'Validate day-to-day enquiry handling, owner cover, follow-up rules and escalation. Proposed process owner.'],
    ['Sales consultants', 'Explain actual customer conversations, task recording, test drives, quotes and workload.'],
    ['Finance coordinator', 'Explain customer finance documents, approval stages and the handoff back to sales.'],
    ['Finance controller', 'Validate transaction contribution, discounts, costs, cancellations and reversals.'],
    ['Inventory and delivery coordinator', 'Verify allocation, readiness, promised dates, actual handover and order status.'],
    ['CRM administrator or IT representative', 'Confirm the system in use, available records, permissions, logging and change constraints.'],
    ['Data analyst', 'Check record links, event timing, denominators and the proposed measurement definitions.'],
    ['Customer representative and marketing lead', 'Validate buying and communication needs through research authorized by the business.'],
    ['Business Analyst Yash Bodhare', 'Organize validation, document scope and findings, maintain questions and record review decisions.'],
  ], [1.85, 5.05]),
  ('h2', 'How responsibility will be confirmed'),
  ('p', 'The sponsor should nominate one process owner. Each function should identify a representative who can confirm its facts and rules. Sales retains an accountable owner for each customer opportunity while finance, inventory and delivery own their specific dependencies.'),
  ('p', 'The stakeholder register records the proposed roles, evidence they should provide and their current confirmation status. Functional review confirms the accuracy of the relevant process facts; the sponsor confirms the investigation boundary.'),
 ],
 [
  ('h1', 'Plan for validating the scope'),
  ('p', 'Use the sequence below once the sponsor has arranged access and representatives. Meeting dates, effort and completion dates must be agreed with those people. No interviews or operational walkthroughs are recorded as completed.'),
  ('numbered', [
    ('Confirm the business need', 'Meet the sponsor and sales manager to confirm the dealership unit, customer segment and decision this work must support. Record the agreed problem statement, boundaries and process owner.'),
    ('Walk through real sales work', 'Ask sales staff to demonstrate an enquiry from receipt to its current stage. Check assignment, first contact, the next task, test-drive outcomes and quotation handling. Use OPP007 as an example of the questions to test.'),
    ('Reconcile booked deliveries', 'Review order and handover evidence with finance, inventory and delivery. Compare a case with pending dependencies, such as OPP004, with an apparently ready case, such as OPP005. Record the actual reason and responsible function.'),
    ('Check records and measurement', 'Confirm the CRM in use, available event history and the links between opportunities, tasks, quotes and orders. Agree how staffed response time, delivery dates and transaction contribution can be verified.'),
    ('Review and record the scope decision', 'Present the validated findings and remaining questions to the sponsor and functional owners. Update the scope and record agreement, conditions or requested changes before detailed process analysis.'),
  ]),
  ('h2', 'Evidence to request'),
  ('p', 'Request an authorized extract of enquiries, activities, quotations and orders, together with the staffing calendar, owner roster, handover evidence and finance definitions. Preserve original enquiry times and relevant quote versions. Use anonymized records where possible; customer research requires the business’s authorization.'),
  ('h2', 'Questions that need an owner'),
  ('bullets', [
    'Which dealership unit and enquiry sources are covered, and which CRM is actually used?',
    'What counts as a first attempt, which hours are staffed and how is absence covered?',
    'What proves vehicle handover, and who corrects an outdated booking status?',
    'Who validates the baseline, contribution calculation and eventual improvement targets?',
  ]),
  ('p', 'The open-question register assigns proposed owners and evidence requests. These questions remain open until their answers are recorded and reviewed.'),
 ],
 [
  ('h1', 'Success measures and operating limits'),
  ('p', 'The measures below are proposals for review. Live baselines and numerical improvement targets must be agreed after checking actual records. The inherited 30-minute response target and staffed calendar are BDM assumptions awaiting confirmation. [S3]'),
  ('table', ['Measure', 'Proposed definition', 'Validation owner'], [
    ['Timely first attempt', 'Among enquiries whose response window has elapsed, the percentage with a first attempt within the agreed staffed-time limit.', 'Sales manager'],
    ['Next action coverage', 'Open contactable opportunities with a valid designated next task and due time ÷ all open contactable opportunities.', 'Sales manager'],
    ['Delivery on promise', 'Among eligible orders due in the review period, the percentage handed over by the original agreed date. Retain original dates and agree cancellation treatment.', 'Delivery owner'],
    ['Delivery within 30 days', 'Among enquiries with a complete 30-day observation window, the percentage delivered within 30 days of original receipt.', 'Data analyst'],
    ['Contribution after change costs', 'Compare delivered transaction contribution for equivalent populations, then deduct additional change costs once. Agree all inputs and any trial comparison before use.', 'Finance controller'],
  ], [1.45, 4.10, 1.35]),
  ('p', 'Transaction contribution is the amount left from a vehicle sale and related net income after the vehicle purchase cost and direct selling and delivery costs. Finance must validate incentives, discounts and reversals. Fixed overhead is excluded, so contribution is not net profit. Missing financial inputs remain missing. [S3]'),
  ('h2', 'Main assumptions and risks'),
  ('bullets', [
    'The sample may differ from daily practice. Validate the process against authorized records and staff walkthroughs.',
    'Old statuses or incomplete activity logs may create apparent service failures. Reconcile records before assigning a cause.',
    'Extra reminders may add work without solving capacity or handoff problems. Review staff capacity and escalation before proposing automation.',
    'Access to people, operational records and customer contact permission is a dependency. The sponsor must arrange it before validation can be completed.',
  ]),
  ('h2', 'Budget and timing'),
  ('p', 'No implementation budget or delivery schedule is approved in this step. The BDM pilot contains planning assumptions that require separate review. The business must confirm available effort, cost limits and timing before committing to a change. [S6]'),
 ],
 [
  ('h1', 'Completion and review decision'),
  ('p', 'The document and initial registers are prepared. Step 1 remains open for business validation. Preparing the artifacts does not record stakeholder agreement.'),
  ('table', ['Completion check', 'Current status'], [
    ['Problem statement and proposed scope are documented', 'Prepared for review'],
    ['Sponsor process owner and functional representatives are named', 'Awaiting confirmation'],
    ['Evidence access and validation responsibilities are agreed', 'Awaiting confirmation'],
    ['Measures and the method for setting targets are reviewed', 'Awaiting confirmation'],
    ['Scope decision conditions and unresolved items are recorded', 'Awaiting business review'],
  ], [4.95, 1.95]),
  ('h2', 'Decision record'),
  ('p', 'The sponsor’s review should record one outcome: agree the investigation scope, agree it with stated conditions, or request revision. Include the reviewer, date, rationale and owner for every condition. No sponsor approval has been recorded.'),
  ('p', 'After confirmation, the next BA task is to validate and map the current enquiry-to-delivery process, including exception paths and handoffs, before designing a future process.'),
  ('h2', 'Terms used in this document'),
  ('definitions', [
    ('Opportunity', 'One distinct customer purchase intent. Repeated contact about that intent remains part of the same opportunity.'),
    ('Designated next action', 'The selected next task for an open opportunity, with an owner and due time.'),
    ('CRM', 'Customer relationship management system, used to record customers, sales work and outcomes.'),
    ('BRD and UAT', 'Business Requirements Document and User Acceptance Testing. These are later BA deliverables.'),
  ]),
  ('h2', 'Project sources'),
  ('source', '[S1] BDM Step 4 role handoff. Proposed BA responsibilities and acceptance examples.'),
  ('source', '[S2] BDM Step 4 recommendation. Gap interpretation and worked opportunity cases.'),
  ('source', '[S3] BDM Step 3 metric definitions and source metrics. Sample counts, timing and contribution basis.'),
  ('source', '[S4] BDM Step 4 diagnosis. Gap counts, overlap and opportunity identifiers.'),
  ('source', '[S5] BDM Step 3 data dictionary. Initial record and field definitions.'),
  ('source', '[S6] BDM Step 4 pilot brief. Proposed trial and unapproved planning assumptions.'),
  ('source', 'Exact project paths and evidence status are recorded in source_register.csv.'),
 ],
]

# Revision 1.2 uses public manufacturer prices for named configurations.
# Volumes, contribution per vehicle and shared costs remain teaching assumptions.
scenario_models = [
    # model, named price benchmark, sample units, public ex-showroom price, assumed contribution per unit, source
    ['XUV 3XO','AX5 Petrol',300,999900,65000,'P1'],
    ['Scorpio N','Z8S Petrol 2WD',240,1778834,110000,'P2'],
    ['XUV 7XO','AX7L Diesel AWD',180,2594000,120000,'P3'],
    ['Thar OG','AXT Diesel 2WD MT',120,1032000,95000,'P4'],
    ['Bolero','B6 Diesel',60,937000,50000,'P5'],
]
price_sources = [
    ['P1','XUV 3XO AX5 Petrol',999900,'https://auto.mahindra.com/own-online/variant-selection?isUpdate=true&pid=X3XOM104818095849','Mahindra XUV 3XO variant selection'],
    ['P2','Scorpio N Z8S Petrol 2WD',1778834,'https://auto.mahindra.com/own-online/variant-selection?pid=SCNM098718082261','Mahindra Scorpio N variant selection'],
    ['P3','XUV 7XO AX7L Diesel AWD',2594000,'https://auto.mahindra.com/own-online/variant-selection?pid=X7XO','Mahindra XUV 7XO variant selection'],
    ['P4','Thar OG AXT Diesel 2WD MT',1032000,'https://auto.mahindra.com/blog/mahindra-thar-prices-and-variants-explained.html','Mahindra Thar prices and variants explained'],
    ['P5','Bolero B6 Diesel',937000,'https://auto.mahindra.com/own-online/variant-selection?pid=BOL','Mahindra Bolero variant selection'],
]
scenario_overhead = 39000000
scenario_depreciation = 2400000
scenario_finance_cost = 4500000
scenario_target_units = 1080

def scenario_totals():
    totals = dict(units=0,vehicle_value_at_listed_prices_inr=0,
                  transaction_contribution_inr=0)
    for model,variant,units,price,contribution,source in scenario_models:
        totals['units'] += units
        totals['vehicle_value_at_listed_prices_inr'] += units*price
        totals['transaction_contribution_inr'] += units*contribution
    totals['dealer_accounting_revenue_inr']=None
    totals['dealer_acquisition_cost_inr']=None
    totals['operating_overhead_inr']=scenario_overhead
    totals['depreciation_inr']=scenario_depreciation
    totals['finance_cost_inr']=scenario_finance_cost
    totals['profit_before_tax_inr']=totals['transaction_contribution_inr']-scenario_overhead-scenario_depreciation-scenario_finance_cost
    totals['planning_target_units']=scenario_target_units
    totals['units_below_planning_target']=scenario_target_units-totals['units']
    return totals

def cr(amount):
    return f'{amount/10000000:.2f}'

def inr(amount):
    digits=str(amount)
    if len(digits)<=3:return '₹'+digits
    head,tail=digits[:-3],digits[-3:]
    parts=[]
    while head:parts.insert(0,head[-2:]);head=head[:-2]
    return '₹'+','.join(parts+[tail])

totals=scenario_totals()
model_display=[]
for model,variant,units,price,contribution,source in scenario_models:
    model_display.append([model+' '+variant+' ['+source+']',inr(price),str(units),f'{units*price/10000000:.3f}'])
model_display.append(['Total','-',str(totals['units']),f'{totals["vehicle_value_at_listed_prices_inr"]/10000000:.3f}'])

pages[0] = [
 ('title','Mahindra Dealership Project Initiation and Scope'),
 ('subtitle','Business Analyst Step 1'),
 ('meta','Prepared by Yash Bodhare  |  28 November 2026  |  Version 1.2'),
 ('meta','Official public car prices with illustrative sales volumes and dealer earnings'),
 ('p','This case models 900 deliveries across four hypothetical Mumbai–Thane outlets over three months. Using the named variants and official ex-showroom prices, their vehicle value is ₹137.39 crore. The separate dealer earnings scenario gives ₹3.60 crore profit before tax. Volumes and earnings are assumptions, not reported Mahindra results.'),
 ('p','For XUV 3XO AX5 Petrol, the listed car price is ₹9,99,900. The ₹65,000 used later is an assumed amount the dealer retains per sale after direct costs. It is not the car’s selling price. [P1]'),
 ('h2','Problem statement'),
 ('p','The example business delivers 900 vehicles against an assumed plan of 1,080, leaving a gap of 180 vehicles. Separately, the detailed enquiry sample shows missing follow-up, expired quotes and bookings past their promised dates. Management needs to understand which customer and process issues warrant action, and which changes could improve completed sales and profit.'),
 ('p','The sales gap is a reason to investigate. The sample issues do not prove why the group missed its plan or that all 180 sales could be recovered.'),
 ('h2','Business objective'),
 ('p','Improve completed vehicle sales while protecting the amount earned from each sale and the profit remaining after dealership expenses.'),
 ('h2','How to read the OPP codes'),
 ('p','OPP means sales opportunity: one customer’s specific purchase enquiry. OPP005 identifies sample enquiry 005; OPP007 identifies sample enquiry 007. Repeated calls about the same purchase stay under the same code. A designated next action is the selected next task, with an owner and due date.'),
 ('h2','BA objective for Step 1'),
 ('p','Define the problem and scope, identify the people and records needed, and plan how to validate the causes. The first detailed investigation focuses on the XUV 3XO enquiry-to-delivery process.'),
 ('h2','Decision needed from the business sponsor'),
 ('p','Confirm the investigation boundary, process owner and access to evidence. System changes, spending and a pilot launch require later decisions.'),
]

financial_page = [
 ('h1','Official car prices and sample sales value'),
 ('p','The car prices below were checked on Mahindra’s official Indian website on 28 November 2026. Each row names the priced variant. These are indicative ex-showroom prices, not a final Mumbai–Thane on-road quotation. Price sources P1 to P5 are listed at the end. [S9]'),
 ('p','Only the volumes are simulated. For this calculation, every vehicle in a row uses that row’s benchmark variant and listed price. An actual dealership would sell a mix of configurations and invoice prices.'),
 ('table',['Model and named variant','Price per car','Units','Value ₹ crore'],model_display,[2.85,1.30,.60,2.15]),
 ('h2','Two different calculations'),
 ('p','Car sales value: 300 XUV 3XO AX5 Petrol vehicles × ₹9,99,900 per car = ₹29,99,70,000, or ₹29.997 crore.'),
 ('p','Dealer contribution example: 300 vehicles × ₹65,000 assumed retained amount per car = ₹1,95,00,000, or ₹1.95 crore. This is an assumption about dealer earnings after direct costs; it is not a selling price.'),
 ('p','The ₹137.39 crore total is the value of the sample vehicles at public list prices. It is not verified dealer accounting revenue or profit. Tax treatment, discounts, rebates and recognized income require dealer finance records.'),
 ('p','The premium SUV benchmark is now the currently listed XUV 7XO. The earlier BDM files retain their original historical model references. [P3]'),
]

finance_page = [
 ('h1','Illustrative dealer earnings and profit'),
 ('p','Public car prices do not establish dealer profit. The retained amounts below are teaching assumptions after vehicle acquisition and direct selling costs, including any recognized related net income. Actual dealer purchase costs, incentives and margins have not been verified. [S7]'),
 ('table',['Model or expense','Assumed per car','Total ₹ crore'],[
     ['XUV 3XO contribution for 300 vehicles','₹65,000','1.95'],
     ['Scorpio N contribution for 240 vehicles','₹1,10,000','2.64'],
     ['XUV 7XO contribution for 180 vehicles','₹1,20,000','2.16'],
     ['Thar OG contribution for 120 vehicles','₹95,000','1.14'],
     ['Bolero contribution for 60 vehicles','₹50,000','0.30'],
     ['Total contribution before shared expenses','-','8.19'],
     ['Less operating overhead such as staff rent and administration','-','3.90'],
     ['Less depreciation','-','0.24'],
     ['Less finance cost','-','0.45'],
     ['Illustrative profit before tax','-','3.60'],
 ],[4.20,1.35,1.35]),
 ('p','₹8.19 crore assumed contribution − ₹3.90 crore overhead − ₹0.24 crore depreciation − ₹0.45 crore finance cost = ₹3.60 crore illustrative profit before tax. Income tax is not modelled.'),
 ('p','This earnings model is separate from the public price calculation. The earlier invented vehicle purchase costs have been removed; dealer accounting revenue and acquisition cost remain unverified until finance supplies them.'),
 ('h2','What the sales gap means'),
 ('p','The assumed quarterly plan is 1,080 deliveries. The scenario shows 900, leaving 180 fewer deliveries, or 16.7% below plan. The BA must validate the plan and examine customer demand, fit, follow-up, finance and stock constraints.'),
 ('p','The gap does not establish 180 lost customers or a recoverable profit amount. A change must be supported by evidence about the affected opportunities and its additional costs.'),
]

# Explain the two evidence levels before presenting any individual OPP case.
pages[1][1]=('p','Two separate datasets support this case: the larger business scenario describes the group’s scale; the original 80-record enquiry sample demonstrates how the BA investigates individual cases. The 80 records are not the group’s total enquiries, and their 16 deliveries do not reconcile to the separate 900-unit scenario. [S3, S4, S7]')
pages[1][2]=('h2','What the 80 enquiry records represent')
pages[1][3]=('p','The constructed CRM sample, labelled SYNTHETIC_OPERATIONS, has a cutoff of 28 November 2026 at 00:00 IST. Sixty of its 80 purchase enquiries have a full 30-day observation window; 16 of those reached delivery within that window. The example rate is 16 ÷ 60 = 26.7%. The other 20 are too recent for that calculation. [S3]')
pages[2][1]=('p','The business overview covers the hypothetical four-outlet group and five model groups. The first detailed BA investigation is narrower: the XUV 3XO enquiry-to-delivery process in one pilot operating unit. It is the highest-volume model in the invented scenario, and the existing BDM records provide a starting case sample. The sponsor must validate this initial focus.')
pages[2][-1]=('p','Step 1 produces this document, the illustrative business baseline and initial stakeholder, question, decision and source registers. Detailed current and future process maps, the Business Requirements Document and testing assets follow after scope confirmation. HubSpot remains a BDM reference; the current CRM and solution choice need validation. [S1]')

documents_page = [
 ('h1','Documents needed and how the BA will use them'),
 ('p','The sales overview shows the size of the business. The BA then needs records that connect those totals to customer decisions and operational work. Each source below answers a different question.'),
 ('table',['Document or record','What the BA needs to establish'],[
     ['Sales summary by model and outlet','How many vehicles were delivered, in which period, and how the total compares with the agreed plan.'],
     ['Finance statement and transaction costs','How revenue, direct costs, contribution, overhead and profit reconcile. Which values are missing or assumed.'],
     ['CRM enquiries activities and tasks','Who owns each purchase case, what contact took place and which next action is due.'],
     ['Quotations and booking records','Which offer was current, when it expired and what the customer accepted or cancelled.'],
     ['Finance stock and handover records','Which dependency held up a booking and when the vehicle was actually handed over.'],
     ['Staff calendar and operating rules','When staff are available, how responsibilities transfer and which response or escalation rules apply.'],
 ],[2.05,4.85]),
 ('h2','How the investigation becomes BA documentation'),
 ('numbered',[
     ('Confirm the business need','Use the sales and finance summaries to validate the problem and scope. Record agreed objectives, assumptions and the people responsible.'),
     ('Understand the current process','Interview staff and walk through actual cases. Produce the current process map and a gap analysis supported by records.'),
     ('Agree an improvement and its requirements','Compare feasible changes, describe the future process and prepare the Business Requirements Document. Add functional or system requirements when a selected change needs them.'),
     ('Define how the change will be accepted','Link requirements to acceptance criteria and user testing. Measure sales, contribution, total change costs and profit after implementation.'),
 ]),
 ('p','These are planned stages. This Step 1 document does not claim that interviews, requirements approval, testing or a pilot have already taken place.'),
]

# Maintain both contribution and profit as distinct outcome measures.
measure_table=pages[5][2]
measure_table[2][-1]=['Contribution and profit','Track delivered transaction contribution and profit before tax separately. Include the cost of a proposed change once, and use equivalent periods and populations for comparisons.','Finance controller']
pages = [pages[0],financial_page,finance_page,pages[1],pages[2],pages[3],documents_page,pages[5],pages[6]]
pages[-1].pop()
pages[-1] += [
 ('source','[S7] Mixed evidence baseline. Public-price vehicle values and separate assumed dealer earnings; volumes remain simulated.'),
 ('source','[S8] Earlier showroom presentation. Reference for a clear model-by-model sales and contribution structure; its numbers are not reused.'),
 ('source','[S9] Official Mahindra price register. Named variants, listed ex-showroom prices, source URLs and verification date.'),
 ('source','Exact project paths and evidence status are recorded in source_register.csv.'),
]
price_page = [
 ('h1','Verified Indian price sources'),
 ('p','The following public manufacturer pages were checked on 28 November 2026. The document uses the exact named variants and displayed prices below. Final invoice prices remain subject to the applicable configuration, location and the manufacturer’s price terms.'),
]
for source_id,variant,price,url,title in price_sources:
    price_page.extend([
       ('h2',source_id+' '+variant),
       ('p','Listed ex-showroom price '+inr(price)+'. Source '+title+'.'),
       ('link','Open official Mahindra source',url),
    ])
price_page.extend([
 ('h2','What still requires a dealer quote'),
 ('p','These benchmarks are not final Mumbai–Thane on-road offers. Obtain a dated written quote for the exact configuration, registration, insurance, accessories and discounts before using an actual customer price.'),
])
pages.append(price_page)

stakeholders = [
 ['ST01','Dealer commercial lead or sponsor','Name to confirm','Confirm scope resources process owner and success targets','Business decision and authorized access','Proposed role'],
 ['ST02','Sales manager','Name to confirm','Validate routing follow up staffing and escalation','Operating rules owner roster and walkthrough','Proposed process owner'],
 ['ST03','Sales consultants','Names to confirm','Explain actual sales work and customer conversations','Activities tasks quotes appointments and workload','Proposed participants'],
 ['ST04','Finance coordinator','Name to confirm','Validate customer finance stages and handoffs','Finance status timeline and pending documents','Proposed role'],
 ['ST05','Finance controller','Name to confirm','Validate contribution costs reversals and discounts','Approved finance definitions and reconciliation','Proposed role'],
 ['ST06','Inventory and delivery coordinator','Name to confirm','Validate allocation readiness promise and actual handover','Stock allocation order and handover evidence','Proposed role'],
 ['ST07','CRM administrator or IT representative','Name to confirm','Confirm current system access logging and feasibility','System overview permissions and event exports','Proposed role'],
 ['ST08','Data analyst','Name to confirm','Validate record links timing denominators and metrics','Reconciled baseline and measure definitions','Proposed role'],
 ['ST09','Customer representative and marketing lead','Names to confirm','Validate buying and communication needs','Authorized research and communication rules','Proposed participants'],
 ['ST10','Business Analyst','Yash Bodhare','Prepare initiation artifacts and organize validation','Scope document questions registers and review record','Artifact author confirmed; live engagement pending'],
]

questions = [
 ['Q01','High','Which dealership unit product boundary and enquiry sources are covered?','Dealer sponsor','Named site and agreed boundaries','Open'],
 ['Q02','High','Which CRM is used and what source records and event history are available?','CRM administrator','System walkthrough and authorized record inventory','Open'],
 ['Q03','High','What counts as a first attempt and which staffing calendar and response target apply?','Sales manager','Agreed timing rule calendar holidays and absence cover','Open'],
 ['Q04','High','How are next actions assigned completed replaced and escalated?','Sales manager','Walkthrough of tasks and unavailable owner cases','Open'],
 ['Q05','High','Which evidence proves handover and who corrects stale Booked statuses?','Inventory and delivery coordinator','Order and handover reconciliation including OPP005 style cases','Open'],
 ['Q06','High','How are finance and stock dependencies tracked and communicated?','Finance and inventory coordinators','Dependency timelines including OPP004 style cases','Open'],
 ['Q07','Medium','How are current quotes selected refreshed and authorized?','Sales manager and finance controller','Quote versions validity and pricing approval rules','Open'],
 ['Q08','High','Which contribution inputs cost treatments and reversals are approved?','Finance controller','Finance definitions and delivered order reconciliation','Open'],
 ['Q09','High','Which actual baseline periods denominators and success targets will be agreed?','Data analyst and sponsor','Reviewed measure definitions baseline and target setting decision','Open'],
 ['Q10','High','What operational access and customer research permission can the business authorize?','Sponsor and CRM administrator','Authorized access and contact rules','Open'],
]

decisions = [
 ['D01','2026-11-28','Prepare BA Step 1 initiation artifacts','Recorded','User task instruction','Yash Bodhare','Preparation does not constitute dealership approval'],
 ['D02','','Confirm one operating unit and XUV 3XO scope','Proposed awaiting review','Initial boundary for focused validation','Dealer sponsor','Q01'],
 ['D03','','Confirm response target and staffed calendar','Awaiting validation','BDM 30 minute target is an assumption','Sales manager','Q03'],
 ['D04','','Confirm process owner representatives and evidence access','Awaiting confirmation','Required for actual validation','Dealer sponsor','Q02 Q04 Q10'],
 ['D05','','Agree measures baseline and target setting method','Proposed awaiting review','Actual baseline must precede improvement commitments','Sponsor finance controller and data analyst','Q08 Q09'],
 ['D06','','Choose CRM changes or authorize pilot launch','Later decision','Requires validated process requirements capacity and economics','Dealer sponsor','Not authorized by this initiation document'],
]

risks = [
 ['AR01','Assumption','One operating unit and XUV 3XO are a manageable starting boundary','Scope changes may be needed','Confirm actual unit channels and product coverage','Sponsor','Open'],
 ['AR02','Risk','Sample record gaps may not describe actual practice','Requirements could solve the wrong problem','Review actual records and staff walkthroughs','Business Analyst','Open'],
 ['AR03','Risk','Unrecorded contact or handover may appear as failure','Wrong cause or staff attribution','Reconcile primary evidence before cause assignment','Sales and delivery owners','Open'],
 ['AR04','Assumption','30 staffed minutes and Monday to Saturday 10 to 19 are inherited proposals','Incorrect response measurement','Validate calendar holidays target and first attempt event','Sales manager','Open'],
 ['AR05','Dependency','Sponsor must arrange staff participation and authorized records','Validation may be delayed','Nominate representatives and agree access and dates','Sponsor','Pending'],
 ['AR06','Constraint','Implementation budget scope approval and schedule are unconfirmed','No justified implementation commitment','Record resource and cost decisions separately','Sponsor','Unconfirmed'],
 ['AR07','Risk','Additional reminders may exceed capacity or duplicate normal work','Extra cost with little benefit','Validate workload handoffs and operating rules before solution choice','Sales manager','Open'],
 ['AR08','Dependency','Contribution requires complete consistent finance inputs','Commercial effect may be misstated','Finance validates costs recognition and reversals','Finance controller','Pending'],
]

sources = [
 ['S1','bdm/step-04/docs/role_handoff.md','BDM role handoff','Proposed responsibilities and acceptance examples','Prepared recommendation; not agreed requirements'],
 ['S2','bdm/step-04/docs/bdm_recommendation.md','BDM recommendation','Business need and worked cases','SYNTHETIC_OPERATIONS; causes and effects unvalidated'],
 ['S3','bdm/step-03/docs/metric_definitions.md; bdm/step-03/validation/source_metrics.json','Metric definitions and source metrics','80 enquiries; 60 mature; 16 deliveries; 26.7 percent; contribution basis','SYNTHETIC_OPERATIONS; sample definition only'],
 ['S4','bdm/step-04/data/diagnosis.json','BDM diagnosis','5 overdue bookings; 4 missing attempts; 19 follow up gaps; 5 expired quotes; 26 unique','SYNTHETIC_OPERATIONS; overlapping categories'],
 ['S5','bdm/step-03/docs/data_dictionary.csv','CRM field dictionary','Initial data inventory for validation','Reference schema; live system unconfirmed'],
 ['S6','bdm/step-04/docs/pilot_brief.md','BDM pilot brief','Proposed test and dependencies','Design prepared; no launch or results'],
]

questions.extend([
 ['Q11','High','Is the sales plan feasible and what evidence explains any delivery gap by model and outlet?','Dealer sponsor and data analyst','Actual model and outlet sales plus an agreed reporting period and target basis','Open'],
 ['Q12','High','How do actual sales revenue contribution overhead depreciation finance costs and profit reconcile?','Finance controller','Approved finance statement with consistent cost coverage and period','Open'],
])
decisions.extend([
 ['D07','2026-11-28','Add a larger illustrative management scenario and explain OPP codes before use','Recorded in version 1.1; pricing superseded by D08','User requested clearer business context and invented larger figures','Yash Bodhare','Operational quantities and earnings remain illustrative; car price assumptions replaced in version 1.2'],
 ['D08','2026-11-28','Use verified manufacturer car prices and separate them from assumed dealer earnings','Recorded for version 1.2','User requested real Indian market car prices','Yash Bodhare','Official indicative ex-showroom prices for named variants; no dealer margin verification claimed'],
])
risks.extend([
 ['AR09','Assumption','900 deliveries contribution per car and shared expenses are teaching inputs; public car prices are separately sourced','They cannot establish actual Mumbai Thane sales or profit','Replace the operating assumptions with authorized records before live decisions','Finance controller and sponsor','Mixed public prices and illustrative operating inputs'],
 ['AR10','Risk','The 80 record CRM sample and 900 unit management scenario describe separate evidence layers','Combining them could produce invalid conversion or profit claims','Keep dataset scope and reporting basis explicit; do not extrapolate or reconcile the two samples','Business Analyst and data analyst','Open'],
 ['AR11','Risk','Official list prices may change or differ from the exact local configuration and final invoice','A public benchmark could be mistaken for an on road customer offer','Obtain dated matched dealer quotes before live pricing decisions','Sales manager','Open'],
])
sources.extend([
 ['S7','ba/step-01/data/illustrative_business_scenario.json; ba/step-01/data/model_sales_and_contribution.csv; ba/step-01/data/profit_calculation.csv','Mixed public price and illustrative operations baseline','900 assumed deliveries; listed vehicle value 137.387016 crore; assumed contribution 8.19 crore; illustrative profit before tax 3.60 crore','Public car prices separately sourced; quantities and dealer earnings assumptions; independent of CRM extract'],
 ['S8','ba/step-01/docs/reference_structure.md','Earlier showroom presentation reference','Business overview and model comparison structure only','Reference structure; no presentation numbers reused'],
 ['S9','ba/step-01/data/official_price_register.csv','Official Mahindra Indian price sources','P1 to P5 named variants with ex showroom prices and URLs checked 28 November 2026','PUBLIC_MANUFACTURER_PRICE; indicative list prices; not local on road quotations'],
])

def create_scenario_files():
    data=STEP/'data'; data.mkdir(exist_ok=True)
    model_rows=[]
    for model,variant,units,price,contribution,source in scenario_models:
        model_rows.append(dict(model=model,benchmark_variant=variant,
             assumed_units_delivered=units,
             public_ex_showroom_price_per_car_inr=price,
             public_price_source_id=source,
             assumed_contribution_per_car_inr=contribution,
             vehicle_value_at_listed_price_inr=units*price,
             assumed_transaction_contribution_inr=units*contribution))
    metadata=dict(data_class='MIXED_PUBLIC_PRICE_AND_ILLUSTRATIVE_OPERATIONS',
        status='Car prices sourced from official Mahindra pages; sales volumes and dealer earnings are teaching assumptions',
        period='One illustrative three-month period; no real period is claimed',
        geography='Hypothetical dealership group serving Mumbai and Thane',
        hypothetical_outlet_count=4,
        currency='INR',
        amount_basis='Public ex showroom prices multiplied by assumed deliveries gives a list price vehicle value, not dealer accounting revenue',
        scope_note='Independent from the original 80-record SYNTHETIC_OPERATIONS CRM sample; do not scale or reconcile them',
        price_note='Public prices checked 28 November 2026; exact benchmark variants apply; actual mix and local invoice prices remain unverified',
        tax_note='Do not treat the list price vehicle value as net accounting revenue. No tax conversion is assumed. Dealer earnings and profit before tax are a separate illustrative model.',
        models=model_rows,totals=totals)
    (data/'illustrative_business_scenario.json').write_text(json.dumps(metadata,indent=2)+'\n',encoding='utf-8')
    with (data/'model_sales_and_contribution.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(model_rows[0])); w.writeheader(); w.writerows(model_rows)
    with (data/'official_price_register.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['source_id','named_variant','listed_ex_showroom_price_inr','source_url','source_title','checked_date','evidence_class'])
        for record in price_sources:w.writerow(record+['2026-11-28','PUBLIC_MANUFACTURER_PRICE'])
    bridge=[
        ['Assumed transaction contribution','Start',totals['transaction_contribution_inr']],
        ['Operating overhead','Subtract',scenario_overhead],
        ['Depreciation','Subtract',scenario_depreciation],
        ['Finance cost','Subtract',scenario_finance_cost],
        ['Profit before tax','Final amount',totals['profit_before_tax_inr']],
    ]
    with (data/'profit_calculation.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(['line','treatment','amount_inr','amount_crore','data_class'])
        for label,treatment,amount in bridge: w.writerow([label,treatment,amount,cr(amount),'ILLUSTRATIVE_BUSINESS_SCENARIO'])
    (STEP/'docs/reference_structure.md').write_text('''# Presentation reference for document structure

The earlier Car_Showroom_LinkedIn_Presentation.pdf by Yash Bodhare was reviewed
as a reference for presenting business need, units sold by model and contribution
before describing BA work. Its numerical inputs have not been reused.

Revision 1.2 replaces the invented car prices with official manufacturer price
benchmarks for named variants. Public ex-showroom prices are kept separate from
assumed dealer contribution and profit. The earlier invented acquisition-cost
calculation is removed; net accounting revenue and purchase costs remain
unverified. No local sales or profit is inferred from Mahindra's national size.

The four-outlet three-month financial scenario is independent from the earlier
80-record CRM extract. The latter remains unchanged so its individual OPP cases
and the BDM work remain reproducible. No extrapolation between them is made.
''',encoding='utf-8')

def write_csv(filename, headers, rows):
    with (STEP/'registers'/filename).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(headers); w.writerows(rows)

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
    d.core_properties.title='Mahindra Dealership Project Initiation and Scope'
    d.core_properties.subject='Business Analyst Step 1'
    d.core_properties.author='Yash Bodhare'
    d.core_properties.keywords='Mahindra, Business Analyst, initiation, scope, portfolio'
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=footer.add_run('BA Step 1  |  '); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string('555555')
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

def create_markdown():
    lines=[]
    for blocks in pages:
        for b in blocks:
            k=b[0]
            if k=='title': lines+=['# '+b[1],'']
            elif k in ('subtitle','h1'): lines+=['## '+b[1],'']
            elif k=='h2': lines+=['### '+b[1],'']
            elif k=='link': lines+=['['+b[1]+']('+b[2]+')','']
            elif k=='table':
                lines+=['| '+' | '.join(b[1])+' |','| '+' | '.join(['---']*len(b[1]))+' |']
                lines+=['| '+' | '.join(r)+' |' for r in b[2]]; lines+=['']
            elif k=='bullets': lines+=['- '+v for v in b[1]]+['']
            elif k=='numbered': lines+=[f'{i}. **{v[0]}.** {v[1]}' for i,v in enumerate(b[1],1)]+['']
            elif k=='definitions': lines+=['- **'+v[0]+'.** '+v[1] for v in b[1]]+['']
            else: lines+=[b[1],'']
    lines+=['## Source navigation','']
    for sid, paths, title, claims, status in sources:
        for ix,path in enumerate(paths.split('; '),1):
            lines += [f'- [{sid} {title}'+(f' part {ix}' if '; ' in paths else '')+f'](../../../{path})']
    (STEP/'docs/initiation_and_scope.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

def main():
    for dirname in ['docs','registers','validation']: (STEP/dirname).mkdir(exist_ok=True)
    create_scenario_files(); create_document(); create_markdown()
    write_csv('stakeholder_register.csv',['stakeholder_id','role','name','responsibility','evidence_to_provide','confirmation_status'],stakeholders)
    write_csv('open_questions.csv',['question_id','priority','question','proposed_owner','evidence_needed','status'],questions)
    write_csv('decision_log.csv',['decision_id','date','decision','status','basis','decision_owner','conditions_or_related_items'],decisions)
    write_csv('assumptions_risks_dependencies.csv',['item_id','type','statement','implication','response','proposed_owner','status'],risks)
    write_csv('source_register.csv',['source_id','project_relative_path','source_title','use','evidence_status'],sources)
    (STEP/'README.md').write_text('''# BA Step 1 Project Initiation and Scope

Prepared by Yash Bodhare on 28 November 2026. Revised to version 1.2.

**Status: artifacts prepared; business validation and scope agreement pending.**

This step starts with official Indian car price benchmarks and the economics
of an illustrative dealership group,
then explains the problem, objectives, record codes and investigation approach.
The business context covers four hypothetical Mumbai–Thane outlets. The first
detailed process investigation remains the XUV 3XO enquiry to delivery process
in one proposed pilot unit.

## Start here

- [Professional Word document](Mahindra_BA_Step_01_Project_Initiation_and_Scope.docx)
- [Readable initiation and scope document](docs/initiation_and_scope.md)

The document explains the problem, objectives, OPP record codes, units sold,
listed vehicle value, contribution, profit before tax, sample evidence, scope,
responsibilities, required documents, proposed measures and completion checks.
It defines the scope for the BA workstream; detailed process maps, requirements,
configuration, testing and implementation follow in later steps.

## Initial review registers

| Register | Purpose |
|---|---|
| [Stakeholders](registers/stakeholder_register.csv) | Proposed roles and the facts each should verify |
| [Open questions](registers/open_questions.csv) | Unanswered questions with owners and evidence requests |
| [Decision log](registers/decision_log.csv) | Recorded preparation and proposed business decisions |
| [Assumptions risks and dependencies](registers/assumptions_risks_dependencies.csv) | Uncertainties and responses to validate |
| [Sources](registers/source_register.csv) | Exact project source paths and evidence status |

## Public prices and illustrative business baseline

| Measure | Basis and value |
|---|---:|
| Hypothetical outlets | 4 |
| Delivered vehicles | 900 |
| Assumed delivery plan | 1,080 |
| Car prices | Official Mahindra ex-showroom prices for named variants |
| Vehicle value at listed prices | ₹137.387016 crore from assumed quantities |
| Assumed transaction contribution | ₹8.19 crore |
| Illustrative profit before tax | ₹3.60 crore |

- [Scenario assumptions and calculations](data/illustrative_business_scenario.json)
- [Model sales and contribution](data/model_sales_and_contribution.csv)
- [Illustrative dealer earnings calculation](data/profit_calculation.csv)
- [Official variant prices and source URLs](data/official_price_register.csv)

Car price is what the vehicle costs, and contribution is the assumed amount
the dealership retains after direct costs. The XUV 3XO AX5 Petrol price is
₹9,99,900 ex-showroom; ₹65,000 is an assumed retained amount, not the car price.
Public prices were checked on 28 November 2026. They are indicative benchmarks,
not final local on-road offers. The public-price vehicle value is not dealer
accounting revenue. Net revenue and acquisition costs require finance records.
Volumes, retained amounts and shared expenses remain teaching assumptions.

## Evidence status

Operational records remain `SYNTHETIC_OPERATIONS`. The sample has 80 enquiries,
60 with a complete 30-day window, 16 deliveries in that window and 26 distinct
opportunities carrying one or more of the selected gaps. This 80-record extract
is separate from the 900-unit business scenario; the two datasets are not
extrapolated or reconciled. No customer interview, live record validation,
stakeholder approval or implementation is claimed.

OPP means sales opportunity, one customer purchase enquiry. OPP005 and OPP007
identify sample enquiry records; repeat contact about the same intent stays
under its existing opportunity code.

The 30-minute response target, staffed calendar and pilot design remain
proposals to validate. No improvement target, implementation budget, CRM
selection or launch commitment has been approved.

## Review and next action

Business representatives should validate the scope, accept responsibility for
the open questions and record their decision with any conditions. After scope
confirmation, validate and map the current process and its exception paths.

The document can be rebuilt using `python scripts/build_document.py` from a
Python environment containing `python-docx`. Rebuilding changes the generated
Step 1 artifacts and the BA index; it does not modify the BDM source files.

[Return to the BA workstream](../README.md)
''',encoding='utf-8')
    (PROJECT/'ba/README.md').write_text('''# Business Analyst workstream

**Current stage: Step 1 Project Initiation and Scope.** Initiation artifacts are
prepared; stakeholder validation and business agreement remain pending.

Prepared by Yash Bodhare. Updated 28 November 2026.

## Writing standard for every BA step

Keep the presentation professional and the language easy to understand. State
the problem and objective clearly. Introduce record codes and necessary terms
before using them. Start with relevant sales and financial context; distinguish
units, revenue, contribution and profit. Label invented figures, assumptions
and confirmed facts clearly. Show what documents are needed and how the BA will
use them. Use verified official prices for named car variants, state the date
and price basis, and keep selling price separate from assumed dealer earnings.

## Purpose

Validate the dealership sales problem identified in the BDM case study, agree
process ownership and translate the agreed need into proportionate business
and system requirements. The business overview combines verified public car
prices with illustrative four-outlet sales volumes and dealer earnings. The
initial detailed focus is the XUV 3XO enquiry to delivery process
in one proposed pilot unit serving Mumbai–Thane.

## Work prepared

[Step 1 initiation and scope](step-01/README.md) supplies a professional Word
document, a readable Markdown copy and initial stakeholder, question, decision,
assumption and source registers. The document explains the evidence and its
limits in plain language. Live stakeholder engagement is still required.

## Later work

1. Validate and map the current process, exception paths and handoffs in Miro.
2. Agree the future process and prepare the BRD and proportionate functional
   requirements. Add an FRD or SRS when system behavior needs specification.
3. Define business rules, data needs and acceptance criteria; track agreed work
   in Jira where appropriate.
4. Build traceability and UAT cases, including missing tasks, quote versions,
   response timing and booked versus delivered status.

These later artifacts are planned. No CRM rollout, pilot launch or measured
business improvement is claimed.

## BDM inputs

- [Role handoff](../bdm/step-04/docs/role_handoff.md)
- [CRM field dictionary](../bdm/step-03/docs/data_dictionary.csv)
- [Pilot brief](../bdm/step-04/docs/pilot_brief.md)

[Return to the BDM project README](../README.md)
''',encoding='utf-8')
    print(json.dumps({'document':str(STEP/(NAME+'.docx')),'pages_planned':len(pages),'registers':5},indent=2))

if __name__=='__main__': main()
