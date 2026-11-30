// Usage: node measure-run.js <main-transcript.jsonl>
// Measures a run of implement-feature from Claude Code transcripts: active time
// (gaps over 15 minutes excluded), tool calls and tokens of the main session and of
// each subagent (read from the folder "<transcript without .jsonl>/subagents").
const mainFile=process.argv[2];
if(!mainFile){console.error('Usage: node measure-run.js <main-transcript.jsonl>');process.exit(1)}
const fs=require("fs"),path=require("path");
const dir=path.join(mainFile.replace(/.jsonl$/,""),"subagents");
const IDLE=15*60*1000;
function load(f){return fs.readFileSync(f,'utf8').split('\n').filter(Boolean).map(l=>{try{return JSON.parse(l)}catch{return null}}).filter(Boolean)}
function stats(rows){
  const seen=new Set();let inT=0,outT=0,cw=0,cr=0,tools=0,asst=0;
  const ts=[];
  for(const r of rows){
    if(r.timestamp)ts.push(Date.parse(r.timestamp));
    if(r.type==='assistant'&&r.message){
      const id=r.message.id||r.uuid; if(seen.has(id)){/*merge: keep last usage*/}
      const u=r.message.usage; 
      if(u){ r._u=u; }
      if(Array.isArray(r.message.content))for(const c of r.message.content)if(c.type==='tool_use')tools++;
    }
  }
  // dedupe by message id keeping the last usage
  const last=new Map();
  for(const r of rows){if(r.type==='assistant'&&r.message&&r.message.usage){last.set(r.message.id||r.uuid,r.message.usage)}}
  for(const u of last.values()){inT+=u.input_tokens||0;outT+=u.output_tokens||0;cw+=u.cache_creation_input_tokens||0;cr+=u.cache_read_input_tokens||0;asst++}
  ts.sort((a,b)=>a-b);
  let active=0,idle=0;
  for(let i=1;i<ts.length;i++){const g=ts[i]-ts[i-1];if(g>IDLE)idle+=g;else active+=g}
  return {start:ts[0],end:ts[ts.length-1],active,idle,inT,outT,cw,cr,tools,asst,ts};
}
const fmt=ms=>{const m=Math.round(ms/60000);return Math.floor(m/60)+'h'+String(m%60).padStart(2,'0')+'m'};
const M=v=>(v/1e6).toFixed(2)+'M';
const main=load(mainFile);
const ms=stats(main);
const human=main.filter(r=>r.type==='user'&&r.origin&&r.origin.kind==='human'&&!r.isSidechain);
const humanText=human.filter(r=>{const c=r.message.content;if(typeof c==='string')return !c.startsWith('<command')&&!c.startsWith('<system');return c.some(x=>x.type==='text'&&!x.text.startsWith('Base directory')&&!x.text.startsWith('<'))});
console.log('MAIN start',new Date(ms.start).toISOString(),'end',new Date(ms.end).toISOString());
console.log('MAIN wall',fmt(ms.end-ms.start),'active(<15min gaps)',fmt(ms.active),'idle',fmt(ms.idle));
console.log('MAIN human-origin user events',human.length,'with real text ~',humanText.length);
console.log('MAIN assistant msgs',ms.asst,'tool calls',ms.tools,'tokens in',M(ms.inT),'out',M(ms.outT),'cache write',M(ms.cw),'cache read',M(ms.cr));
// compaction events
const comp=main.filter(r=>r.type==='system'&&(r.subtype==='compact_boundary'||(r.content&&String(r.content).includes('compact'))));
console.log('MAIN compaction markers',comp.length, comp.map(r=>r.timestamp).join(','));
const subs=fs.readdirSync(dir).filter(f=>f.endsWith('.jsonl'));
const out=[];
for(const f of subs){
  const id=f.replace('.jsonl','');
  const meta=JSON.parse(fs.readFileSync(path.join(dir,id+'.meta.json'),'utf8'));
  const s=stats(load(path.join(dir,f)));
  out.push({id:id.slice(6,14),desc:meta.description,model:meta.model||'',dur:s.end-s.start,active:s.active,tools:s.tools,out:s.outT,cw:s.cw,cr:s.cr,inT:s.inT,start:s.start,end:s.end});
}
out.sort((a,b)=>a.start-b.start);
let tot={dur:0,tools:0,out:0,cw:0,cr:0,inT:0};
for(const o of out){console.log(new Date(o.start).toISOString().slice(11,16),fmt(o.active).padStart(6),String(o.tools).padStart(4)+'t','out',M(o.out),'ctx',M(o.cw+o.cr+o.inT),'|',o.desc);tot.dur+=o.active;tot.tools+=o.tools;tot.out+=o.out;tot.cw+=o.cw;tot.cr+=o.cr;tot.inT+=o.inT}
console.log('SUBAGENTS n',out.length,'sum dur',fmt(tot.dur),'tools',tot.tools,'out',M(tot.out),'cache write',M(tot.cw),'cache read',M(tot.cr),'in',M(tot.inT));
