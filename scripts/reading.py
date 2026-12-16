"""Add a reading shell without serializing or rewriting legacy scientific HTML."""
import html
import json
import re
from urllib.parse import urljoin, urlsplit
from render import load_md, route_path
from course import public_target

GROUPS = {"main": "主线", "extension": "研究扩展",
          "prerequisite": "按需先修与完整推导", "reference": "行业参考"}


def split_long_prose(body):
    """Break dense prose at safe sentence boundaries; retain all source wording."""
    def paragraph(match):
        attrs, inner = match[1], match[2]
        visible = html.unescape(re.sub(r"<[^>]+>", "", inner))
        if (len(visible.strip()) <= 220 or
                re.search(r"citation|mechanism-|equation|reading-meta", attrs) or
                re.search(r"\$|\\\(|\\\[|<svg\b|<script\b", inner)):
            return match[0]
        stack, cuts, length = [], [], 0
        for token in re.finditer(r"<!--.*?-->|<[^>]+>|[^<]+", inner, re.S):
            value = token[0]
            if value.startswith("<"):
                tag = re.match(r"</?([a-zA-Z][\w:-]*)", value)
                if not tag:
                    continue
                name = tag[1].lower()
                if value.startswith("</"):
                    if stack and stack[-1] == name:
                        stack.pop()
                elif name not in {"br", "img", "wbr", "hr", "input"} and not value.endswith("/>"):
                    stack.append(name)
                continue
            # Entities are kept intact; cuts occur only after literal punctuation.
            for offset, char in enumerate(value):
                length += 1
                if char in "。！？" and not stack and length >= 100:
                    cuts.append(token.start() + offset + 1)
                    length = 0
        # Keep citation-link-only tails with their sentence instead of splitting them out.
        def has_prose(segment):
            outside_links = re.sub(r"<a\b[^>]*>.*?</a>", "", segment, flags=re.S | re.I)
            visible = html.unescape(re.sub(r"<[^>]+>", "", outside_links))
            return re.search(r"[A-Za-z\u4e00-\u9fff]", visible) is not None
        cuts = [cut for cut in cuts if inner[cut:].strip() and has_prose(inner[cut:])]
        if not cuts:
            return match[0]
        starts, ends = [0] + cuts, cuts + [len(inner)]
        # Original IDs/attributes belong to the first paragraph only.
        classes = re.search(r'\bclass=(["\'])(.*?)\1', attrs, re.S)
        continuation = f' class="{html.escape(classes[2], quote=True)}"' if classes else ""
        return "\n".join(
            f'<p{attrs if i == 0 else continuation} data-reading-split="true">{inner[start:end]}</p>'
            for i, (start, end) in enumerate(zip(starts, ends)))
    fragments = re.split(r'(<!-- READING:HISTORY:START -->.*?<!-- READING:HISTORY:END -->)',
                         body, flags=re.S)
    return "".join(fragment if fragment.startswith("<!-- READING:HISTORY:START -->") else
                   re.sub(r"<p\b([^>]*)>(.*?)</p>", paragraph, fragment, flags=re.S | re.I)
                   for fragment in fragments)


