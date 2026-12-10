// Review only: browser-rendered SVG text bounds and JIS B5 proof pages.
// This does not approve visual layout or the final publisher's pagination.
import { chromium } from 'playwright';
import { mkdir, writeFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';

const out = 'review-output';
await mkdir(out, { recursive: true });
const paths = ['index.html','chapters/prologue.html', ...Array.from({length:10},(_,i)=>'chapters/ch'+String(i+1).padStart(2,'0')+'.html'), 'chapters/epilogue.html','appendix/terms.html','appendix/practice.html','appendix/references.html'];
const browser = await chromium.launch({headless:true});
const page = await browser.newPage({viewport:{width:1440,height:1000},deviceScaleFactor:1});
const report = {commit:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),proof:{size:'182 x 257 mm (JIS B5)',margin:'12 mm top, 15 mm sides and bottom',note:'Browser proof only; not a final POD interior.'},pages:[],issues:[]};

// Check the rendered first-column text fragments, not only the CSS declaration.
// Print viewport approximates the B5 content width: 182 - 15 - 15 mm.
async function inspectTables(page, mode){
  return await page.locator('article figure[id^="tbl-"] table').evaluateAll((tables,mode)=>tables.map(table=>{
    const id=table.closest('figure').id;
    const wrap=table.closest('.table-wrap')||table.parentElement;
    const labels=[];
    for(const row of table.rows){
      const cell=row.cells[0];
      if(!cell)continue;
      const range=document.createRange();range.selectNodeContents(cell);
      const rects=Array.from(range.getClientRects()).filter(r=>r.width>0.5&&r.height>0.5);
      const lines=[];
      for(const r of rects){if(!lines.some(y=>Math.abs(y-r.top)<Math.max(3,r.height*0.35)))lines.push(r.top);}
      const style=getComputedStyle(cell); const usable=cell.clientWidth-parseFloat(style.paddingLeft)-parseFloat(style.paddingRight); labels.push({text:cell.innerText.trim(),lines:lines.length,nowrap:style.whiteSpace==='nowrap',overflow:Math.max(0,range.getBoundingClientRect().width-usable)});
    }
    const cells=Array.from(table.tHead?.rows[0]?.cells||[]);const widths=cells.map(c=>c.getBoundingClientRect().width);
    if(!window.bookTableItemCounts)throw new Error('table item classification not loaded');
    const categoryCount=Math.min(cells.length-1,window.bookTableItemCounts[id]||1);
    const logicalCells=[];const occupied=[];
    for(const [ri,row] of Array.from(table.rows).entries()){
      occupied[ri]??=[];let col=0;
      for(const cell of row.cells){
        while(occupied[ri][col])col++;
        const span=cell.colSpan||1,rs=cell.rowSpan||1;
        for(let rr=ri;rr<ri+rs;rr++){occupied[rr]??=[];for(let cc=col;cc<col+span;cc++)occupied[rr][cc]=true;}
        const range=document.createRange();range.selectNodeContents(cell);
        const rects=Array.from(range.getClientRects()).filter(r=>r.width>0.5&&r.height>0.5);
        const lines=[];for(const r of rects){if(!lines.some(y=>Math.abs(y-r.top)<Math.max(3,r.height*0.35)))lines.push(r.top);}
        const style=getComputedStyle(cell),usable=cell.clientWidth-parseFloat(style.paddingLeft)-parseFloat(style.paddingRight);
        if(span===1&&col<categoryCount)logicalCells.push({column:col+1,text:cell.innerText.trim(),lines:lines.length,nowrap:style.whiteSpace==='nowrap',overflow:Math.max(0,range.getBoundingClientRect().width-usable)});
        col+=span;
      }
    }

    return {id,mode,labels,widths,categoryCount,logicalCells,equalColumnDiffPx:widths.length===3?Math.abs(widths[1]-widths[2]):0,overflowPx:Math.max(0,table.getBoundingClientRect().width-wrap.clientWidth)};
  }),mode);
}


