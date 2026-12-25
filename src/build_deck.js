const P=require('pptxgenjs'); const p=new P(); p.layout='LAYOUT_WIDE';
const T=(s,t)=>s.addText(t,{x:.5,y:.3,w:12.3,h:.8,fontSize:28,bold:true,color:'0B1F3A',fontFace:'Calibri',margin:0,isTextBox:true});
const B=(s,items,o)=>s.addText(items.map((t,i)=>({text:t,options:{bullet:true,breakLine:i<items.length-1}})),{fontSize:18,color:'222222',paraSpaceAfter:12,valign:'top',isTextBox:true,margin:0,...o});
const img=(s,f,w,h,y=1.3)=>{const k=Math.min(12.3/w,(7.2-y)/h);s.addImage({path:'images/'+f,x:(13.333-w*k)/2,y,w:w*k,h:h*k})};
let s=p.addSlide(); s.background={color:'0B1F3A'};
s.addText("Coach's Challenge: from rulebook to tested requirements",{x:.8,y:2,w:11.7,h:2,fontSize:40,bold:true,color:'FFFFFF',isTextBox:true});
s.addText('Sharon Smith | Independent business analysis portfolio project | Not affiliated with the NHL',{x:.8,y:4.4,w:11.7,h:.5,fontSize:18,color:'CADCFC',isTextBox:true});
s=p.addSlide(); T(s,'Review results are hard to report from the public feed');
B(s,['1,300 review challenges found from 2021-22 through 22 December 2026','No outcome field: success has to be inferred from a penalty','Who started it and why are packed into one text code','247 codes appear only in a secondary field','Internal NHL tools are not public and may already handle this'],{x:.6,y:1.6,w:12,h:5});
for(const [t,f,w,h] of [['Offside challenges usually succeed; interference is about even','01_success_by_type.png',10,5],['A failed challenge carries real cost','03_cost_of_failure.png',10,4.2],['The current process, as Rule 38 describes it','05_process_as_is.png',14,6.4],['Proposed: one structured record per review','06_process_to_be.png',14,6.4],['A prototype enforces the rules at entry','07_prototype_log.png',1100,850]]){s=p.addSlide();T(s,t);img(s,f,w,h)}
s=p.addSlide(); T(s,'Tested, traceable, and clear about what is unproven');
B(s,['10 requirements traced to Rule 38 or a stated need','21 test cases passed, plus 7 data quality checks','Penalty rule matched all 385 recorded failed challenges','Outcomes are derived and only partly spot-checked','No stakeholder interviews yet'],{x:.6,y:1.6,w:12,h:4});
s=p.addSlide(); T(s,'Next steps with stakeholders');
B(s,['Walk the Situation Room through the as-is flow and correct it','Confirm which system owns the review record','Test the entry checks against a live stoppage','Agree the reports worth automating'],{x:.6,y:1.6,w:12,h:4});
p.writeFile({fileName:'docs/coach_challenge_ba_deck.pptx'});