def project_learning(ctx, entry):
    """Reuse authoritative project explanations in preserved full reports."""
    if entry.get("reading_role") != "reference" or "My Work" not in entry.get("tags", []):
        return ""
    overview = next((ctx.by_id[i] for i in entry.get("related", [])
                     if "Personal Project" in ctx.by_id[i].get("tags", [])), None)
    if not overview:
        return ""
    if entry.get("reading_revision") == "learning-20261115":
        link = ctx.rel(entry["url"], overview["url"])
        return ('<span id="work-study-guide" class="reading-anchor"></span>'
                '<span id="work-report-start" class="reading-anchor"></span>'
                f'<p class="site-page work-reading-link" role="region" aria-label="快速复习">快速复习与项目追问：'
                f'<a href="{link}">{html.escape(overview["title"])}</a>。'
                '本报告按章节展开方法、实验和复核证据。</p>')
    _, source = load_md(ctx.root / overview["source"])
    link = ctx.rel(entry["url"], overview["url"])
    parts = []
    for marker, label in (("KNOWLEDGE", "基础概念与机制图"),
                          ("EXAMPLE", "具体例子与公式解释"),
                          ("REVIEW", "工作总结与进一步阅读")):
        fragment = re.search(rf"<!-- WORK:{marker}:START -->(.*?)<!-- WORK:{marker}:END -->",
                             source, re.S)
        if not fragment:
            raise ValueError(f"{overview['id']}: missing WORK:{marker} learning section")
        # Reference anchors belong to the authoritative overview, not the legacy report.
        text = re.sub(r"\]\(#([^)]*)\)", lambda m: f"]({link}#{m[1]})", fragment[1])
        text = re.sub(r'href="#(ref-[^"]+)"', lambda m: f'href="{link}#{m[1]}"', text)
        rendered = ctx.md(text)
        # Markdown slug generation restarts for each fragment; namespace auto headings.
        rendered = re.sub(r'(<h[1-6]\b[^>]*\bid=")([^"]+)(")',
                          lambda m: m[1] + (m[2] if m[2].startswith("work-") else
                                            f"work-guide-{marker.lower()}-{m[2]}") + m[3],
                          rendered)
        parts.append(f'<details{" open" if marker == "KNOWLEDGE" else ""}>'
                     f'<summary>{label}</summary>{rendered}</details>')
    return ('<section class="site-page work-learning" id="work-study-guide" aria-label="项目知识讲解">'
            '<h2>知识讲解与工作复盘</h2>'
            f'<p>先理解概念、算例和证据边界，再读原报告。也可<a href="{link}">阅读完整方法总结</a>'
            '，或<a href="#work-report-start">直接进入原始完整报告</a>。</p>'
            + "".join(parts) + '</section><span id="work-report-start"></span>')


def chapter_directory(ctx, entry, chapters):
    def title(row):
        return html.escape(re.sub(r"^\d+\s*·\s*", "", row["title"]))
    groups = []
    for group in GROUPS:
        rows = [e for e in chapters if e.get("chapter_group", "main") == group]
        if not rows:
            continue
        groups.append(f'<section class="reading-chapter-group"><h3>{GROUPS[group]}</h3><ol>' + "".join(
            f'<li data-chapter="{html.escape(e["id"])}"><span class="chapter-number">{e["order"]:02}</span>'
            f'<div><a href="{ctx.rel(entry["url"], e["url"])}">{title(e)}</a>'
            f'<p>{html.escape(e["summary"])}</p></div></li>' for e in rows) + "</ol></section>")
    return '<section class="reading-chapters" id="series-chapters"><h2>章节目录</h2>' + "".join(groups) + "</section>"


