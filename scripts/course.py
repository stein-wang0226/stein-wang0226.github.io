"""Assemble explicitly marked teaching fragments; preserve original HTML text."""
from collections import defaultdict
import html
from html.parser import HTMLParser
import json
import re
from urllib.parse import unquote, urljoin, urlsplit

from render import rel, route_path

START = "<!-- READING:FRAGMENT:START -->"
END = "<!-- READING:FRAGMENT:END -->"
CHAPTER_GROUPS = {
    "main": "主线",
    "extension": "研究扩展",
    "prerequisite": "按需先修",
    "reference": "行业参考",
}


def focus_pairs(child):
    raw = child.get("toc_focus") or []
    return [(item["anchor"], item["label"]) if isinstance(item, dict) else tuple(item)
            for item in raw]


def fragment_metrics(raw_html):
    """Estimate visible/folded character counts, tables and foldables without mutating DOM."""
    cleaned = re.sub(r"<(?:script|style|svg)\b[^>]*>.*?</(?:script|style|svg)>", "", raw_html, flags=re.S | re.I)
    tables = len(re.findall(r"<table\b", cleaned, re.I))
    foldables = len(re.findall(r"<details\b(?![^>]*data-reading-history)", cleaned, re.I))
    # Approximate folded characters inside non-open details blocks.
    folded_chunks = re.findall(r"<details\b(?![^>]*\bopen\b)[^>]*>(.*?)</details>", cleaned, flags=re.S | re.I)
    folded_chars = sum(len(re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", chunk))) for chunk in folded_chunks)
    total_chars = len(re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", cleaned)))
    visible_chars = max(0, total_chars - folded_chars)
    return visible_chars, folded_chars, foldables, tables


def parent_of(entry, by_id):
    parent = by_id.get(entry.get("series"))
    return parent if parent and parent.get("reading_mode") == "longform" else None


def chapters_of(parent, entries):
    return sorted((e for e in entries if e.get("series") == parent["id"]
                   and e["status"] == "published"), key=lambda e: e["order"])


def short_title(entry):
    return html.escape(re.sub(r"^\d+\s*·\s*", "", entry["title"]))


def fragment(root, entry):
    text = (root / entry["source"]).read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError(f"course: {entry['id']} requires one explicitly marked fragment")
    result = text.split(START, 1)[1].split(END, 1)[0]
    result = teaching_diagrams(root, result)
    if re.search(r"<(?:html|head|body|script)\b", result, re.I):
        raise ValueError(f"course: {entry['id']} fragment contains a document shell or script")
    return result


def teaching_diagrams(root, text):
    """Reuse six archived teaching SVGs with explicit, current annotations."""
    marker = r"<!-- READING:RL-DIAGRAM:(\d) -->"
    if not re.search(marker, text):
        return text
    path = root / "assets/archive/blog-before-learning-rework-20261115/posts/rl-interview-guide/index.html.txt"
    diagrams = re.findall(r"<svg\b.*?</svg>", path.read_text(encoding="utf-8"), re.S)
    if len(diagrams) != 6:
        raise ValueError("course: expected six intact RL teaching diagrams")
    notes = {
        1: "价值分解：这里的平均按当前策略的动作分布计算；优势为正表示优于该状态的策略平均。",
        2: "本图取 γ=1。一般折扣目标还需外层 γᵗ；删掉过去奖励不改期望，但不保证每个任务上方差都下降。",
        3: "一步 Actor-Critic 示例取 γ=1，真实 terminal 的下一状态 value 为0。δ是含 bootstrap 误差的优势估计。",
        4: "图示只描述固定优势时的 clipped 策略项；其他样本、共享参数和 KL 项仍可能改变该动作概率。",
        5: "更新 epochs 由具体配方决定，mini-batch 数不等于 epochs。重新采样与有限复用需共同控制策略偏移。",
        6: "反馈来源与优化算法是两条分类轴。显式奖励模型并非所有偏好优化流程的必需组件。",
    }
    replacements = {
        1: [("所有动作的平均水平", "按策略加权的平均水平"), ("→ 好动作", "→ 优于策略平均"),
            ("→ 坏动作", "→ 低于策略平均")],
        2: [("⚠ ∇P 无法直接算", "用对数导数改写采样估计"),
            ("→ 方差更小", "→ 去除无关的过去奖励")],
        3: [("两个网络在循环中互相促进：Critic 评分更准 → Actor 策略更好 → 数据质量更高",
             "Actor 更新策略；Critic 拟合回报，两条目标分别检查收敛与误差")],
        5: [("K = 3~10，同一批数据反复用 ← PPO 的效率优势（对比 REINFORCE 用一次就扔）",
             "K 按配方设定；保存 old log-prob，监控偏移、KL 与 clip fraction"),
            ("新策略的数据分布已变化，旧数据不再有效 → 必须重新采集",
             "有限复用后重新采样；长期回放需要另外的目标与偏移处理")],
        6: [("reward 从人类偏好学习（需 RM）", "人类偏好：训练 RM 或直接偏好优化"),
            ("reward 来自可验证规则（不需 RM）", "可验证结果：规则或独立 verifier"),
            ("当前主流", "可验证任务"),
            ("三者的差异在于 reward 来源", "三者主要区分反馈来源")],
    }
    def replace(match):
        number = int(match[1])
        if number not in notes:
            raise ValueError("course: unknown RL diagram")
        svg = diagrams[number - 1]
        for before, after in replacements.get(number, []):
            svg = svg.replace(before, after)
        # Figure-local names avoid collisions in the assembled topic.
        ids = re.findall(r'\bid=["\']([^"\']+)', svg)
        for identifier in sorted(ids, key=len, reverse=True):
            svg = re.sub(r'(?<=id=")' + re.escape(identifier) + r'(?=")',
                         f"rl-diagram-{number}-{identifier}", svg)
            svg = svg.replace(f"#{identifier})", f"#rl-diagram-{number}-{identifier})")
        # Keep small labels readable at the original aspect ratio. Each width
        # gives the smallest archived label at least 12 CSS px; never edit SVGs.
        widths = {1: 780, 2: 800, 3: 1200, 4: 960, 5: 960, 6: 960}
        labels = {1: "价值分解", 2: "策略梯度推导", 3: "Actor-Critic 训练",
                  4: "PPO 裁剪", 5: "PPO 更新循环", 6: "反馈来源分类"}
        return (f'<figure class="teaching-diagram" data-rl-diagram="{number}">'
                f'<div class="reading-inline-plot" data-reading-inline-zoom '
                f'style="--reading-inline-width:{widths[number]}px" tabindex="0" role="group" '
                f'aria-label="{labels[number]}图，窄屏可滚动查看">{svg}</div>'
                f'<figcaption>{notes[number]}</figcaption></figure>')
    return re.sub(marker, replace, text)


def baseline(root, identifier):
    path = root / "docs/organization-audit-20261114.json"
    if not path.is_file():
        return {}
    return next((p for p in json.loads(path.read_text())["pages"]
                 if p["id"] == identifier), {})


class Fragment(HTMLParser):
    """Edit only attribute/heading spans, without serializing scientific DOM."""
    def __init__(self, text, entry, root):
        super().__init__(convert_charrefs=False)
        self.text, self.entry = text, entry
        self.offsets = [0]
        for match in re.finditer("\n", text):
            self.offsets.append(match.end())
        self.ids, self.tags, self.headings, self.stack = set(), [], [], []
        self.old = baseline(root, entry["id"])
        self.legacy = defaultdict(list)
        for item in self.old.get("generated_headings", []):
            self.legacy[item["label"]].append(item["anchor"])
        self.feed(text)
        number = 0
        for item in self.headings:
            if item["id"]:
                continue
            label = re.sub(r"<[^>]+>", "", text[item["inner"]:item["end"]]).strip()
            prior = self.legacy[label]
            identifier = prior.pop(0) if prior else None
            if not identifier:
                number += 1
                identifier = f"course-heading-{number}"
                while identifier in self.ids:
                    number += 1
                    identifier = f"course-heading-{number}"
            item["id"] = identifier
            self.ids.add(identifier)
        # Includes previously generated reading directory anchors.
        self.aliases = sorted(set(self.old.get("public_anchors", [])) - self.ids)
        self.all_ids = self.ids | set(self.aliases)

    def source_offset(self):
        line, column = self.getpos()
        return self.offsets[line - 1] + column

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            if attrs["id"] in self.ids:
                raise ValueError(f"course: {self.entry['id']} duplicate #{attrs['id']}")
            self.ids.add(attrs["id"])
        start = self.source_offset()
        item = {"tag": tag, "start": start, "raw": self.get_starttag_text(),
                "attrs": attrs, "id": attrs.get("id")}
        self.tags.append(item)
        if tag in {"h2", "h3", "h4", "h5"}:
            item["inner"] = start + len(item["raw"])
            self.stack.append(item)

    handle_startendtag = handle_starttag

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1]["tag"] == tag:
            item = self.stack.pop()
            item["end"] = self.source_offset()
            self.headings.append(item)


def public_target(entry, anchor, by_id):
    # Bookmarks into a former assembled topic keep their chapter namespace.
    for child in by_id.values():
        if child.get("relocated_from") == entry["id"] and (
                anchor == child["id"] or anchor.startswith(child["id"] + "--")):
            suffix = anchor[len(child["id"]):].removeprefix("--")
            return public_target(child, suffix, by_id)
    parent = parent_of(entry, by_id)
    if parent:
        return parent["url"], entry["id"] + ("--" + anchor if anchor else "")
    return entry["url"], anchor


def relocated_directory(ctx, entry, text):
    """Render old chapter bookmarks from catalog history, without duplicate prose."""
    marker = "<!-- READING:RELOCATED -->"
    if marker not in text:
        return text
    children = [e for e in ctx.entries if e.get("relocated_from") == entry["id"]]
    mapping, rows, aliases = {}, [], []
    for child in children:
        doc = Fragment(fragment(ctx.root, child), child, ctx.root)
        parent = parent_of(child, ctx.by_id)
        route, anchor = public_target(child, "", ctx.by_id)
        href = ctx.rel(entry["url"], route) + "#" + anchor
        mapping[child["id"]] = href
        rows.append(f'<li id="{child["id"]}"><a href="{href}">'
                    f'{html.escape(parent["title"])} → {short_title(child)}</a></li>')
        for old in sorted(doc.all_ids):
            key = child["id"] + "--" + old
            mapping[key] = href + "--" + old
            aliases.append(f'<span class="reading-anchor" id="{html.escape(key, quote=True)}"></span>')
    directory = ('<section id="relocated-topics"><h2 id="reading-topic-336">原章节与现有学习主题的对应关系</h2>'
                 '<p>各节正文已在对应主题连续展开。旧书签会直接定位；也可使用以下链接。</p>'
                 '<ul>' + "".join(rows) + '</ul>' + "".join(aliases) + '</section>')
    script = ('<script>(()=>{const routes=' + json.dumps(mapping, ensure_ascii=False) +
              ';const move=()=>{let key="";try{key=decodeURIComponent(location.hash.slice(1))}catch{}'
              'if(!routes[key])return;const target=new URL(routes[key],location.href);'
              'target.search=location.search;location.replace(target.href)};'
              'addEventListener("hashchange",move);move()})();</script>')
    return text.replace(marker, directory).replace("</body>", script + "</body>")


def rewrite_link(value, entry, output_url, by_id, site_url=""):
    url = urlsplit(urljoin("https://notes.local" + entry["url"], value))
    if url.scheme not in {"http", "https"}:
        return value
    if url.netloc not in {"notes.local", urlsplit(site_url).netloc}:
        return value
    target = next((e for e in by_id.values() if e["origin"] == "local"
                   and route_path(e["url"]) == route_path(url.path)), None)
    path, anchor = (public_target(target, unquote(url.fragment), by_id) if target
                    else (url.path, unquote(url.fragment)))
    return rel(output_url, path + ("?" + url.query if url.query else "") +
               ("#" + anchor if anchor else ""))


def render_fragment(root, entry, output_url, by_id, site_url=""):
    doc = Fragment(fragment(root, entry), entry, root)
    prefix = entry["id"] + "--"
    edits = []
    for item in doc.tags:
        raw = item["raw"]
        def attribute(match):
            key, quote, value = match[1], match[2], html.unescape(match[3])
            if key == "id":
                value = prefix + value
            elif key in {"href", "xlink:href"} and value.startswith("#") and value[1:] in doc.all_ids:
                value = "#" + prefix + value[1:]
            elif key in {"href", "src", "poster", "data"}:
                value = rewrite_link(value, entry, output_url, by_id, site_url)
            elif key in {"for", "aria-labelledby", "aria-describedby", "aria-controls", "headers"}:
                value = " ".join(prefix + v if v in doc.all_ids else v for v in value.split())
            value = re.sub(r"url\(#([^)]+)\)",
                           lambda m: "url(#" + prefix + m[1] + ")" if m[1] in doc.all_ids else m[0],
                           value)
            return f'{key}={quote}{html.escape(value, quote=True)}{quote}'
        raw = re.sub(r'([\w:-]+)=(["\'])(.*?)\2', attribute, raw, flags=re.S)
        if (item["tag"] == "object" and "research-chart" in (item["attrs"].get("class") or "")
                and "tabindex" not in item["attrs"]):
            # Static SVG charts are not interactive. Chrome does not scroll an <object> into view
            # when it receives sequential focus, so a tab stop there is invisible on narrow screens.
            raw = re.sub(r"(/?>)$", r' tabindex="-1"\1', raw)
        if item in doc.headings:
            level = int(item["tag"][1])
            raw = re.sub(r"^<h[2-5]", f"<h{level + 1}", raw)
            if not item["attrs"].get("id"):
                raw = raw[:-1] + f' id="{prefix}{html.escape(item["id"], quote=True)}">'
            edits.append((item["end"], item["end"] + len(item["tag"]) + 3, f"</h{level + 1}>"))
        edits.append((item["start"], item["start"] + len(item["raw"]), raw))
    body = doc.text
    for start, end, value in sorted(edits, reverse=True):
        body = body[:start] + value + body[end:]
    aliases = "".join(f'<span class="reading-anchor" id="{prefix}{html.escape(i, quote=True)}"></span>'
                      for i in doc.aliases)
    title = short_title(entry)
    visible_chars, folded_chars, foldables, tables = fragment_metrics(body)
    group_key = entry.get("chapter_group", "main")
    group_label = CHAPTER_GROUPS.get(group_key, "主线")
    is_extension = group_key in {"prerequisite", "extension", "reference"}
    est_chars = (visible_chars + folded_chars) if is_extension else visible_chars
    read_mins = max(1, round(est_chars / 480))
    meta_bits = [f'<span class="chapter-badge chapter-badge-{html.escape(group_key, quote=True)}">{group_label}</span>',
                 f'<span>{"展开后" if is_extension else "正文"}约 {read_mins} 分钟</span>']
    if tables:
        meta_bits.append(f'<span>{tables} 张表</span>')
    if foldables:
        meta_bits.append(f'<span>{foldables} 处可展开扩展</span>')
        meta_bits.append(
            f'<button type="button" class="chapter-fold-btn" data-chapter-folds="false" '
            f'aria-pressed="false" hidden>展开本章 {foldables} 处扩展</button>'
        )
    summary_html = (f'<p class="chapter-summary">{html.escape(entry["summary"])}</p>'
                    if entry.get("summary") else "")
    focus = focus_pairs(entry)
    jumps_html = ""
    if focus:
        pills = "".join(
            f'<a href="#{entry["id"]}--{html.escape(anchor, quote=True)}">{html.escape(label)}</a>'
            for anchor, label in focus
        )
        jumps_html = f'<div class="chapter-jumps" aria-label="本章重点速达"><span>本章重点：</span>{pills}</div>'
    lead = (f'<div class="chapter-lead"><div class="chapter-lead-meta">{"".join(meta_bits)}</div>'
            f'{summary_html}{jumps_html}</div>')
    content = aliases + body
    if is_extension:
        tbl_note = f" · {tables} 张表" if tables else ""
        content = (f'<details class="course-extension">'
                   f'<summary>展开本章完整内容（{group_label} · 约 {read_mins} 分钟{tbl_note}）</summary>'
                   + content + "</details>")
    return (f'<section class="course-chapter" id="{entry["id"]}" tabindex="-1">'
            f'<h2>{entry["order"]}. {title}</h2>{lead}{content}</section>')


def anchors(root, entry, entries):
    source_path = root / entry["source"]
    raw = source_path.read_text(encoding="utf-8")
    if source_path.suffix == ".md":
        from render import load_md, md
        _, md_body = load_md(source_path)
        raw += "\n" + md(md_body)
    found = set(re.findall(r'\bid=["\']([^"\']+)', raw))
    if entry.get("reading_mode") == "longform":
        found.update(baseline(root, entry["id"]).get("public_anchors", []))
        for child in chapters_of(entry, entries):
            doc = Fragment(fragment(root, child), child, root)
            found.add(child["id"])
            found.update(child["id"] + "--" + i for i in doc.all_ids)
        found.add("course-toc")
    return found


def directory_lists(entry, children, chapter_links):
    labels = entry.get("toc_groups") or {}
    if not labels:
        return "<ol>" + "".join(map(chapter_links, children)) + "</ol>"
    groups = []
    for child in children:
        if not groups or child["id"] in labels:
            label = html.escape(labels.get(child["id"], "基础章节"))
            groups.append([f'<p class="course-group">{label}</p><ol start="{child["order"]}">'])
        groups[-1].append(chapter_links(child))
    return "".join("".join(group) + "</ol>" for group in groups)


def assemble(ctx, entry, text):
    if text.count("<!-- READING:COURSE -->") != 1:
        raise ValueError(f"course: {entry['id']} requires one course assembly marker")
    children = chapters_of(entry, ctx.entries)
    contents = "".join(render_fragment(ctx.root, e, entry["url"], ctx.by_id, ctx.site["url"])
                       for e in children)
    def chapter_links(child):
        doc = Fragment(fragment(ctx.root, child), child, ctx.root)
        focus = focus_pairs(child)
        if not focus:
            raise ValueError(f"course: {child['id']} requires curated directory links")
        for anchor, _ in focus:
            if anchor not in {h["id"] for h in doc.headings}:
                raise ValueError(f"course: {child['id']} missing focus heading #{anchor}")
        links = "".join(f'<li><a href="#{child["id"]}--{html.escape(anchor, quote=True)}">'
                        f'{html.escape(label)}</a></li>' for anchor, label in focus)
        return (f'<li data-chapter="{child["id"]}"><a href="#{child["id"]}">'
                f'{short_title(child)}</a><ul class="course-focus">{links}</ul></li>')
    tools = ('<div class="course-toc-tools" hidden data-toc-tools>'
             '<button type="button" class="course-tool-btn" data-toc-expand="false" aria-pressed="false">'
             '展开全部小节</button>'
             '<button type="button" class="course-tool-btn" data-course-folds="false" aria-pressed="false">'
             '展开全部推导</button></div>')
    directory = ('<details class="course-toc" id="course-toc" open>'
                 f'<summary><span>本页目录</span><span class="course-toc-progress" data-toc-progress>'
                 f'共 {len(children)} 章</span></summary>{tools}<nav aria-label="页内课程目录">' +
                 directory_lists(entry, children, chapter_links) + "</nav></details>")
    text = text.replace("<!-- READING:COURSE -->",
                        '<div class="course-layout">' + directory +
                        '<div class="course-body">' + contents + '</div></div>')
    for path in ("course.css",):
        text = text.replace("</head>", f'<link rel="stylesheet" href="{ctx.asset(entry["url"], "/assets/site/" + path)}"></head>', 1)
    text = text.replace("</head>", f'<script defer src="{ctx.asset(entry["url"], "/assets/site/course.js")}"></script></head>', 1)
    return text


def decorate_course(ctx, entry, text):
    """One introduction, one directory, and navigation between whole topics."""
    path = entry["url"]
    children = chapters_of(entry, ctx.entries)
    text = assemble(ctx, entry, text)
    match = re.search(r"(<body\b[^>]*>)(.*)(</body>)", text, re.S | re.I)
    if not match:
        raise ValueError(f"course: {entry['id']} missing complete body")
    body = match[2]
    present = set(re.findall(r'\bid=["\']([^"\']+)', body))
    aliases = "".join(f'<span class="reading-anchor" id="{html.escape(i, quote=True)}"></span>'
                      for i in baseline(ctx.root, entry["id"]).get("public_anchors", [])
                      if i not in present and i != "site-main")
    topic_label = next(t["label"] for t in ctx.site["topics"] if t["id"] == entry["topic"])
    form_label = next(t["label"] for t in ctx.site["types"] if t["id"] == entry["type"])
    main_cnt = sum(1 for c in children if c.get("chapter_group", "main") == "main")
    ext_cnt = len(children) - main_cnt
    chapter_desc = (f"{main_cnt} 章主线 + {ext_cnt} 章按需扩展" if ext_cnt
                    else f"{len(children)} 个连续章节")
    vis_total = 0
    for c in children:
        if c.get("chapter_group", "main") == "main":
            vis_total += fragment_metrics(fragment(ctx.root, c))[0]
    total_mins = max(1, round(vis_total / 480))
    intro = (f'<header class="reading-intro reading-course-intro" id="site-main" tabindex="-1">'
             f'<p class="reading-path"><a href="{ctx.rel(path, "/blog/")}">博客与笔记</a> / '
             f'<a href="{ctx.rel(path, "/blog/")}#learning-paths">完整学习主线</a> / '
             f'<a href="{ctx.rel(path, "/blog/")}?topic={html.escape(entry["topic"], quote=True)}">{html.escape(topic_label)}</a></p>'
             f'<h1>{html.escape(entry["title"])}</h1><p>{html.escape(entry["summary"])}</p>'
             f'<p class="reading-meta">{html.escape(topic_label)} · {html.escape(form_label)} · '
             f'{chapter_desc} · 主线正文约 {total_mins} 分钟 · {html.escape(entry["updated"] or "更新时间待确认")}</p></header>')
    main_route = ctx.site.get("learning_paths", [{}])[0].get("stages", [])
    ids = [n["entry"] for n in main_route]
    navigation = []
    if entry["id"] in ids:
        position = ids.index(entry["id"])
        for index, relationship, arrow in ((position - 1, "prev", "上一主题："),
                                            (position + 1, "next", "下一主题：")):
            if 0 <= index < len(ids):
                row = ctx.by_id[ids[index]]
                navigation.append(f'<a rel="{relationship}" href="{ctx.rel(path, row["url"])}">'
                                  f'{arrow}{html.escape(row["title"])}</a>')
    body = re.sub(r"(<table\b.*?</table>)", r'<div class="reading-table">\1</div>', body, flags=re.S | re.I)
    content = intro + '<div class="reading-content reading-course">' + aliases + body + '</div>'
    # Sources without a main landmark get one around the assembled introduction.
    if not re.search(r'<main\b', body, re.I):
        content = "<main>" + content + "</main>"
    text = (text[:match.start(2)] + ctx.navigation(path) + content +
            '<nav class="reading-series" aria-label="学习主题导航">' + "".join(navigation) +
            '</nav>' + ctx.footer(path) + text[match.end(2):])
    tags = "".join(f'<link rel="stylesheet" href="{ctx.asset(path, "/assets/site/" + name)}">'
                   for name in ("site.css", "reading.css"))
    tags += f'<script defer src="{ctx.asset(path, "/assets/site/reading.js")}"></script>'
    tags += f'<script defer src="{ctx.asset(path, "/assets/site/scroll-region.js")}"></script>'
    tags += '<style>.research-chart:focus-visible{outline:3px solid #0f766e;outline-offset:4px}</style>'
    tags += f'<link rel="canonical" href="{ctx.canonical(path)}">'
    return text.replace("</head>", tags + "</head>", 1)


def compatibility(ctx, entry):
    parent = parent_of(entry, ctx.by_id)
    if not parent:
        raise ValueError(f"course: {entry['id']} is not an assembled chapter")
    doc = Fragment(fragment(ctx.root, entry), entry, ctx.root)
    destination = ctx.rel(entry["url"], parent["url"])
    mapping = {i: entry["id"] + "--" + i for i in doc.all_ids}
    links = '<ul>' + "".join(
        f'<li id="{html.escape(i, quote=True)}"><a href="{destination}#{html.escape(mapping[i], quote=True)}">'
        f'{html.escape(i)}</a></li>' for i in sorted(mapping) if i != "site-main") + "</ul>"
    body = (f'<h1>{html.escape(entry["title"])}</h1><p>本节已合入连续阅读的主题页。</p>'
            f'<p><a href="{destination}#{entry["id"]}">阅读本节完整正文</a></p>'
            '<noscript><p>可使用下面的旧锚点直接进入对应正文位置。</p></noscript><details>'
            '<summary>旧目录位置</summary>' + links + '</details>')
    ctx.page(entry["url"], entry["title"], body)
    path = ctx.output / route_path(entry["url"])
    text = path.read_text()
    text = re.sub(r'<link rel="canonical"[^>]*>',
                  f'<link rel="canonical" href="{ctx.canonical(parent["url"])}#{entry["id"]}">'
                  '<meta name="robots" content="noindex">', text)
    text = text.replace("</body>", '<script>const target=new URL(' +
                        json.dumps(destination) + ',location.href);const anchors=' +
                        json.dumps(dict(sorted(mapping.items())), ensure_ascii=False) + ';target.search=location.search;'
                        'let old="";try{old=decodeURIComponent(location.hash.slice(1))}catch{}'
                        'target.hash=anchors[old]||' + json.dumps(entry["id"]) + ';'
                        'location.replace(target.href);</script></body>')
    path.write_text(text, encoding="utf-8")