/* Inspect actual text ranges across inline elements in prose paragraphs. */
async function inspectSentenceStarts(page,mode){
  return await page.locator('article p').evaluateAll((paragraphs,mode)=>{
    const issues=[];
    let inspected=0, boundaries=0;
    for(const [pi,p] of paragraphs.entries()){
      if(!p.getClientRects().length||p.closest('figure,pre,table,.chapter-divider')||p.matches('.chapter-divider-title,.chapter-divider-subtitle,.chapter-divider-detail'))continue;
      const walker=document.createTreeWalker(p,NodeFilter.SHOW_TEXT);
      const chars=[];let node;
      while(node=walker.nextNode()){
        if(node.parentElement.closest('code,pre,sup,svg,.visually-hidden'))continue;
        for(let i=0;i<node.length;i++)chars.push({ch:node.data[i],node,i});
      }
      const text=chars.map(c=>c.ch).join('');
      if(!text.trim())continue;
      inspected++;
      const range=document.createRange();
      const rect=i=>{
        if(i<0||i>=chars.length)return null;
        const c=chars[i];range.setStart(c.node,c.i);range.setEnd(c.node,c.i+1);
        const r=range.getBoundingClientRect();
        return r.width>0&&r.height>0?r:null;
      };
      const same=(a,b)=>a&&b&&Math.abs((a.top+a.bottom)/2-(b.top+b.bottom)/2)<Math.max(3,Math.min(a.height,b.height)*0.45);
      // A sentence-ending period must be followed by whitespace and a Korean sentence start.
      // This avoids versions, file names, URLs, decimals and most numbered labels.
      for(const m of text.matchAll(/\.(?=\s+[가-힣])/g)){
        const dot=m.index;
        if(!/[가-힣][.]/.test(text.slice(Math.max(0,dot-1),dot+1)))continue;
        let start=dot+1;while(start<chars.length&&/\s/.test(chars[start].ch))start++;
        const base=rect(dot),first=rect(start);boundaries++;
        if(!same(base,first))continue;
        let fragment='',next=-1;
        for(let k=start;k<chars.length;k++){
          if(/\s/.test(chars[k].ch))continue;
          if(!same(first,rect(k))){next=k;break;}
          fragment+=chars[k].ch;
          if(fragment.length>4)break;
        }
        if(fragment.length>=1&&fragment.length<=4&&next>=0){
          const section=p.closest('section[id]')?.id||(()=>{let n=p.previousElementSibling;while(n&&!/^H[23]$/.test(n.tagName))n=n.previousElementSibling;return n?.id||'';})();
          issues.push({mode,paragraph:pi+1,section,fragment,count:fragment.length,context:text.slice(Math.max(0,dot-50),Math.min(text.length,start+65)),text:fragment+' | '+text.slice(Math.max(0,dot-28),Math.min(text.length,start+55))});
        }
      }
    }
    return {mode,inspected,boundaries,issues};
  },mode);
}

