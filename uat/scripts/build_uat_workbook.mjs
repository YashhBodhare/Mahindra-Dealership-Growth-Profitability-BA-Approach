import fs from 'node:fs/promises';
import path from 'node:path';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';

const args=process.argv.slice(2);
function arg(name){const i=args.indexOf(name);if(i<0)throw new Error(`Missing ${name}`);return path.resolve(args[i+1]);}
const dataPath=arg('--data'),outputDir=arg('--output-dir'),qaDir=arg('--qa-dir');
const outputPath=path.join(outputDir,'Mahindra_Dealership_UAT_Test_Cases_and_Execution.xlsx');
try{await fs.access(outputPath);if(!args.includes('--replace-planning-template'))throw new Error('Output exists. Preserve any completed run; replacement requires --replace-planning-template.');}catch(e){if(e.code!=='ENOENT')throw e;}
await fs.mkdir(outputDir,{recursive:true});await fs.mkdir(qaDir,{recursive:true});
const data=JSON.parse(await fs.readFile(dataPath,'utf8'));
const wb=Workbook.create();
const names=['UAT Summary','Execution','Test Design','Coverage','Readiness','Defects','Sign-off'];
const sheets=Object.fromEntries(names.map(n=>[n,wb.worksheets.add(n)]));
const navy='#17324D',pale='#F1F5F9',amber='#FFF2CC',gray='#EEF2F7';
function col(n){let s='';for(let x=n;x>0;x=Math.floor((x-1)/26))s=String.fromCharCode(65+(x-1)%26)+s;return s;}
function setup(name,widths,title,context){
 const sh=sheets[name];sh.showGridLines=false;
 const last=col(widths.length);sh.getRange(`A1:${last}55`).format.font={name:'Arial',size:10,color:'#111827'};
 sh.getRange(`A1:${last}55`).format.verticalAlignment='center';
 widths.forEach((w,i)=>{sh.getRange(`${col(i+1)}1:${col(i+1)}55`).format.columnWidth=w;});
 sh.getRange('A2').values=[[title]];sh.getRange('A2').format.font={name:'Arial',size:16,bold:true,color:'#000000'};sh.getRange('A2').format.rowHeight=26;
 sh.getRange(`A3:${last}3`).format.borders={bottom:{style:'thin',color:navy}};
 if(context){sh.getRange('A4').values=[[context]];sh.getRange('A4').format.font={name:'Arial',size:10,italic:true,color:'#4B5563'};sh.getRange('A4').format.rowHeight=24;}
 return sh;
}
function grid(sh,start,headers,rows,widths,name,{height=38,inputs=[]}={}){
 const last=col(headers.length),end=start+rows.length;
 sh.getRange(`A${start}:${last}${start}`).values=[headers];
 if(rows.length)sh.getRange(`A${start+1}:${last}${end}`).values=rows;
 sh.getRange(`A${start}:${last}${end}`).format.wrapText=true;
 sh.getRange(`A${start}:${last}${start}`).format={fill:navy,font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},horizontalAlignment:'center',verticalAlignment:'center',wrapText:true,rowHeight:36};
 sh.getRange(`A${start}:${last}${start}`).format.borders={insideVertical:{style:'thin',color:'#FFFFFF'}};
 for(let i=0;i<rows.length;i++){
  const rn=start+1+i;const vals=rows[i];
  let lines=1;vals.forEach((v,j)=>{const parts=String(v??'').split('\n');lines=Math.max(lines,parts.reduce((n,p)=>n+Math.max(1,Math.ceil(p.length/Math.max(8,widths[j]-2))),0));});
  sh.getRange(`A${rn}:${last}${rn}`).format.rowHeight=Math.max(height,lines*13+10);
  sh.getRange(`A${rn}:${last}${rn}`).format.fill=i%2===0?'#FFFFFF':pale;
  sh.getRange(`A${rn}:${last}${rn}`).format.borders={bottom:{style:'thin',color:'#E5E7EB'}};
 }
 for(const c of inputs)if(rows.length)sh.getRange(`${c}${start+1}:${c}${end}`).format.fill=amber;
 sh.tables.add(`A${start}:${last}${end}`,true,name);
 sh.freezePanes.freezeRows(start);sh.freezePanes.freezeColumns(1);
}
function list(sh,range,values){sh.getRange(range).dataValidation={rule:{type:'list',values}};}
const readableIds=s=>String(s??'').replaceAll(';','; ');
const roleNames=Object.fromEntries(data.roles.map(x=>[x.role_id,x.role]));
const u=setup('UAT Summary',[37,28,70,33,31,33],'Mahindra Dealership UAT','');u.tabColor=navy;
u.getRange('A4:A13').values=[['Run ID'],['Build reference'],['Environment'],['Baseline version'],['Cycle'],['Entry decision reference'],['Entry reviewer'],['Entry review date'],['Entry decision'],['Confirmed authority']];
u.getRange('B4:B13').format.fill=amber;u.getRange('B11').setNumberFormat('dd mmm yyyy');
list(u,'B12',['Proceed','Do not proceed','Defer']);
u.getRange('D4:D7').values=[['Planning status'],['Entry evidence'],['Entry decision'],['Editable fields']];
u.getRange('E4').values=[['Prepared for review']];u.getRange('E7').values=[['Amber cells require human input']];u.getRange('E7').format.wrapText=true;u.getRange('E7').format.rowHeight=32;
u.getRange('E5').formulas=[['=IF(COUNTIFS(Readiness!$H$7:$H$18,"Recorded")+COUNTIFS(Readiness!$H$24:$H$29,"Recorded")<18,"Evidence incomplete",IF(AND(B4<>"",B5<>"",B6<>"",B7<>""),"Ready for entry review","Run context incomplete"))']];
u.getRange('E6').formulas=[['=IF(AND(B9<>"",B10<>"",ISNUMBER(B11),B12<>"",B13<>""),B12,"Not recorded")']];
u.getRange('D9').values=[['All cases start Not executed.']];u.getRange('D10').values=[['A summary is not business sign-off.']];
u.getRange('A16:C25').values=[['Metric','Value','Basis'],['Planned cases',null,'Case IDs in the Execution sheet'],['Not executed',null,'Initial state; no execution recorded'],['Recorded Pass',null,'Pass entries with a complete result record'],['Recorded Fail',null,'Fail entries with a complete result record'],['Recorded Blocked',null,'Blocked entries with recorded reason and evidence'],['Recorded Not applicable',null,'Authorized exclusion reference and rationale required'],['Result records needing details',null,'Entered outcomes whose required context or evidence is incomplete'],['Execution coverage',null,'Recorded Pass plus Fail divided by planned cases'],['Pass rate',null,'Recorded Pass divided by recorded Pass plus Fail']];
u.getRange('A16:C16').format={fill:navy,font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},horizontalAlignment:'center',rowHeight:30};
u.getRange('A17:C25').format.wrapText=true;u.getRange('A17:C25').format.rowHeight=32;u.getRange('B17:B25').format.fill=gray;
u.getRange('B17').formulas=[['=COUNTA(Execution!$A$7:$A$38)']];u.getRange('B18').formulas=[['=COUNTIFS(Execution!$E$7:$E$38,"Not executed")']];
for(const [r,status] of [[19,'Pass'],[20,'Fail'],[21,'Blocked'],[22,'Not applicable']])u.getRange(`B${r}`).formulas=[[`=COUNTIFS(Execution!$E$7:$E$38,"${status}",Execution!$L$7:$L$38,"Recorded")`]];
u.getRange('B23').formulas=[['=COUNTA(Execution!$A$7:$A$38)-COUNTIFS(Execution!$L$7:$L$38,"Not executed")-COUNTIFS(Execution!$L$7:$L$38,"Recorded")']];
u.getRange('B24').formulas=[['=IF(B17=0,"Not run",SUM(B19:B20)/B17)']];u.getRange('B25').formulas=[['=IF(SUM(B19:B20)=0,"Not run",B19/SUM(B19:B20))']];u.getRange('B24:B25').setNumberFormat('0.0%');
u.getRange('E5').conditionalFormats.add('containsText',{text:'incomplete',format:{fill:'#FFF2CC',font:{color:'#7F6000'}}});
u.getRange('B23').conditionalFormats.add('cellIs',{operator:'greaterThan',formula:0,format:{fill:'#FCE4D6',font:{color:'#9C0006'}}});
u.getRange('A29:C29').values=[['Code guide','Meaning','Example or role']];
u.getRange('A29:C29').format={fill:navy,font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},rowHeight:30};
const guide=[['UAT','Business acceptance test','UAT05 checks that a future task does not prove attempted contact.'],['OPP','Purchase opportunity','OPP005 and OPP007 are enquiry IDs, not vehicle models.'],['RC / PE','Readiness / technical evidence','RC03 needs a working test solution; PE01 needs role-access evidence.'],['FIX','Isolated test-data setup','FIX-BASE is the unchanged source snapshot; FIX-007 is a source-record copy.'],['SYS / QUAL','System behavior / quality','The Coverage sheet links them to planned UAT or technical evidence.'],['BC / SD / QP','Acceptance / decision / criteria','BC defines a business condition; SD and QP may need decisions.'],...data.roles.filter(x=>x.role_id!=='ST09').map(x=>[x.role_id,'Proposed stakeholder role',x.role])];
u.getRange(`A30:C${29+guide.length}`).values=guide;
u.getRange(`A30:C${29+guide.length}`).format.wrapText=true;
u.getRange(`A30:C${29+guide.length}`).format.rowHeight=34;

