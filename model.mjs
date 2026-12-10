const names=['Preparation','Construction','Finishes','Review'];
const DAY=86400000;
const iso=n=>new Date(n).toISOString().slice(0,10);
export function calculate(input){
 const {area,rate,materials,reserve,start,days,service}=input;
 if(!['interior','kitchen','general'].includes(service))throw Error('Choose a service.');
 for(const [v,min,max] of [[area,1,10000],[rate,1,3000],[materials,0,1000000],[reserve,0,50]])if(!Number.isInteger(v)||v<min||v>max)throw Error('Check cost assumptions.');
 if(typeof start!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(start)||start<'2020-01-01'||start>'2090-12-31')throw Error('Choose a valid start date.');
 const date=Date.parse(start+'T00:00:00Z');if(!Number.isFinite(date)||iso(date)!==start)throw Error('Choose a valid start date.');
 if(!Array.isArray(days)||days.length!==4||days.some(n=>!Number.isInteger(n)||n<1||n>365))throw Error('Enter valid phase durations.');
 const subtotal=area*rate+materials,contingency=Math.round(subtotal*reserve/100),total=subtotal+contingency,duration=days.reduce((a,b)=>a+b,0);
 let offset=0;const phases=days.map((length,i)=>{const phase={name:names[i],length,offset,start:iso(date+offset*DAY),end:iso(date+(offset+length-1)*DAY)};offset+=length;return phase;});
 return {subtotal,contingency,total,duration,phases,end:phases[3].end};
}
export function inquiry(notes){if(typeof notes!=='string'||!notes.trim()||notes.length>4000)throw Error('Enter project details.');return 'MCAULIFFE CONTRACTORS — INDEPENDENT PORTFOLIO DEMO\nInquiry draft (not submitted or booked)\n\n'+notes.trim()+'\n';}
