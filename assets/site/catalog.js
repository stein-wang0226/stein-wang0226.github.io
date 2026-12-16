/* Progressive enhancement: the server-rendered catalog stays readable on failure. */
(async () => {
  const form = document.querySelector('#catalog-form');
  if (!form) return;
  // Progressive guide hub tabs and directory expand-all toggle.
  const tabBar = document.querySelector('[data-guide-tabs]');
  const panels = [...document.querySelectorAll('[data-guide-panel]')];
  function activateGuidePanel(targetName) {
    if (!tabBar || !panels.length) return;
    for (const btn of tabBar.querySelectorAll('[data-guide-target]')) {
      const selected = btn.dataset.guideTarget === targetName;
      btn.setAttribute('aria-selected', String(selected));
      btn.tabIndex = selected ? 0 : -1;
    }
    for (const panel of panels) {
      const active = panel.dataset.guidePanel === targetName;
      panel.hidden = !active;
      if (active) {
        const rootDetails = panel.querySelector(':scope > details');
        if (rootDetails) rootDetails.open = true;
      }
    }
  }
  function revealGuideHash() {
    let raw = '';
    try { raw = decodeURIComponent(location.hash.slice(1)); } catch { return false; }
    if (!raw) return false;
    const el = document.getElementById(raw);
    if (!el) return false;
    const panel = el.closest('[data-guide-panel]');
    if (panel) {
      activateGuidePanel(panel.dataset.guidePanel);
      let cur = el;
      while (cur && cur !== panel) {
        if (cur.tagName === 'DETAILS') cur.open = true;
        cur = cur.parentElement;
      }
      requestAnimationFrame(() => el.scrollIntoView({block: 'start'}));
      return true;
    }
    return false;
  }
  if (tabBar && panels.length) {
    tabBar.hidden = false;
    if (!revealGuideHash()) activateGuidePanel('routes');
    const tabs = [...tabBar.querySelectorAll('[data-guide-target]')];
    tabBar.addEventListener('click', event => {
      const btn = event.target.closest('[data-guide-target]');
      if (btn) activateGuidePanel(btn.dataset.guideTarget);
    });
    tabBar.addEventListener('keydown', event => {
      if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') return;
      const idx = tabs.indexOf(document.activeElement);
      if (idx === -1) return;
      event.preventDefault();
      const next = tabs[(idx + (event.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
      activateGuidePanel(next.dataset.guideTarget);
      next.focus();
    });
    window.addEventListener('hashchange', revealGuideHash);
    document.addEventListener('click', event => {
      const link = event.target.closest('a[href*="#"]');
      if (!link) return;
      const url = new URL(link.href, location.href);
      if (url.pathname === location.pathname && url.hash) {
        const targetEl = document.getElementById(decodeURIComponent(url.hash.slice(1)));
        const panel = targetEl?.closest('[data-guide-panel]');
        if (panel) activateGuidePanel(panel.dataset.guidePanel);
      }
    });
  }
  const dirToggle = document.querySelector('[data-directory-toggle]');
  if (dirToggle) {
    dirToggle.hidden = false;
    dirToggle.addEventListener('click', () => {
      const expand = dirToggle.dataset.directoryToggle !== 'true';
      dirToggle.dataset.directoryToggle = String(expand);
      dirToggle.textContent = expand ? '收起全部主题' : '展开全部主题';
      for (const d of document.querySelectorAll('#directory details')) d.open = expand;
    });
  }
  // Keep edits made before the asynchronous catalog has finished loading.
  const pendingFields = new Set();
  const remember = event => {
    if (event.target.name) pendingFields.add(event.target.name);
  };
  const deferSubmit = event => {
    event.preventDefault();
    for (const key of ['q', 'topic', 'type', 'sort']) pendingFields.add(key);
  };
  form.addEventListener('input', remember);
  form.addEventListener('change', remember);
  form.addEventListener('submit', deferSubmit);
  try {
    const catalog = new URL('catalog.json', location.href);
    if (form.dataset.catalogVersion) catalog.searchParams.set('v', form.dataset.catalogVersion);
    const response = await fetch(catalog);
    if (!response.ok) throw new Error('catalog');
    const data = await response.json();
    const fields = Object.fromEntries(['q', 'topic', 'type', 'sort'].map(k => [k, form.elements[k]]));
    const notice = document.querySelector('#catalog-notice');
    const container = document.querySelector('#catalog-results');
    const chips = document.querySelector('#topic-chips');
    const clear = document.querySelector('#clear-filters');
    const icon = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    const esc = text => String(text).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    function restore(preserveEdits = false) {
      const params = new URLSearchParams(location.search);
      const legacy = params.get('category');
      notice.textContent = '';
      if (legacy) {
        const mapping = data.compatibility.legacy_values?.[legacy];
        if (mapping) {
          for (const [k, v] of Object.entries(mapping)) {
            const existing = params.get(k);
            const valid = k === 'origin' ? existing === 'external' :
              fields[k] && Array.from(fields[k].options || []).some(o => o.value === existing && existing);
            if (!valid) params.set(k, v);
          }
        } else {
          for (const k of ['q', 'topic', 'type', 'origin']) params.delete(k);
          notice.textContent = '原分类无法识别，已恢复完整目录。';
        }
        params.delete('category');
      }
      for (const [k, field] of Object.entries(fields)) {
        if (preserveEdits && pendingFields.has(k)) continue;
        const rawValue = params.get(k);
        const value = (k === 'topic' ? data.compatibility.topic_aliases?.[rawValue] : null)
          || rawValue || (k === 'sort' ? 'updated-desc' : '');
        field.value = value;
        if (k !== 'q' && field.value !== value) {
          field.value = k === 'sort' ? 'updated-desc' : '';
          notice.textContent = '部分筛选值无法识别，已恢复有效条件。';
        }
      }
      if (params.get('origin') === 'external') {
        notice.textContent = '独立子站列在本地文章下方。';
        document.querySelector('#external').scrollIntoView();
      }
      update(preserveEdits && pendingFields.size > 0);
    }
    function update(write = true) {
      const state = Object.fromEntries(Object.entries(fields).map(([k, f]) => [k, f.value]));
      if (write) {
        const params = new URLSearchParams(location.search);
        params.delete('category');
        for (const [k, v] of Object.entries(state)) {
          params.delete(k);
          if (v && !(k === 'sort' && v === 'updated-desc')) params.set(k, v);
        }
        history.replaceState(null, '', location.pathname + (params.size ? '?' + params : '') + location.hash);
      }
      const query = state.q.trim().toLocaleLowerCase();
      const includeChapters = !!(query || state.topic || state.type);
      const filtered = !!(query || state.topic || state.type || state.sort !== 'updated-desc');
      for (const chip of chips.querySelectorAll('button')) {
        chip.setAttribute('aria-pressed', String(chip.dataset.topic === state.topic));
      }
      clear.hidden = !filtered;
      const rows = data.entries.filter(e => (query ? true : e.origin === 'local' && e.status === 'published')
        && (includeChapters || e.kind !== 'chapter')
        && (!state.topic || e.topic === state.topic || e.secondary_topics?.includes(state.topic)
          || e.sections?.some(s => s.topic === state.topic || s.secondary_topics?.includes(state.topic)))
        && (!state.type || e.type === state.type || e.sections?.some(s => s.type === state.type
          && (!state.topic || s.topic === state.topic || s.secondary_topics?.includes(state.topic))
          && (!query || s.search.includes(query))))
        && (!query || e.search.includes(query)));
      rows.sort((a, b) => state.sort !== 'title' && (a.updated || b.updated) && a.updated !== b.updated
        ? (b.updated || '').localeCompare(a.updated || '')
        : (a.title < b.title ? -1 : a.title > b.title ? 1 : a.id.localeCompare(b.id)));
      const owners = new Set((data.concept_owners || []).filter(o =>
        `${o.key} ${o.label}`.toLowerCase().includes(query)).map(o => o.entry));
      if (query) rows.sort((a, b) => Number(owners.has(b.id)) - Number(owners.has(a.id))
        || Number(b.reading_role === 'core') - Number(a.reading_role === 'core'));
      function renderCard(e, headingTag = 'h3') {
        const topic = data.topics.find(t => t.id === e.topic).label;
        const type = data.types.find(t => t.id === e.type).label;
        const parent = e.series && data.entries.find(row => row.id === e.series);
        const children = data.entries.filter(c => c.series === e.id && c.status === 'published').sort((a,b) => a.order-b.order);
        const isProject = e.tags?.includes('Personal Project');
        const sectionCount = children.length || e.sections?.length || 0;
        const matchingSections = (e.sections || []).filter(s =>
          (!state.topic || s.topic === state.topic || s.secondary_topics?.includes(state.topic))
          && (!state.type || e.type === state.type || s.type === state.type)
          && (!query || s.search.includes(query)));
        return `<article class="note-card${e.kind === 'series' ? ' series-card' : (isProject ? ' project-note-card' : '')}" data-entry="${esc(e.id)}"><div class="tag">${isProject ? '<span class="badge-project">个人研究项目</span>' : ''}<span>${esc(topic)}</span><span class="note-type">${esc(type)}${e.kind === 'chapter' ? ' · 系列章节' : ''}</span>${sectionCount ? `<span class="note-type">${sectionCount} 章连续阅读</span>` : ''}</div>
          <${headingTag} class="note-card-title"><a href="${esc(e.url)}">${esc(e.title)}</a></${headingTag}><p>${esc(e.summary)}</p>
          ${parent ? `<p>所属系列：<a href="${esc(parent.url)}">${esc(parent.title)}</a></p>` : ''}
          ${(query || state.topic || state.type) && matchingSections.length ? `<ul class="catalog-section-matches" aria-label="匹配小节">${matchingSections.map(s=>`<li><a href="${esc(s.url)}">${esc(s.title)}</a></li>`).join('')}</ul>` : ''}
          <div class="card-bottom"><span class="note-date">${esc(e.updated || '更新时间待确认')}</span>
          <a class="card-open" href="${esc(e.url)}" aria-label="阅读${esc(e.title)}">${e.kind === 'series' ? '进入专题' : '阅读笔记'}${icon}</a></div>
          ${children.length ? `<details><summary>展开本专题 ${children.length} 个教学小节</summary><ol>${children.map(c=>`<li><a href="${esc(c.url)}">${esc(c.title)}</a></li>`).join('')}</ol></details>` : ''}
          ${e.sections?.length && !query && !state.topic && !state.type ? `<details><summary>展开本专题 ${e.sections.length} 个教学小节</summary><ol>${e.sections.map(s=>`<li><a href="${esc(s.url)}">${esc(s.title)}</a></li>`).join('')}</ol></details>` : ''}</article>`;
      }
      if (query || state.topic) {
        container.innerHTML = '<div class="note-grid">' + rows.map(e => renderCard(e, 'h3')).join('') + '</div>';
      } else {
        const groups = data.topics.map(t => ({
          label: t.label, entries: rows.filter(e => e.topic === t.id && e.reading_role === 'core')
        }));
        groups.push({label: '推导、代码、题库与完整报告参考', entries: rows.filter(e => e.reading_role === 'reference')});
        groups.push({label: '前沿滚动追踪', entries: rows.filter(e => e.reading_role === 'tracker')});
        container.innerHTML = groups.filter(g => g.entries.length).map(g =>
          `<section class="catalog-group"><div class="catalog-group-head"><h3>${esc(g.label)}</h3><span>${g.entries.length} 项</span></div><div class="note-grid">${g.entries.map(e => renderCard(e, 'h4')).join('')}</div></section>`).join('');
      }
      for (const section of document.querySelectorAll('.supplemental')) section.hidden = !!query;
      for (const section of document.querySelectorAll('#project-review, #navigation-hub')) section.hidden = filtered;
      document.querySelector('#result-count').textContent = `${rows.length} 项匹配内容`;
      document.querySelector('#no-results').hidden = !!rows.length;
    }
    form.addEventListener('submit', event => { event.preventDefault(); update(); });
    form.addEventListener('input', () => update());
    // The query already updates on input. Rerendering on its blur removes a
    // result link between mousedown and click, swallowing the first navigation.
    form.addEventListener('change', event => {
      if (event.target.name !== 'q') update();
    });
    clear.addEventListener('click', () => {
      for (const [k, f] of Object.entries(fields)) f.value = k === 'sort' ? 'updated-desc' : '';
      notice.textContent = ''; update(); fields.q.focus();
    });
    chips.addEventListener('click', event => {
      const chip = event.target.closest('button[data-topic]');
      if (!chip) return;
      fields.topic.value = chip.dataset.topic;
      update();
    });
    window.addEventListener('popstate', () => restore());
    restore(true);
    document.querySelector('#topic-fallback').hidden = true;
    chips.hidden = false;
  } catch {
    document.querySelector('#catalog-notice').textContent = '筛选暂不可用，以下目录和章节链接仍可浏览。';
  } finally {
    form.removeEventListener('input', remember);
    form.removeEventListener('change', remember);
    form.removeEventListener('submit', deferSubmit);
  }
})();