def decorate(ctx, entry, text):
    path = entry["url"]
    esc = lambda value: html.escape(str(value), quote=True)
    def reading_target(target, anchor=""):
        url, fragment = public_target(target, anchor, ctx.by_id)
        return ctx.rel(path, url) + ("#" + fragment if fragment else "")
    # Replace only the previous generated navigation, not article controls.
    text = re.sub(r"<!-- SITE:NAV:START -->.*?<!-- SITE:NAV:END -->", "", text, flags=re.S)
    text = re.sub(r'<link\b[^>]*href=["\'][^"\']*assets/site/site\.css["\'][^>]*>', "", text)
    text = re.sub(r'<footer\b[^>]*class=["\']site-footer["\'][^>]*>.*?</footer>',
                  "", text, flags=re.S)
    topic = next(t["label"] for t in ctx.site["topics"] if t["id"] == entry["topic"])
    form = next(t["label"] for t in ctx.site["types"] if t["id"] == entry["type"])
    review = {"unreviewed": "科研事实尚未全面复核", "needs-review": "含待补齐或待核实项",
              "reviewed": "已按内容检查记录复核"}[entry["review_status"]]
    intro_id = "reading-intro" if re.search(r'\bid=["\']site-main["\']', text) else "site-main"
    # The frozen historical document keeps its own h1; the shell is a label.
    intro_title = (f'<p class="reading-original-title">{esc(entry["title"])}</p>'
                   if entry["status"] == "archived" else f'<h1>{esc(entry["title"])}</h1>')
    from course import fragment_metrics
    body_for_metrics = re.search(r"<body\b[^>]*>(.*)</body>", text, re.S | re.I)
    vis_chars = fragment_metrics(body_for_metrics[1])[0] if body_for_metrics else 0
    read_mins = max(1, round(vis_chars / 480))
    intro = (f'<section class="reading-intro" id="{intro_id}" tabindex="-1" aria-label="文章信息">'
             f'<p class="reading-path"><a href="{ctx.rel(path, "/blog/")}">博客与笔记</a> / '
             f'<a href="{ctx.rel(path, "/blog/")}?topic={esc(entry["topic"])}">{esc(topic)}</a></p>'
             f'{intro_title}<p>{esc(entry["summary"])}</p>'
             f'<p class="reading-meta">{esc(topic)} · {esc(form)} · 正文约 {read_mins} 分钟 · '
             f'{esc(entry["updated"] or "更新时间待确认")} · {review}</p>')
    if entry.get("prerequisites"):
        intro += '<div class="reading-prerequisites"><strong>先修与按需复习</strong><ul>' + "".join(
            f'<li><a href="{esc(reading_target(ctx.by_id[p["entry"]], p.get("anchor", "")))}">'
            f'{esc(ctx.by_id[p["entry"]]["title"])}</a>：{esc(p["reason"])}</li>'
            for p in entry["prerequisites"]) + "</ul></div>"
    owner = [o for o in ctx.site.get("concept_owners", []) if o["entry"] == entry["id"]]
    if owner:
        intro += '<p class="reading-owner">本页主讲：' + "、".join(esc(o["label"]) for o in owner) + "</p>"
    project_review = next((p for p in ctx.site.get("project_reviews", [])
                           if p.get("entry") == entry["id"]), None)
    if project_review:
        jumps = "".join(
            f'<a href="#{esc(q["anchor"])}">{esc(q["label"])}</a>'
            for q in project_review.get("quick_links", [])
        )
        full_entry = ctx.by_id.get(project_review.get("full_entry", ""))
        full_html = (f'<a class="reading-project-full" href="{esc(ctx.rel(path, full_entry["url"]))}">完整技术报告 →</a>'
                     if full_entry else "")
        matrix_html = f'<a href="{esc(ctx.rel(path, "/my-work/"))}">四项目横向矩阵</a>'
        intro += (
            '<div class="reading-project-nav" role="navigation" aria-label="项目快速复习导航">'
            f'<p class="reading-project-pipeline"><strong>主线速览：</strong>{esc(project_review["pipeline"])}</p>'
            f'<div class="reading-project-pills"><span>快速跳读：</span>{jumps}{full_html}{matrix_html}</div>'
            '</div>'
        )
    if entry.get("reading_role") == "reference":
        intro += f'<p>作为推导、代码或复习参考，可从<a href="{ctx.rel(path, "/blog/")}#learning-paths">完整学习主线</a>按需返回。</p>'
    if entry["id"] == "rl-interview-guide-legacy":
        current = ctx.rel(path, ctx.by_id["rl-interview-guide"]["url"])
        original = ctx.rel(path, ctx.by_id["rl-interview-guide-legacy"]["url"])
        intro += (f'<p class="reading-original"><strong>原有详细 RL 博客</strong>：'
                  f'<a href="{current}">现行复习索引</a> · '
                  f'<a href="{original}">原学术站完整历史版</a>。</p>')
    chapters = sorted((e for e in ctx.entries if e["series"] == (entry["series"] or entry["id"])
                       and e["status"] == "published"), key=lambda e: e["order"])
    end = ""
    if entry["status"] == "archived":
        intro += '<p class="reading-warning">此页为历史版本，保留供查证。请阅读' \
                 f'<a href="{ctx.rel(path, ctx.by_id["rl-interview-guide"]["url"])}">现行 RL 手册</a>。</p>'
    if chapters:
        parent = ctx.by_id[entry["series"]] if entry["series"] else entry
        series_link = ctx.rel(path, parent["url"])
        if entry["kind"] == "chapter":
            position = next(i for i, e in enumerate(chapters) if e["id"] == entry["id"])
            links = [f'<a href="{series_link}">系列目录</a>']
            if position:
                prev = chapters[position - 1]
                links.insert(0, f'<a rel="prev" href="{ctx.rel(path, prev["url"])}">← {esc(prev["title"])}</a>')
            if position + 1 < len(chapters):
                nxt = chapters[position + 1]
                links.append(f'<a rel="next" href="{ctx.rel(path, nxt["url"])}">{esc(nxt["title"])} →</a>')
                if entry.get("chapter_group", "main") != nxt.get("chapter_group", "main"):
                    end += f'<p class="reading-transition">下一页进入{GROUPS[nxt.get("chapter_group", "main")]}。主线已读完时，可回到系列目录按需选择。</p>'
            end += f'<nav class="reading-series" aria-label="章节导航">{"".join(links)}</nav>'
            intro += f'<p>系列位置：{position + 1} / {len(chapters)} · <a href="{series_link}">查看系列目录</a></p>'
    # Existing TOCs are reused. Only add a compact directory when there is none.
    has_toc = bool(re.search(r'<(?:nav|aside|div)[^>]*(?:class|id)=["\'][^"\']*(?:toc|sidebar)', text))
    body_match = re.search(r'(<body\b[^>]*>)(.*)(</body>)', text, re.S | re.I)
    if not body_match:
        raise ValueError(f"{entry['id']}: missing complete HTML body")
    body = body_match[2]
    if entry.get("status") == "archived":
        # Accessibility belongs to the public wrapper; keep the frozen source bytes.
        body = body.replace('<div class="container">', '<div class="container" role="main">', 1)
        body = body.replace("<header>", '<header role="group" aria-label="手册标题">')
        body = body.replace("<footer>", '<footer role="group" aria-label="推荐学习资源">')
        body = body.replace('<nav class="sidebar-outline" id="sidebarOutline">',
                            '<nav class="sidebar-outline" id="sidebarOutline" aria-label="手册大纲">')
        body = body.replace('<nav class="toc">', '<nav class="toc" aria-label="本页目录">')
        body = body.replace('color:#94a3b8;', 'color:#526077;')
        body = re.sub(r"<th>\s*</th>", "<th>比较项</th>", body)
        body = re.sub(r"<th>(<strong>\$.*?</strong>)</th>",
                      r"<th>公式：<br>\1</th>", body)
        outline = []
        def archive_heading(match):
            original = int(match[1])
            while outline and outline[-1][0] >= original:
                outline.pop()
            level = min(original, outline[-1][1] + 1) if outline else original
            outline.append((original, level))
            attrs = match[2]
            if original != level:
                attrs += f' aria-level="{level}"'
            return f"<h{original}{attrs}>"
        body = re.sub(r"<h([1-6])([^>]*)>", archive_heading, body)
    if entry["kind"] in {"chapter", "series"}:
        # Legacy chapter bars/footers are presentation copies. Replace them from
        # the same order used by the shared directory; source research stays intact.
        compact = '<nav class="reading-chapter-bar" aria-label="系列章节"><a href="' + series_link + '">系列目录</a>' + "".join(
            f'<a href="{ctx.rel(path, e["url"])}"'
            f'{" aria-current=page" if e["id"] == entry["id"] else ""}>'
            f'{e["order"]:02}</a>' for e in chapters) + "</nav>"
        if entry["kind"] == "chapter":
            body = re.sub(r'<nav\b[^>]*class=["\']nav-bar["\'][^>]*>.*?</nav>', compact, body, flags=re.S)
            body = re.sub(r'<div\b[^>]*class=["\']page-nav["\'][^>]*>.*?</div>', "", body, flags=re.S)
        def link_label(match):
            attrs, inner = match[1], match[2]
            href = re.search(r'href=["\']([^"\']+)', attrs)
            if not href:
                return match[0]
            url = urlsplit(urljoin("https://notes.local" + path, href[1]))
            if url.netloc != "notes.local":
                return match[0]
            target = next((e for e in ctx.entries if e["kind"] == "chapter"
                           and route_path(e["url"]) == route_path(url.path)), None)
            if not target:
                return match[0]
            if re.fullmatch(r"\d{2}", inner):
                inner = f'{target["order"]:02}'
            else:
                inner = re.sub(r"^(第?)\d{2}(?=\s|章|[ ·])",
                               lambda m: m[1] + f'{target["order"]:02}', inner)
            return "<a" + attrs + ">" + inner + "</a>"
        fragments = re.split(r'(<!-- READING:HISTORY:START -->.*?<!-- READING:HISTORY:END -->)', body, flags=re.S)
        body = "".join(f if f.startswith("<!-- READING:HISTORY:START -->") else
                       re.sub(r"<a([^>]*)>(.*?)</a>", link_label, f, flags=re.S) for f in fragments)
        if entry["id"] == "llm-research-map-2026":
            body = body.replace("第03章保留CED", "第04章保留CED")
        if entry["id"] == "agent-data-benchmarks":
            body = body.replace("前两章共用本页52项引用", "任务合成与Benchmark两章共用本页52项引用")
    if chapters and entry["kind"] == "series":
        directory = chapter_directory(ctx, entry, chapters)
        if "<!-- READING:CHAPTERS -->" in body:
            body = body.replace("<!-- READING:CHAPTERS -->", directory, 1)
        else:
            intro += directory
    # A visible native fallback keeps the original mobile directory reachable
    # when its toggle script cannot run.
    body = re.sub(r'(<button\b[^>]*class=["\']menu-btn["\'][^>]*>.*?</button>)',
                  r'\1<noscript><style>.reading-content .menu-btn{display:none!important}'
                  r'.reading-content .menu-btn ~ .sidebar{display:block!important}</style></noscript>',
                  body, flags=re.S)
    if re.search(r'\bid=["\']math-loading["\']', body):
        body = '<noscript><style>.reading-content #math-loading{display:none}</style>' \
               '<p>当前未启用 JavaScript，公式以 TeX 原文显示，目录与正文仍可阅读。</p></noscript>' + body
    def source_links(match):
        inner = re.sub(r'\b(\d{4}\.\d{4,5}(?:v\d+)?)\b',
                       lambda m: f'<a href="https://arxiv.org/abs/{m[1]}">{m[1]}</a>',
                       match[2])
        return match[1] + inner + match[3]
    body = re.sub(r'(<span\b[^>]*class=["\'][^"\']*\barxiv\b[^"\']*["\'][^>]*>)(.*?)(</span>)',
                  source_links, body, flags=re.S)
    links = []
    ids = set(re.findall(r'\bid=["\']([^"\']+)', body))
    audit_path = ctx.root / "docs/organization-audit-20261114.json"
    if not hasattr(ctx, "organization_headings"):
        ctx.organization_headings = json.loads(audit_path.read_text())["pages"] if audit_path.is_file() else []
    old = next((p for p in ctx.organization_headings if p["id"] == entry["id"]), {})
    legacy = {}
    for item in old.get("generated_headings", []):
        legacy.setdefault(item["label"], []).append(item["anchor"])
    reserved = {item["anchor"] for item in old.get("generated_headings", [])}
    dlm_heading = re.search(r'<h2[^>]*class="section-title"[^>]*>.*?<span class="num">(\d+)</span>', body, re.S)
    dlm_original_number = int(dlm_heading[1]) if dlm_heading else None
    def display_label(label):
        if entry.get("series") != "dlm-survey" or dlm_original_number is None:
            return label
        label = re.sub(r"^" + str(dlm_original_number) + r"(?=\.\d+)",
                       str(entry["order"]), label)
        return re.sub(r"^" + f"{dlm_original_number:02}" + r"(?=\s)",
                      f'{entry["order"]:02}', label)
    def decorate_headings(fragment, historical=False):
        def heading(match):
            level, attrs, inner = match[1], match[2], match[3]
            found = re.search(r'\bid=["\']([^"\']+)', attrs)
            label = re.sub(r'<[^>]+>', '', inner).strip()
            prior = legacy.get(label, [])
            compatible = prior.pop(0) if prior else None
            identifier = found[1] if found else compatible or "reading-topic-" + str(len(ids) + 1)
            while not found and not compatible and (identifier in ids or identifier in reserved):
                identifier += "-new"
            ids.add(identifier)
            if not historical:
                links.append(f'<li><a href="#{esc(identifier)}">{display_label(label)}</a></li>')
            alias = f'<span id="{compatible}" class="reading-anchor"></span>' if compatible and compatible != identifier and compatible not in ids else ""
            if alias:
                ids.add(compatible)
            return (match[0].replace(">", ">" + alias, 1) if found else
                    f'<h{level}{attrs} id="{identifier}">{inner}</h{level}>')
        return re.sub(r'<h([23])([^>]*)>(.*?)</h\1>', heading, fragment, flags=re.S | re.I)
    fragments = re.split(r'(<!-- READING:HISTORY:START -->.*?<!-- READING:HISTORY:END -->)', body, flags=re.S)
    body = "".join(decorate_headings(f, f.startswith("<!-- READING:HISTORY:START -->")) for f in fragments)
    # Approved rewrites retain old public locations without rendering the old
    # course again. Explicit revision links give semantic destinations.
    if entry.get("reading_revision") == "learning-20261115":
        present = set(re.findall(r'\bid=["\']([^"\']+)', body))
        body += "".join(f'<span class="reading-anchor" id="{esc(anchor)}"></span>'
                        for anchor in sorted(set(old.get("public_anchors", [])) - present)
                        if anchor not in {"site-main", intro_id})
    if entry["kind"] == "chapter":
        text = re.sub(r"<title>.*?</title>", f'<title>{esc(entry["title"])}</title>', text, count=1, flags=re.S)
        if entry["series"] == "dlm-survey":
            root_heading = re.search(r'(<h2[^>]*class="section-title"[^>]*>.*?<span class="num">)(\d+)(</span>)', body, re.S)
            if root_heading:
                original_number = int(root_heading[2])
                body = body[:root_heading.start(2)] + f'{entry["order"]:02}' + body[root_heading.end(2):]
                body = re.sub(r'(<h3[^>]*>)' + str(original_number) + r'(\.\d+)',
                              lambda m: m[1] + str(entry["order"]) + m[2], body)
        body = re.sub(r'(<p[^>]*class="eyebrow"[^>]*>[^<]*Chapter\s*)\d+',
                      lambda m: m[1] + f'{entry["order"]:02}', body, count=1)
    history_ids = set()
    for fragment in re.findall(r'<!-- READING:HISTORY:START -->(.*?)<!-- READING:HISTORY:END -->', body, flags=re.S):
        history_ids.update(re.findall(r'\bid=["\']([^"\']+)', fragment))
    def current_toc(match):
        text = match[0]
        return re.sub(r'<li\b[^>]*>\s*<a\b[^>]*href=["\']#([^"\']+)["\'][^>]*>.*?</a>\s*</li>',
                      lambda m: "" if m[1] in history_ids else m[0], text, flags=re.S)
    body = re.sub(r'<(aside|nav|div)\b[^>]*(?:class|id)=["\'][^"\']*(?:toc|sidebar)[^"\']*["\'][^>]*>.*?</\1>',
                  current_toc, body, flags=re.S)
    if not has_toc and links and entry["kind"] != "series":
        intro += '<details class="reading-toc"><summary>本文目录</summary><ol>' + "".join(links) + "</ol></details>"
    intro += "</section>"
    # Tables scroll in their own containers. Inline diagrams retain aspect ratio.
    body = re.sub(r'(<table\b.*?</table>)', r'<div class="reading-table">\1</div>', body, flags=re.S | re.I)
    related = []
    candidates = [ctx.by_id[i] for i in entry.get("related", [])]
    candidates += sorted((e for e in ctx.entries if e["id"] != entry["id"]
                           and e["status"] == "published" and e["kind"] != "chapter"
                           and (e["topic"] == entry["topic"] or set(e["tags"]) & set(entry["tags"]))),
                          key=lambda e: e["id"])
    seen = set()
    for row in candidates:
        if row["id"] in seen or row["status"] == "draft":
            continue
        seen.add(row["id"])
        target = row["url"] if row["origin"] == "external" else reading_target(row)
        related.append(f'<li><a href="{esc(target)}">{esc(row["title"])}</a></li>')
        if len(related) == 4:
            break
    end += '<aside class="reading-related" aria-label="关联阅读"><h2>关联阅读</h2><ul>' + "".join(related) + "</ul></aside>"
    # Insert after legacy heading decoration to preserve existing generated anchors.
    body = project_learning(ctx, entry) + body
    if entry["status"] == "published":
        body = split_long_prose(body)
    body = ctx.navigation(path) + intro + '<div class="reading-content">' + body + "</div>" + end + ctx.footer(path)
    # Title changes can shift offsets; locate the body again before splicing.
    body_match = re.search(r'(<body\b[^>]*>)(.*)(</body>)', text, re.S | re.I)
    text = text[:body_match.start(2)] + body + text[body_match.end(2):]
    text = text.replace("</head>", f'<link rel="stylesheet" href="{ctx.asset(path, "/assets/site/site.css")}">\n'
                        f'<link rel="stylesheet" href="{ctx.asset(path, "/assets/site/reading.css")}">\n'
                        f'<script defer src="{ctx.asset(path, "/assets/site/reading.js")}"></script>\n'
                        f'<script defer src="{ctx.asset(path, "/assets/site/scroll-region.js")}"></script>\n</head>', 1)
    return text