try {
  for(const path of paths){
    // Reset the web environment for every page; the previous page ends in B5 print mode.
    await page.setViewportSize({width:1440,height:1000});
    await page.emulateMedia({media:'screen'});
    await page.goto('http://127.0.0.1:8765/'+path,{waitUntil:'networkidle'});
    await page.evaluate(async()=>{await document.fonts.ready; window.layoutBookTables?.();});
    const webTables=await inspectTables(page,'web');
    const webProse=await inspectSentenceStarts(page,'web');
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
    await page.setViewportSize({width:Math.floor(152*96/25.4),height:1000});
    await page.emulateMedia({media:'print'});
    await page.evaluate(async()=>{await document.fonts.ready; window.layoutBookTables?.();});
    const printTypography=await page.evaluate(()=>({body:getComputedStyle(document.body).fontSize,lineHeight:getComputedStyle(document.body).lineHeight,table:document.querySelector('article table')?getComputedStyle(document.querySelector('article table')).fontSize:null,heading:document.querySelector('article h2')?getComputedStyle(document.querySelector('article h2')).fontSize:null,code:document.querySelector('article pre:not(.prompt-input)')?getComputedStyle(document.querySelector('article pre:not(.prompt-input)')).fontSize:null,prompt:document.querySelector('article pre.prompt-input')?getComputedStyle(document.querySelector('article pre.prompt-input')).fontSize:null}));
    console.log('PRINT_TYPOGRAPHY '+path+' '+JSON.stringify(printTypography));
    const b5Tables=await inspectTables(page,'b5-print-width-preview');
    const b5Prose=await inspectSentenceStarts(page,'b5-print-width-preview');
    // Keep B5 print media and viewport for the actual PDF proof.
    for(const table of [...webTables,...b5Tables]){
      for(const label of table.labels){
        if(label.lines>1||!label.nowrap||label.overflow>2)report.issues.push({type:'TABLE_FIRST_COLUMN_WRAP',path,table:table.id,mode:table.mode,text:label.text,lines:label.lines,nowrap:label.nowrap});
      }
      for(const cell of table.logicalCells||[])if(cell.column>1&&(cell.lines>1||!cell.nowrap||cell.overflow>2))report.issues.push({type:'TABLE_CATEGORY_COLUMN_WRAP',path,table:table.id,mode:table.mode,text:'column '+cell.column+': '+cell.text});
      if(table.categoryCount===1&&table.equalColumnDiffPx>2)report.issues.push({type:'TABLE_WIDTH_REVIEW_CANDIDATE',path,table:table.id,mode:table.mode,text:'conditional equal-width review: '+table.equalColumnDiffPx.toFixed(1)+'px (not a failure)'});
      if(table.overflowPx>2)report.issues.push({type:'TABLE_HORIZONTAL_OVERFLOW',path,table:table.id,mode:table.mode,text:'overflow '+table.overflowPx.toFixed(1)+'px'});
    }
    const pdf=out+'/'+prefix+'-B5-proof.pdf';
    await page.pdf({path:pdf,preferCSSPageSize:true,printBackground:true});
    const info=execFileSync('pdfinfo',[pdf],{encoding:'utf8'});
    const count=Number(info.match(/^Pages:\s+(\d+)/m)?.[1]);
    if(!count)throw new Error('PDF page count unavailable: '+path);
    report.pages.push({path,pdfPages:count,printTypography,figures,tables:[...webTables,...b5Tables],prose:[webProse,b5Prose]});
    for(const result of [webProse,b5Prose])for(const issue of result.issues)report.issues.push({type:'SENTENCE_START_ORPHAN',path,...issue});
    console.log('PROSE_SCAN '+path+' '+JSON.stringify([webProse,b5Prose].map(x=>({mode:x.mode,paragraphs:x.inspected,boundaries:x.boundaries,issues:x.issues.length}))));
  }
  report.sentenceStartIssues=report.issues.filter(i=>i.type==='SENTENCE_START_ORPHAN').length;
  report.totalTables=report.pages.reduce((n,p)=>n+p.tables.filter(t=>t.mode==='web').length,0);
  report.tableEqualWidthIssues=report.issues.filter(i=>i.type==='TABLE_WIDTH_REVIEW_CANDIDATE').length;
  report.tableWrapIssues=report.issues.filter(i=>i.type==='TABLE_FIRST_COLUMN_WRAP').length;
  report.tableOverflowIssues=report.issues.filter(i=>i.type==='TABLE_HORIZONTAL_OVERFLOW').length;
  report.tableCategoryWrapIssues=report.issues.filter(i=>i.type==='TABLE_CATEGORY_COLUMN_WRAP').length;
  report.totalPages=report.pages.reduce((n,p)=>n+p.pdfPages,0);
  report.totalFigures=report.pages.reduce((n,p)=>n+p.figures.length,0);
  report.overlapCandidates=report.pages.reduce((n,p)=>n+p.figures.reduce((m,f)=>m+f.overlapCandidates.length,0),0);
  report.headerCrossingCandidates=report.pages.reduce((n,p)=>n+p.figures.reduce((m,f)=>m+(f.headerCrossingCandidates||[]).length,0),0);
  await writeFile(out+'/report.json',JSON.stringify(report,null,2));
  const summary='B5 browser proof: '+report.totalPages+' pages; '+report.totalFigures+' SVGs; '+report.issues.filter(i=>i.type==='SVG_TEXT_OUTSIDE_VIEWBOX').length+' SVG text boundary violations; '+report.totalTables+' tables; '+report.tableWrapIssues+' first-column wrapping issues; '+report.tableCategoryWrapIssues+' category-column wrapping issues; '+report.tableOverflowIssues+' table width warnings; '+report.tableEqualWidthIssues+' conditional table width review candidates; '+report.sentenceStartIssues+' sentence start orphan candidates; '+report.overlapCandidates+' text overlap candidates; '+report.headerCrossingCandidates+' header crossing candidates (manual review required).';
  console.log(summary);
  console.log('::notice title=Review metrics::'+summary);
  for(const issue of report.issues)console.log('::warning title='+issue.type+'::'+issue.path+' '+(issue.figure||issue.table||('paragraph '+issue.paragraph))+' '+(issue.mode||'')+' '+issue.text.replaceAll('\n',' '));
  for(const p of report.pages)for(const f of p.figures)for(const c of f.headerCrossingCandidates||[])console.log('::warning title=SVG header crossing candidate::'+p.path+' '+f.id+' '+c.text.replaceAll('\n',' '));
  if(process.env.GITHUB_STEP_SUMMARY){
    await writeFile(process.env.GITHUB_STEP_SUMMARY,'# Browser and B5 proof review\n\n'+summary+'\n\n| Page | PDF pages | SVGs |\n|---|---:|---:|\n'+report.pages.map(p=>'| '+p.path+' | '+p.pdfPages+' | '+p.figures.length+' |').join('\n')+'\n\nArtifacts contain screenshot previews and per-section proof PDFs. Final typesetting and visual/rights review are separate.\n');
  }
} finally {await browser.close();}