const ew=[12,43,24,22,18,46,31,29,18,24,40,27];
const e=setup('Execution',ew,'UAT execution register','Amber fields are editable. Review the case and record actual evidence before entering an outcome.');
const erows=data.cases.map(t=>[t.test_case_id,t.title,t.design_status,'','Not executed','','','',null,'','','']);
grid(e,6,['Case ID','Business test','Case review state','Tester','Result','Actual result','Evidence reference','Defect or exception reference','Execution date','Run ID','Review note or exclusion rationale','Record completeness'],erows,ew,'UATExecution',{height:45,inputs:['C','D','E','F','G','H','I','K']});
e.getRange('I7:I38').setNumberFormat('dd mmm yyyy');list(e,'E7:E38',['Not executed','Pass','Fail','Blocked','Not applicable']);list(e,'C7:C38',['Draft for review','Pending rule decision','Pending quality criteria','Ready for run']);
e.getRange('J7').formulas=[['=IF(\'UAT Summary\'!$B$4="","",\'UAT Summary\'!$B$4)']];e.getRange('J7:J38').fillDown();
e.getRange('L7').formulas=[['=IF(E7="Not executed","Not executed",IF(C7<>"Ready for run","Review case design",IF(OR(D7="",F7="",G7="",NOT(ISNUMBER(I7)),J7="",\'UAT Summary\'!$B$5="",\'UAT Summary\'!$B$6="",\'UAT Summary\'!$B$7=""),"Complete result record",IF(AND(E7="Fail",H7=""),"Defect ref required",IF(AND(E7="Not applicable",OR(K7="",H7="")),"Exclusion approval needed",IF(AND(E7="Blocked",K7=""),"Block reason needed",IF(OR(E7="Pass",E7="Fail",E7="Blocked",E7="Not applicable"),"Recorded","Invalid result")))))))']];e.getRange('L7:L38').fillDown();e.getRange('J7:J38').format.fill=gray;e.getRange('L7:L38').format.fill=gray;
e.getRange('E7:E38').conditionalFormats.addCustom('AND($E7="Pass",$L7="Recorded")',{fill:'#E2F0D9',font:{color:'#375623'}});
e.getRange('E7:E38').conditionalFormats.addCustom('$E7="Fail"',{fill:'#FCE4D6',font:{color:'#9C0006'}});

