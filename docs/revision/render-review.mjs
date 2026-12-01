// Review only: browser-rendered SVG text bounds and JIS B5 proof pages.
// This does not approve visual layout or the final publisher's pagination.
import { chromium } from 'playwright';
import { mkdir, writeFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';

const out = 'review-output';
await mkdir(out, { recursive: true });
const paths = ['index.html','chapters/prologue.html', ...Array.from({length:10},(_,i)=>'chapters/ch'+String(i+1).padStart(2,'0')+'.html'), 'chapters/epilogue.html','appendix/terms.html','appendix/practice.html'];
const browser = await chromium.launch({headless:true});
const page = await browser.newPage({viewport:{width:1440,height:1000},deviceScaleFactor:1});
const report = {commit:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),proof:{size:'182 x 257 mm (JIS B5)',margin:'12 mm top, 15 mm sides and bottom',note:'Browser proof only; not a final POD interior.'},pages:[],issues:[]};
try {
  for(const path of paths){
    await page.goto('http://127.0.0.1:8765/'+path,{waitUntil:'networkidle'});
    await page.evaluate(async()=>{await document.fonts.ready;});
    const figures=await page.locator('article svg').evaluateAll(nodes=>nodes.map((svg,i)=>{
      const b=svg.viewBox.baseVal, root=svg.getScreenCTM();
      const id=svg.closest('figure')?.id || 'svg-'+(i+1);
      const result={id,viewBox:[b.x,b.y,b.width,b.height],labels:0,overflow:[],overlapCandidates:[]};
      if(!root || !b.width || !b.height)return result;
      const inverse=root.inverse();
      const texts=[];
      for(const el of svg.querySelectorAll('text')){
        if(!el.textContent.trim()||!el.getScreenCTM()||getComputedStyle(el).display==='none')continue;
        const q=el.getBBox(), m=inverse.multiply(el.getScreenCTM());
        const pts=[[q.x,q.y],[q.x+q.width,q.y],[q.x,q.y+q.height],[q.x+q.width,q.y+q.height]].map(([x,y])=>new DOMPoint(x,y).matrixTransform(m));
        const x0=Math.min(...pts.map(p=>p.x)),x1=Math.max(...pts.map(p=>p.x)),y0=Math.min(...pts.map(p=>p.y)),y1=Math.max(...pts.map(p=>p.y));
        const t={text:el.textContent.trim(),x0,x1,y0,y1};
        result.labels++;
        if(x0<b.x-1.5||y0<b.y-1.5||x1>b.x+b.width+1.5||y1>b.y+b.height+1.5)result.overflow.push(t);
        for(const old of texts){
          const dx=Math.min(old.x1,x1)-Math.max(old.x0,x0),dy=Math.min(old.y1,y1)-Math.max(old.y0,y0);
          if(dx>3&&dy>3&&dx*dy>Math.min((old.x1-old.x0)*(old.y1-old.y0),(x1-x0)*(y1-y0))*0.12)result.overlapCandidates.push([old.text,t.text]);
        }
        texts.push(t);
      }
      // Header boundary candidates: a text box crossing a compact blue header's lower edge.
      result.headerCrossingCandidates=[];
      for(const el of svg.querySelectorAll('rect, path')){
        if(el.closest('defs')||!el.getScreenCTM())continue;
        const color=(el.getAttribute('fill')||'').toLowerCase();
        if(!['#e0f2fe','#0284c7'].includes(color))continue;
        const q=el.getBBox(),m=inverse.multiply(el.getScreenCTM());
        const corners=[[q.x,q.y],[q.x+q.width,q.y],[q.x,q.y+q.height],[q.x+q.width,q.y+q.height]].map(([x,y])=>new DOMPoint(x,y).matrixTransform(m));
        const x0=Math.min(...corners.map(p=>p.x)),x1=Math.max(...corners.map(p=>p.x)),y0=Math.min(...corners.map(p=>p.y)),y1=Math.max(...corners.map(p=>p.y));
        if(x1-x0<80||y1-y0<18||y1-y0>65)continue;
        for(const t of texts){
          const dx=Math.min(x1,t.x1)-Math.max(x0,t.x0);
          if(dx>8&&t.y0<y1-1&&t.y1>y1+1&&t.y0>y0)result.headerCrossingCandidates.push({text:t.text,header:[x0,y0,x1,y1]});
        }
      }
      return result;
    }));
    const prefix=path.replaceAll('/','-').replace('.html','');
    for(let i=0;i<figures.length;i++){
      const fig=page.locator('article svg').nth(i);
      await fig.screenshot({path:out+'/'+prefix+'-figure-'+(i+1)+'.png'});
      for(const item of figures[i].overflow)report.issues.push({type:'SVG_TEXT_OUTSIDE_VIEWBOX',path,figure:figures[i].id,text:item.text});
    }
    await page.addStyleTag({content:'@page { size: 182mm 257mm; margin: 12mm 15mm 15mm; }'});
    const pdf=out+'/'+prefix+'-B5-proof.pdf';
    await page.pdf({path:pdf,preferCSSPageSize:true,printBackground:true});
    const info=execFileSync('pdfinfo',[pdf],{encoding:'utf8'});
    const count=Number(info.match(/^Pages:\s+(\d+)/m)?.[1]);
    if(!count)throw new Error('PDF page count unavailable: '+path);
    report.pages.push({path,pdfPages:count,figures});
  }
  report.totalPages=report.pages.reduce((n,p)=>n+p.pdfPages,0);
  report.totalFigures=report.pages.reduce((n,p)=>n+p.figures.length,0);
  report.overlapCandidates=report.pages.reduce((n,p)=>n+p.figures.reduce((m,f)=>m+f.overlapCandidates.length,0),0);
  report.headerCrossingCandidates=report.pages.reduce((n,p)=>n+p.figures.reduce((m,f)=>m+(f.headerCrossingCandidates||[]).length,0),0);
  await writeFile(out+'/report.json',JSON.stringify(report,null,2));
  const summary='B5 browser proof: '+report.totalPages+' pages; '+report.totalFigures+' SVGs; '+report.issues.length+' text boundary violations; '+report.overlapCandidates+' text overlap candidates; '+report.headerCrossingCandidates+' header crossing candidates (manual review required).';
  console.log(summary);
  console.log('::notice title=Review metrics::'+summary);
  for(const issue of report.issues)console.log('::warning title=SVG text outside viewBox::'+issue.path+' '+issue.figure+' '+issue.text.replaceAll('\n',' '));
  for(const p of report.pages)for(const f of p.figures)for(const c of f.headerCrossingCandidates||[])console.log('::warning title=SVG header crossing candidate::'+p.path+' '+f.id+' '+c.text.replaceAll('\n',' '));
  if(process.env.GITHUB_STEP_SUMMARY){
    await writeFile(process.env.GITHUB_STEP_SUMMARY,'# Browser and B5 proof review\n\n'+summary+'\n\n| Page | PDF pages | SVGs |\n|---|---:|---:|\n'+report.pages.map(p=>'| '+p.path+' | '+p.pdfPages+' | '+p.figures.length+' |').join('\n')+'\n\nArtifacts contain screenshot previews and per-section proof PDFs. Final typesetting and visual/rights review are separate.\n');
  }
} finally {await browser.close();}
