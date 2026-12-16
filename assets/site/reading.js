/* Native details stay readable without scripts; deep links open their ancestors. */
(() => {
  function reveal() {
    let identifier;
    try { identifier = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target = identifier && document.getElementById(identifier);
    if (!target) return;
    // A link may name the details element itself, as well as a heading inside.
    let ancestor = target;
    while (ancestor) {
      if (ancestor.tagName === 'DETAILS') ancestor.open = true;
      ancestor = ancestor.parentElement;
    }
    target.tabIndex = -1;
    requestAnimationFrame(() => {
      target.scrollIntoView({block: 'start'});
      target.focus({preventScroll: true});
    });
  }
  window.addEventListener('hashchange', reveal);
  reveal();
  // One-click rapid-review fold toggle on standalone posts with multiple details.
  if (!document.querySelector('.course-toc')) {
    const intro = document.querySelector('.reading-intro');
    const foldables = [...document.querySelectorAll('.reading-content details:not([data-reading-history])')];
    if (intro && foldables.length >= 3) {
      const initialOpen = new Map(foldables.map(d => [d, d.open]));
      const bar = document.createElement('div');
      bar.className = 'reading-review-tools';
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'reading-fold-toggle';
      btn.setAttribute('aria-pressed', 'false');
      btn.textContent = `展开本页全部折叠内容（${foldables.length} 处）`;
      btn.addEventListener('click', () => {
        const openAll = btn.getAttribute('aria-pressed') !== 'true';
        btn.setAttribute('aria-pressed', String(openAll));
        btn.textContent = openAll ? '恢复默认折叠状态' : `展开本页全部折叠内容（${foldables.length} 处）`;
        for (const d of foldables) d.open = openAll ? true : Boolean(initialOpen.get(d));
      });
      bar.append(btn);
      intro.append(bar);
    }
  }
  // Dense research plots keep their aspect ratio and offer a larger view.
  const selectors = '.work-mechanism svg, [data-reading-inline-zoom] svg' + (document.querySelector('[data-reading-plot-zoom]')
    ? ', .work-original-report figure img, .work-original-report .diagram svg' : '');
  const plots = [...document.querySelectorAll(selectors)].filter(plot =>
    !plot.closest('mjx-container, .katex, .MathJax_SVG'));
  if (plots.length && typeof HTMLDialogElement !== 'undefined' &&
      typeof HTMLDialogElement.prototype.showModal === 'function') {
    const dialog = document.createElement('dialog');
    dialog.id = 'reading-plot-dialog';
    dialog.className = 'reading-plot-dialog';
    const close = document.createElement('button');
    close.type = 'button';
    close.textContent = '关闭';
    const title = document.createElement('p');
    title.id = 'reading-plot-title';
    dialog.setAttribute('aria-labelledby', title.id);
    const scroll = document.createElement('div');
    scroll.className = 'reading-plot-scroll';
    const image = document.createElement('img');
    scroll.append(image);
    dialog.append(close, title, scroll);
    document.body.append(dialog);
    close.addEventListener('click', () => dialog.close());
    for (const plot of plots) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'reading-plot-open';
      button.textContent = '放大查看原图';
      button.setAttribute('aria-haspopup', 'dialog');
      button.setAttribute('aria-controls', dialog.id);
      button.addEventListener('click', () => {
        const figure = plot.closest('figure');
        const label = plot.alt || plot.getAttribute('aria-label') ||
          plot.querySelector('title')?.textContent.trim() ||
          figure?.querySelector('figcaption')?.textContent.trim() || '研究机制图';
        title.textContent = label;
        image.src = plot.tagName.toLowerCase() === 'svg'
          ? 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(plot))
          : plot.src;
        image.alt = label;
        const inline = plot.closest('[data-reading-inline-zoom]');
        image.style.minWidth = inline
          ? Math.max(1100, parseFloat(getComputedStyle(inline).getPropertyValue('--reading-inline-width')) || 0) + 'px'
          : '';
        dialog.showModal();
        scroll.scrollTo({top: 0, left: 0});
        close.focus();
      });
      (plot.closest('[data-reading-inline-zoom]') || plot).after(button);
    }
  }
})();