const dw=[12,43,35,18,65,98,105,52,26,32,27,12];
const d=setup('Test Design',dw,'UAT case designs','Source: ba/uat/registers/uat_test_cases.csv and test_steps.csv. Full project provenance is in source_register.csv.');
grid(d,6,['Case ID','Business test','Proposed business role','Fixture','Preconditions','Test actions','Expected results by action','System requirement IDs','Business acceptance IDs','Open rule decisions','Design state','Version'],data.cases.map(t=>[t.test_case_id,t.title,t.proposed_business_role_ids.split(';').map(x=>x+' '+roleNames[x]).join('\n'),t.fixture_id,t.preconditions,t.steps,t.expected_results,readableIds(t.system_requirement_ids),readableIds(t.business_acceptance_ids),readableIds(t.system_decision_ids),t.design_status,t.case_version]),dw,'UATDesign',{height:110});

const cw=[16,24,106,24,42,24,62];
const c=setup('Coverage',cw,'Planned acceptance coverage','Planned links are not executed coverage. Source: ba/uat/registers/requirements_traceability.csv and system_uat_coverage.csv.');
const cr=[...data.requirement_traceability.map(x=>[x.requirement_id,x.type,readableIds(x.uat_case_ids),'','Business requirement chain','Prepared for review','Business outcome improvement needs later operating evidence.']),...data.system_coverage.map(x=>[x.system_requirement_id,x.requirement_type,readableIds(x.uat_case_ids),readableIds(x.technical_prerequisite_ids),x.acceptance_route,'Not executed',x.uat_case_ids?'Business case links retained; technical evidence may also apply.':'Reviewed technical prerequisite evidence required.'])];
grid(c,6,['Requirement ID','Type','Planned UAT cases','Technical prerequisite','Acceptance route','Evidence status','Interpretation'],cr,cw,'UATCoverage',{height:45});

