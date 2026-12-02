/* Equal description columns in native three-column tables. */
(() => {
  const selector = 'article figure[id^="tbl-"] table';
  function layout() {
    for (const table of document.querySelectorAll(selector)) {
      if (table.tHead?.rows[0]?.cells.length !== 3) continue;
      const cells = [...table.rows].map(row => row.cells[0]).filter(Boolean);
      let width = 0;
      for (const cell of cells) {
        const range = document.createRange();
        range.selectNodeContents(cell);
        const textWidth = range.getBoundingClientRect().width;
        const style = getComputedStyle(cell);
        width = Math.max(width, textWidth + parseFloat(style.paddingLeft) + parseFloat(style.paddingRight) + parseFloat(style.borderLeftWidth) + parseFloat(style.borderRightWidth));
      }
      if (width > 0) table.style.setProperty('--label-width', Math.ceil(width + 1) + 'px');
    }
  }
  window.layoutBookTables = layout;
  const ready = () => { layout(); document.fonts.ready.then(layout); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready, {once:true}); else ready();
  window.addEventListener('resize', layout);
  window.addEventListener('beforeprint', layout);
})();
