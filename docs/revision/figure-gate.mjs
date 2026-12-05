import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import assert from 'node:assert/strict';
// Fixed migration baseline: existing figures are not certified by this baseline.
const BASELINE="60592c00e1b49663f0a13a373d92a304cda9272c";
const GUIDE="712a26c89a53d6c2544fe657004d6561c4386dd7";
const IDS=["A01","A02","A03","A04","A05","A06","A07","A08","A09","A10","A11","A12","B01","B02","B03","B04","B05","B06","B07","B08","B09","B10","B11","B12","C01","C02","C03","C04","C05","C06","D01","D02","D03","D04","D05","D06"];
const PENDING=new Set();
function validate(key, pair, record, guideSha, ids) {
 const errors=[];
 const naAllowed=new Set(["A10","A11","A12","B02","B03","B07","B08","C04"]);
 const nonempty=v=>typeof v==="string" && v.trim().length>0;
 if(!pair.src||!pair.web) return ["missing source or web figure; removal requires a separately approved baseline migration"];
 if(!record||typeof record!=="object")return ["missing review record"];
 if(record.guide_sha!==guideSha)errors.push("guide SHA mismatch");
 if(record.source_sha256!==pair.src||record.web_sha256!==pair.web)errors.push("figure hash mismatch");
 const independent=record.independent_review;
 const skip=independent?.status==="SKIP" && independent.agent_available===false && nonempty(independent.reason) && nonempty(independent.self_reviewer);
 if(!nonempty(record.author))errors.push("author required");
 if(independent?.status==="SKIP"&&!skip)errors.push("invalid independent review skip");
 if(!skip&&(!nonempty(record.reviewer)||String(record.author).trim()===String(record.reviewer).trim()))errors.push("independent reviewer required");
 if(!Array.isArray(record.must)||record.must.length===0||record.must.some(x=>!x||!nonempty(x.requirement)||!nonempty(x.source)||!nonempty(x.figure_label)||x.status!=="PASS"))errors.push("missing or incomplete MUST traceability");
 if(!Array.isArray(record.checks)||record.checks.length!==ids.length)return [...errors,"exactly 36 checks required"];
 const seen=new Set();
 for(const c of record.checks){
 if(!c||!ids.includes(c.id)||seen.has(c.id)){errors.push("invalid or duplicate criterion");continue;}
 seen.add(c.id);
 if(!nonempty(c.evidence))errors.push(c.id+": missing evidence");
 if(["B04","B05","D05"].includes(c.id)&&c.status==="PASS"&&!["human","ai_reader"].includes(c.evaluation_method))errors.push(c.id+": reader evaluation method required");
 if(c.status!=="PASS"&&!(c.status==="N/A"&&naAllowed.has(c.id)&&nonempty(c.reason)))errors.push(c.id+": not PASS or justified applicable N/A");
 }
 for(const id of ids)if(!seen.has(id))errors.push(id+": missing");
 return errors;
}
const digest=s=>crypto.createHash('sha256').update(s,'utf8').digest('hex');
const git=(...args)=>execFileSync('git',args,{encoding:'utf8',maxBuffer:32*1024*1024});
const relevant=p=>/^(?:src\/)?(?:index\.html|(?:chapters|appendix)\/[^/]+\.html)$/.test(p);
function files(dir){if(!fs.existsSync(dir))return [];return fs.readdirSync(dir,{withFileTypes:true}).filter(e=>e.isFile()&&e.name.endsWith('.html')).map(e=>dir+'/'+e.name);}
function extract(map,file,html){const side=file.startsWith('src/')?'src':'web';const rel=file.replace(/^src\//,'');const seen=new Set();for(const m of html.matchAll(/<figure\b[^>]*\bid=["'](fig-[^"']+)["'][^>]*>[\s\S]*?<\/figure>/g)){const key=rel+'#'+m[1];if(seen.has(key))throw Error('duplicate '+file+'#'+m[1]);seen.add(key);const row=map.get(key)||{};row[side]=digest(m[0]);map.set(key,row);}}
function inventory(old){const map=new Map();const list=old?git('ls-tree','-r','--name-only',BASELINE).trim().split('\n').filter(relevant):['index.html','src/index.html',...files('chapters'),...files('src/chapters'),...files('appendix'),...files('src/appendix')].filter(p=>fs.existsSync(p));for(const f of list)extract(map,f,old?git('show',BASELINE+':'+f):fs.readFileSync(f,'utf8'));return map;}
if(process.argv.includes('--self-test')){const pair={src:'s',web:'w'};const good={guide_sha:GUIDE,source_sha256:'s',web_sha256:'w',author:'a',reviewer:'b',must:[{requirement:'synthetic',source:'synthetic',figure_label:'synthetic',status:'PASS'}],checks:IDS.map(id=>({id,status:'PASS',evidence:'synthetic only',evaluation_method:'ai_reader'}))};const bad=(id,status)=>({...good,checks:good.checks.map(c=>c.id===id?{...c,status,reason:'synthetic'}:c)});assert.deepEqual(validate('x',pair,good,GUIDE,IDS),[]);for(const r of [null,bad('A03','FAIL'),bad('B04','UNVERIFIED'),bad('D05','N/A'),{...good,source_sha256:'changed'},{...good,checks:good.checks.slice(1)},{...good,reviewer:'a'},{...good,must:[]}])assert.ok(validate('x',pair,r,GUIDE,IDS).length);assert.deepEqual(validate('x',pair,bad('B07','N/A'),GUIDE,IDS),[]);const skipped={...good,reviewer:null,independent_review:{status:'SKIP',agent_available:false,reason:'synthetic unavailable',self_reviewer:'a'}};
assert.deepEqual(validate('x',pair,skipped,GUIDE,IDS),[]);
for(const r of [{...skipped,independent_review:{...skipped.independent_review,agent_available:true}},{...skipped,independent_review:{...skipped.independent_review,reason:''}},{...skipped,checks:bad('D06','UNVERIFIED').checks},{...good,checks:good.checks.map(c=>c.id==='B04'?{...c,evaluation_method:undefined}:c)}])assert.ok(validate('x',pair,r,GUIDE,IDS).length);
console.log('15 synthetic validator regression cases passed');process.exit(0);}
// Author-approved deletion of original 5-1 and number-only migration of original 5-2.
// Rebuild the migrated baseline from the original Git object, never from current files.
const before=inventory(true),after=inventory(false);
const deletedKey='chapters/ch05.html#fig-5-1',renumberedKey='chapters/ch05.html#fig-5-2';
const migrated={};
for(const file of ['src/chapters/ch05.html','chapters/ch05.html']){
 const original=git('show',BASELINE+':'+file).match(/<figure\b[^>]*\bid=["']fig-5-2["'][^>]*>[\s\S]*?<\/figure>/);
 if(!original)throw Error('missing approved renumber source '+file);
 migrated[file.startsWith('src/')?'src':'web']=digest(original[0].replaceAll('fig-5-2','fig-5-1').replaceAll('그림 5-2','그림 5-1'));
}
before.delete(renumberedKey);before.set(deletedKey,migrated);
let failures=0,required=0;
for(const key of new Set([...before.keys(),...after.keys(),...PENDING])){const old=before.get(key)||{},now=after.get(key)||{};if(!PENDING.has(key)&&old.src===now.src&&old.web===now.web)continue;required++;const file=path.join('docs/revision/figure-reviews',key.replaceAll('/','__').replace('#','__')+'.json');let rec=null;if(fs.existsSync(file))rec=JSON.parse(fs.readFileSync(file,'utf8'));const errors=validate(key,now,rec,GUIDE,IDS);console.log(JSON.stringify({figure:key,record:file,hashes:now,status:errors.length?'BLOCKED':'RECORD_VALID',errors}));if(errors.length)failures++;}
console.log('Changed/pending figures: '+required+'; blocked: '+failures+'. Record validation is not proof of human review.');if(failures)process.exitCode=1;