const rw=[13,66,20,45,25,18,39,27];
const r=setup('Readiness',rw,'UAT entry readiness','Source: ba/uat/registers/entry_readiness.csv and technical_prerequisites.csv. All evidence is initially unassessed.');
grid(r,6,['Criterion ID','Entry condition','Status','Evidence reference','Reviewer','Review date','Decision or exclusion reference','Record completeness'],data.readiness.map(x=>[x.criterion_id,x.criterion,'Not assessed','','',null,'','']),rw,'UATEntryReadiness',{height:40,inputs:['C','D','E','F','G']});
list(r,'C7:C18',['Not assessed','Met','Not met','Not applicable']);r.getRange('F7:F18').setNumberFormat('dd mmm yyyy');
r.getRange('H7').formulas=[['=IF(C7="Not assessed","Not assessed",IF(C7="Not met","Not met",IF(AND(OR(C7="Met",C7="Not applicable"),D7<>"",E7<>"",ISNUMBER(F7),IF(C7="Not applicable",G7<>"",TRUE)),"Recorded","Complete evidence")))']];r.getRange('H7:H18').fillDown();r.getRange('H7:H18').format.fill=gray;
r.getRange('A22').values=[['Technical prerequisite evidence']];r.getRange('A22').format.font={name:'Arial',size:13,bold:true};r.getRange('A22').format.rowHeight=28;
grid(r,23,['Evidence ID','Quality evidence required','Status','Evidence reference','Reviewer','Review date','Exception or decision reference','Record completeness'],data.prerequisites.map(x=>[x.prerequisite_id,x.evidence_needed,'Not assessed','','',null,'','']),rw,'UATTechnicalEvidence',{height:50,inputs:['C','D','E','F','G']});
list(r,'C24:C29',['Not assessed','Accepted','Rejected','Not applicable']);r.getRange('F24:F29').setNumberFormat('dd mmm yyyy');
r.getRange('H24').formulas=[['=IF(C24="Not assessed","Not assessed",IF(C24="Rejected","Rejected",IF(AND(OR(C24="Accepted",C24="Not applicable"),D24<>"",E24<>"",ISNUMBER(F24),IF(C24="Not applicable",G24<>"",TRUE)),"Recorded","Complete evidence")))']];r.getRange('H24:H29').fillDown();r.getRange('H24:H29').format.fill=gray;

const fw=[16,14,43,39,62,48,48,31,23,24,31,35,40];
const f=setup('Defects',fw,'UAT defects and retests','Add a record only for an observed discrepancy. Agree severity, triage and exception authority before execution.');
grid(f,6,['Defect ID','Case ID','Summary','Severity and business impact','Reproduction actions','Expected result','Actual result','Evidence reference','Status','Assigned role or person','Resolution reference','Retest case and result','Accepted exception reference'],Array.from({length:10},()=>Array(13).fill('')),fw,'UATDefects',{height:40,inputs:Array.from({length:13},(_,i)=>col(i+1))});
list(f,'B7:B16',data.cases.map(x=>x.test_case_id));list(f,'I7:I16',['Open','In review','Fix pending','Ready for retest','Closed','Accepted exception']);
const sw=[26,24,30,28,19,34,60,60,30];
const si=setup('Sign-off',sw,'UAT acceptance record','Proposed reviewer roles are listed for planning. Names, authority, decisions, dates and references remain blank.');
grid(si,6,['Proposed reviewer role','Reviewer name','Confirmed authority','Decision','Decision date','Run and build reference','Cases and evidence reviewed','Conditions and decision reference','Follow-up owner'],['Sales manager','Finance controller','Inventory and delivery','Business sponsor'].map(x=>[x,'','','',null,'','','','']),sw,'UATAcceptance',{height:64,inputs:['B','C','D','E','F','G','H','I']});
list(si,'D7:D10',['Accepted','Accepted with conditions','Not accepted']);si.getRange('E7:E10').setNumberFormat('dd mmm yyyy');

