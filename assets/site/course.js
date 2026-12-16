/* Native mobile directory, scroll-spy chapter tracking, and rapid-review fold controls. */
(() => {
  const toc = document.querySelector('.course-toc');
  if (!toc) return;
  const mobile = matchMedia('(max-width: 900px)');
  const adapt = () => { toc.open = !mobile.matches; };
  adapt();
  mobile.addEventListener('change', adapt);
  toc.addEventListener('click', event => {
    if (event.target.closest('a') && mobile.matches) toc.open = false;
  });

  const chapters = [...document.querySelectorAll('.course-body > .course-chapter[id]')];
  const chapterItems = new Map(
    [...toc.querySelectorAll('li[data-chapter]')].map(li => [li.dataset.chapter, li])
  );
  const focusLinks = [...toc.querySelectorAll('.course-focus a[href^="#"]')];
  const focusTargets = focusLinks
    .map(link => ({link, el: document.getElementById(decodeURIComponent(link.getAttribute('href').slice(1)))}))
    .filter(item => item.el);
  const progress = toc.querySelector('[data-toc-progress]');
  const tools = toc.querySelector('[data-toc-tools]');
  const expandBtn = toc.querySelector('[data-toc-expand]');
  const foldsBtn = toc.querySelector('[data-course-folds]');

  if (chapters.length > 4) {
    toc.dataset.tocCompact = 'true';
  }
  if (tools) tools.hidden = false;

  if (expandBtn) {
    if (chapters.length <= 4) {
      expandBtn.hidden = true;
    } else {
      expandBtn.addEventListener('click', () => {
        const expanded = expandBtn.dataset.tocExpand !== 'true';
        expandBtn.dataset.tocExpand = String(expanded);
        expandBtn.setAttribute('aria-pressed', String(expanded));
        expandBtn.textContent = expanded ? '仅展开当前章' : '展开全部小节';
        toc.dataset.tocCompact = expanded ? 'false' : 'true';
      });
    }
  }

  if (foldsBtn) {
    const foldables = [...document.querySelectorAll('.course-body details:not([data-reading-history])')];
    if (!foldables.length) {
      foldsBtn.hidden = true;
    } else {
      const initialOpen = new Map(foldables.map(d => [d, d.open]));
      foldsBtn.addEventListener('click', () => {
        const openAll = foldsBtn.dataset.courseFolds !== 'true';
        foldsBtn.dataset.courseFolds = String(openAll);
        foldsBtn.setAttribute('aria-pressed', String(openAll));
        foldsBtn.textContent = openAll ? '恢复默认折叠' : '展开全部推导';
        for (const d of foldables) {
          d.open = openAll ? true : Boolean(initialOpen.get(d));
        }
      });
    }
  }

  if (!chapters.length) return;
  let ticking = false;
  function syncActive() {
    ticking = false;
    const threshold = 120;
    let activeChapter = chapters[0];
    for (const ch of chapters) {
      if (ch.getBoundingClientRect().top <= threshold) activeChapter = ch;
      else break;
    }
    const idx = chapters.indexOf(activeChapter) + 1;
    if (progress) {
      progress.textContent = `${String(idx).padStart(2, '0')} / ${String(chapters.length).padStart(2, '0')} 章`;
    }
    for (const [id, li] of chapterItems) {
      li.classList.toggle('is-active', id === activeChapter.id);
    }
    let activeFocus = null;
    for (const item of focusTargets) {
      if (!activeChapter.contains(item.el)) continue;
      if (item.el.getBoundingClientRect().top <= threshold + 40) activeFocus = item.link;
    }
    for (const link of focusLinks) {
      link.classList.toggle('is-active', link === activeFocus);
    }
  }
  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(syncActive);
    }
  }, {passive: true});
  window.addEventListener('hashchange', () => requestAnimationFrame(syncActive));
  syncActive();
})();
