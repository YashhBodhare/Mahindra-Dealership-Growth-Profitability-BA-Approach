# BA Step 1 Project Initiation and Scope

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