// Verify tracker mechanics with temporary entries, then restore the planning template.
const qa=[];const assert=(name,condition)=>{if(!condition)throw new Error(name);qa.push({name,pass:true});};
wb.recalculate();
assert('Initial planned and not-executed counts',u.getRange('B17').values[0][0]===32&&u.getRange('B18').values[0][0]===32);
assert('Initial pass rate is unavailable',u.getRange('B25').values[0][0]==='Not run');
assert('Initial entry evidence is incomplete',u.getRange('E5').values[0][0]==='Evidence incomplete');
e.getRange('E7').values=[['Pass']];wb.recalculate();assert('A bare Pass does not become a recorded result',u.getRange('B19').values[0][0]===0&&u.getRange('B23').values[0][0]===1);
u.getRange('B4:B7').values=[['QA-RUN'],['QA-BUILD'],['QA-ENV'],['QA-BASELINE']];e.getRange('C7').values=[['Ready for run']];e.getRange('D7').values=[['QA tester']];e.getRange('F7:G7').values=[['QA temporary observation','QA evidence']];e.getRange('I7').values=[[new Date('2026-11-28T00:00:00Z')]];
wb.recalculate();assert('A complete temporary Pass updates counts and coverage',u.getRange('B19').values[0][0]===1&&u.getRange('B24').values[0][0]===1/32);assert('One recorded case does not satisfy entry evidence',u.getRange('E5').values[0][0]==='Evidence incomplete');
e.getRange('E7').values=[['Fail']];wb.recalculate();assert('A failure needs its defect reference',e.getRange('L7').values[0][0]==='Defect ref required'&&u.getRange('B20').values[0][0]===0);
e.getRange('H7').values=[['QA-DEFECT']];wb.recalculate();assert('A complete temporary Fail is counted',u.getRange('B20').values[0][0]===1);
r.getRange('C7').values=[['Met']];wb.recalculate();assert('Readiness status alone cannot satisfy evidence',r.getRange('H7').values[0][0]==='Complete evidence'&&u.getRange('E5').values[0][0]==='Evidence incomplete');
u.getRange('B4:B7').clear({applyTo:'contents'});e.getRange('C7').values=[[data.cases[0].design_status]];e.getRange('D7:I7').values=[['','Not executed','','','',null]];r.getRange('C7').values=[['Not assessed']];
wb.recalculate();assert('Temporary execution inputs restored',u.getRange('B18').values[0][0]===32&&u.getRange('B19').values[0][0]===0&&u.getRange('B20').values[0][0]===0&&u.getRange('B23').values[0][0]===0&&u.getRange('B25').values[0][0]==='Not run');
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:50},maxChars:2500});
await fs.writeFile(path.join(qaDir,'formula_error_scan.ndjson'),errors.ndjson);
const summary=await wb.inspect({kind:'table',range:"'UAT Summary'!A16:C25",include:'values,formulas',tableMaxRows:10,tableMaxCols:3,maxChars:4000});await fs.writeFile(path.join(qaDir,'summary_inspection.ndjson'),summary.ndjson);
const renderRanges=[['UAT Summary','A1:F26','summary'],['UAT Summary','A29:C44','summary_guide'],['Execution','A1:E11','execution_left'],['Execution','F5:L11','execution_results'],['Test Design','A5:E9','design_setup'],['Test Design','F5:L9','design_actions'],['Coverage','A5:G10','coverage'],['Readiness','A1:H12','readiness'],['Readiness','A22:H29','technical_evidence'],['Defects','A1:M9','defects'],['Sign-off','A1:I10','signoff']];
for(const [sheetName,range,key] of renderRanges){const blob=await wb.render({sheetName,range,scale:1,format:'png'});await fs.writeFile(path.join(qaDir,key+'.png'),new Uint8Array(await blob.arrayBuffer()));}
const result=await SpreadsheetFile.exportXlsx(wb);await result.save(outputPath);
await fs.writeFile(path.join(qaDir,'workbook_checks.json'),JSON.stringify({status:'PASS',qa_checks:qa,temporary_entries_restored:true,sheets:names,planned_cases:32,not_executed:32,passed:0,failed:0,entry_evidence:'Evidence incomplete',acceptance_decisions:0,output_path:outputPath},null,2)+'\n');
console.log(JSON.stringify({status:'PASS',output_path:outputPath,sheets:names,checks_passed:qa.length}));
