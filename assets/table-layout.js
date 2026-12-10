/* Guide: measure logical item columns with the active font and print styles. */
(() => {
  const selector = 'article figure[id^="tbl-"] table';
  // Explicit semantic classification, not a fixed ratio or character count.
  const itemCounts = Object.freeze({'tbl-1-5':2,'tbl-1-7':2,'tbl-2-6':2,'tbl-10-1':2});
  window.bookTableItemCounts = itemCounts;
  function logicalRows(table) {
    const occupancy = [];
    return [...table.rows].map((row, ri) => {
      occupancy[ri] ||= [];
      let ci=0;
      return [...row.cells].map(cell => {
        while(occupancy[ri][ci]) ci++;
        const col=ci, span=cell.colSpan||1, height=cell.rowSpan||1;
        for(let r=ri;r<ri+height;r++){
          occupancy[r] ||= [];
          for(let c=col;c<col+span;c++) occupancy[r][c]=true;
        }
        ci+=span;
        return {cell,col,span};
      });
    });
  }
  function layout() {
    for (const table of document.querySelectorAll(selector)) {
      const id=table.closest('figure').id;
      const rows=logicalRows(table), cells=rows.flat();
      const count=Math.max(0,...cells.map(x=>x.col+x.span));
      if(count<2) continue;
      const items=Math.min(count-1,itemCounts[id]||1);
      const widths=Array(items).fill(0);
      for(const {cell,col,span} of cells){
        cell.classList.toggle('first-col',col===0);
        cell.classList.toggle('item-cell',col+span<=items);
        if(col+span>items) continue;
        const range=document.createRange();range.selectNodeContents(cell);
        const style=getComputedStyle(cell);
        const textWidth=range.getBoundingClientRect().width;
        const min=textWidth+parseFloat(style.paddingLeft)+parseFloat(style.paddingRight)+parseFloat(style.borderLeftWidth)+parseFloat(style.borderRightWidth);
        if(span===1) widths[col]=Math.max(widths[col],min);
      }
      for(const {cell,col,span} of cells){
        if(span<=1||col+span>items)continue;
        const range=document.createRange();range.selectNodeContents(cell);
        const st=getComputedStyle(cell);
        const min=range.getBoundingClientRect().width+parseFloat(st.paddingLeft)+parseFloat(st.paddingRight);
        const deficit=Math.max(0,min-widths.slice(col,col+span).reduce((a,b)=>a+b,0));
        for(let i=col;i<col+span;i++) widths[i]+=deficit/span;
      }
      let group=table.querySelector(':scope > colgroup[data-guide-layout]');
      if(!group){group=document.createElement('colgroup');group.dataset.guideLayout='true';table.insertBefore(group,table.tHead||table.firstChild);}
      group.replaceChildren();
      for(let i=0;i<count;i++){
        const col=document.createElement('col');
        col.className=i<items?'item-col':'detail-col';
        if(i<items)col.style.width=Math.ceil(widths[i]+1)+'px';
        group.append(col);
      }
    }
  }
  window.layoutBookTables=layout;
  const ready=()=>{layout();document.fonts.ready.then(layout);};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',ready,{once:true});else ready();
  window.addEventListener('resize',layout);
  window.addEventListener('beforeprint',layout);
})();
