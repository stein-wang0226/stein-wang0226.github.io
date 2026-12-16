"""Catalog-driven home and blog views; no duplicate content records."""
import html
import json
import re
from datetime import date
from html.parser import HTMLParser
from string import Template

from render import load_md, md, publication_date
from course import parent_of, chapters_of, public_target


def esc(value):
    return html.escape(str(value), quote=True)


def ordered(entries):
    return sorted(entries, key=lambda e: (not bool(e["updated"]),
                                         -date.fromisoformat(e["updated"]).toordinal() if e["updated"] else 0,
                                         e["title"], e["id"]))


class Headings(HTMLParser):
    def __init__(self):
        super().__init__()
        self.level, self.text, self.items = None, [], []
        self.history = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "details" and (self.history or "data-reading-history" in attrs):
            self.history += 1
        if self.history:
            return
        if tag in {"h2", "h3"}:
            self.level, self.text = tag, []

    def handle_data(self, data):
        if self.level:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "details" and self.history:
            self.history -= 1
            return
        if tag == self.level:
            self.items.append(" ".join("".join(self.text).split()))
            self.level = None


def source_headings(path):
    headings = Headings()
    if path.suffix == ".md":
        _, body = load_md(path)
        headings.feed(md(body))
    else:
        headings.feed(path.read_text(encoding="utf-8"))
    return headings.items


def public_entries(ctx):
    result = []
    for entry in ctx.entries:
        if entry["status"] == "draft":
            continue
        if parent_of(entry, ctx.by_id):
            continue
        row = {key: entry[key] for key in (
            "id", "kind", "title", "summary", "url", "topic", "type", "tags",
            "origin", "status", "updated", "series", "order", "reading_role", "chapter_group"
        )}
        row["headings"] = (source_headings(ctx.root / entry["source"])
                           if entry["origin"] == "local" else [])
        row["reading_mode"] = entry.get("reading_mode")
        row["secondary_topics"] = entry.get("secondary_topics", [])
        row["sections"] = []
        if entry.get("reading_mode") == "longform":
            for child in chapters_of(entry, ctx.entries):
                child_headings = source_headings(ctx.root / child["source"])
                row["headings"].extend(child_headings)
                row["sections"].append({
                    "id": child["id"], "title": child["title"],
                    "topic": child["topic"], "type": child["type"],
                    "secondary_topics": child.get("secondary_topics", []),
                    "url": entry["url"] + "#" + child["id"],
                    "search": " ".join([child["title"], child["summary"], *child["tags"],
                                        *child_headings]).casefold()})
        row["search"] = " ".join([row["title"], row["summary"], *row["tags"],
                                  *row["headings"], *(s["search"] for s in row["sections"])]).casefold()
        result.append(row)
    return result


def route_stages(ctx, route, compact=False):
    items = []
    for node in route["stages"]:
        entry = ctx.by_id[node["entry"]]
        target, anchor = public_target(entry, node.get("anchor", ""), ctx.by_id)
        url = ctx.rel("/blog/", target) + ("#" + anchor if anchor else "")
        text = f'<a href="{esc(url)}">{esc(node.get("label", entry["title"]))}</a>'
        if node.get("question") and not compact:
            text += f'<p>{esc(node["question"])}</p><small>阅读产物：{esc(node["output"])}</small>'
        if entry.get("prerequisites") and node.get("question") and not compact:
            prerequisites = []
            for item in entry["prerequisites"]:
                prior = ctx.by_id[item["entry"]]
                target, anchor = public_target(prior, item.get("anchor", ""), ctx.by_id)
                href = ctx.rel("/blog/", target) + ("#" + anchor if anchor else "")
                prerequisites.append(f'<a href="{esc(href)}">{esc(prior["title"])}</a>')
            text += '<small>按需先修：' + "、".join(prerequisites) + "</small>"
        items.append("<li>" + text + "</li>")
    style = "route-overview" if compact else "route-stages"
    return f'<ol class="{style}">' + "".join(items) + "</ol>"


def project_review_section(ctx, path="/blog/"):
    reviews = ctx.site.get("project_reviews", [])
    if not reviews:
        return ""
    cards = []
    for item in reviews:
        entry = ctx.by_id[item["entry"]]
        entry_url = ctx.rel(path, entry["url"])
        full = ctx.by_id.get(item.get("full_entry", ""))
        full_link = (f'<a class="project-full-link" href="{esc(ctx.rel(path, full["url"]))}">完整报告</a>'
                     if full else "")
        paper_links = []
        for slug in item.get("publication_ids", []):
            paper = next((p for p in ctx.publications if p["slug"] == slug), None)
            if paper:
                paper_links.append(f'<a class="project-paper-link" href="{esc(ctx.rel(path, paper["url"]))}">论文</a>')
        jumps = "".join(
            f'<a href="{esc(entry_url)}#{esc(q["anchor"])}">{esc(q["label"])}</a>'
            for q in item.get("quick_links", [])
        )
        extras = "".join([full_link, *paper_links])
        cards.append(
            f'<article class="project-review-card" data-project="{esc(entry["id"])}">'
            f'<div class="project-card-top"><span class="project-role">{esc(item["role_tag"])}</span>'
            f'<span class="note-date">{esc(entry["updated"] or "更新时间待确认")}</span></div>'
            f'<h3><a href="{esc(entry_url)}">{esc(entry["title"])}</a></h3>'
            f'<p class="project-pipeline">{esc(item["pipeline"])}</p>'
            f'<dl class="project-digest">'
            f'<div><dt>核心机制与结果</dt><dd>{esc(item["highlights"])}</dd></div>'
            f'<div><dt>证据与口径边界</dt><dd>{esc(item["boundary"])}</dd></div>'
            f'</dl>'
            f'<div class="project-card-links" aria-label="{esc(entry["title"])}章节速达">'
            f'<a class="project-primary-link" href="{esc(entry_url)}">方法导读</a>'
            f'{jumps}{extras}</div></article>'
        )
    my_work_url = ctx.rel(path, "/my-work/")
    return (
        '<section id="project-review" class="project-review-section" aria-labelledby="project-review-heading">'
        '<div class="section-heading"><div>'
        '<p class="section-kicker">Project Portfolio &amp; Rapid Review</p>'
        '<h2 id="project-review-heading">个人研究项目总结与高效复盘</h2></div>'
        f'<a class="section-more" href="{esc(my_work_url)}">My Work 横向对比矩阵 →</a></div>'
        '<p class="section-lead">围绕表示路由、工具智能体逐步 RL、科学评测任务合成与扩散语言模型训练动力学四项工作，'
        '提炼方法主线、实验结论与面试证据边界，支持一键直达算例、复盘与五道追问。</p>'
        '<div class="project-review-grid">' + "".join(cards) + "</div></section>"
    )


def learning_routes(ctx):
    routes = ctx.site.get("learning_paths", [])
    if not routes:
        return ""
    main, *branches = routes
    directory = [route for route in branches if route.get("directory")]
    branches = [route for route in branches if not route.get("directory")]
    routes_panel = (
        '<div class="guide-panel" data-guide-panel="routes">'
        '<section id="knowledge-map" class="learning-paths"><h3>模型生命周期学习路线</h3>'
        '<p>模型架构 → 训练 → 推理构成模型的生命周期；数据贯穿每个阶段。</p><div class="route-directory">'
    )
    for route in directory:
        node = route["stages"][0]
        target, anchor = public_target(ctx.by_id[node["entry"]], node.get("anchor", ""), ctx.by_id)
        url = ctx.rel("/blog/", target) + ("#" + anchor if anchor else "")
        routes_panel += (f'<article><h4><a href="{esc(url)}">{esc(route["label"])}</a></h4>'
                         f'<p>{esc(route["summary"])}</p>'
                         f'<details data-reading-route="{esc(route["id"])}"><summary>查看专题入口</summary>'
                         f'{route_stages(ctx, route)}</details></article>')
    routes_panel += '</div></section>'
    routes_panel += (
        '<section id="learning-paths" class="learning-paths"><div class="section-heading"><h3>完整学习主线（8 阶段）</h3>'
        '<a href="references/">统一文献查阅 →</a></div>'
        f'<p>{esc(main["summary"])}</p>{route_stages(ctx, main, compact=True)}'
        '<details class="route-explanation"><summary>展开各阶段核心问题、阅读产物与按需先修</summary>'
        f'{route_stages(ctx, main)}</details>'
        '<p class="route-related">生成模型分支：<a href="../dlm-survey/">扩散语言模型（14 章连续教程）</a>。'
        '详细推导、代码与题库自测可在下方参考笔记中查阅。</p></section></div>'
    )

    research_panel = (
        '<div class="guide-panel" data-guide-panel="research">'
        '<details id="research-focus" class="research-focus" open><summary>按需研究与专项复习路线</summary>'
        '<div class="route-branches">'
    )
    research_panel += "".join(
        f'<details data-reading-route="{esc(route["id"])}"{" open" if route["id"] == "rl-detailed" else ""}>'
        f'<summary>{esc(route["label"])}</summary><p>{esc(route["summary"])}</p>'
        f'{route_stages(ctx, route)}</details>' for route in branches)
    research_panel += '</div><div class="research-paths">'
    for route in ctx.site.get("research_paths", []):
        links = []
        if route.get("cv_url"):
            links.append(f'<a href="{ctx.rel("/blog/", route["cv_url"].split("#")[0])}#{esc(route["cv_url"].split("#")[1])}">研究经历</a>')
        for slug in route.get("publication_ids", []):
            paper = next(p for p in ctx.publications if p["slug"] == slug)
            links.append(f'<a href="{ctx.rel("/blog/", paper["url"])}">{esc(paper["meta"]["title"])}</a>')
        research_panel += (f'<article id="research-{esc(route["id"])}"><h4>{esc(route["label"])}</h4>'
                           f'<p>{esc(route["summary"])}</p>{route_stages(ctx, route)}'
                           + (f'<p class="research-records">{" · ".join(links)}</p>' if links else "")
                           + "</article>")
    research_panel += "</div></details></div>"

    concept_items = []
    for owner in ctx.site.get("concept_owners", []):
        entry = ctx.by_id[owner["entry"]]
        target, anchor = public_target(entry, owner.get("anchor", ""), ctx.by_id)
        url = ctx.rel("/blog/", target) + ("#" + anchor if anchor else "")
        topic_label = next(t["label"] for t in ctx.site["topics"] if t["id"] == entry["topic"])
        concept_items.append(
            f'<li><a class="concept-link" href="{esc(url)}">{esc(owner["label"])}</a>'
            f'<span class="concept-source">{esc(topic_label)} · {esc(entry["title"])}</span></li>'
        )
    concepts_panel = (
        '<div class="guide-panel" data-guide-panel="concepts">'
        '<details id="concept-index" class="concept-index" open>'
        f'<summary>按核心概念查唯一主讲位置（{len(concept_items)} 项）</summary>'
        '<ul class="concept-grid">' + "".join(concept_items) + "</ul></details></div>"
    )
    return routes_panel, research_panel, concepts_panel


def directory_link(ctx, entry, label=None):
    path, anchor = public_target(entry, "", ctx.by_id)
    url = ctx.rel("/blog/", path) + ("#" + anchor if anchor else "")
    return f'<a href="{esc(url)}">{esc(label or entry["title"])}</a>'


def directory_series(ctx, row):
    chapters = chapters_of(row, ctx.entries)
    links = "".join(f'<li>{directory_link(ctx, chapter)}</li>' for chapter in chapters)
    return (f'<details class="directory-series"><summary>{esc(row["title"])}'
            f' <small>（{len(chapters)} 章）</small></summary>'
            f'<p>{directory_link(ctx, row, "打开系列总览 →")}</p><ol>{links}</ol></details>')


def directory_topic(ctx, topic, rows):
    series = [row for row in rows if row["kind"] == "series"]
    posts = {row["id"]: row for row in rows if row["kind"] == "post"}
    body = ""
    if series:
        body += "<h4>系列与章节</h4>" + "".join(directory_series(ctx, row) for row in series)
    for group in topic.get("article_groups", []):
        items = "".join(f'<li>{directory_link(ctx, posts.pop(key))}</li>' for key in group["entries"])
        body += f'<h4>{esc(group["label"])}</h4><ol>{items}</ol>'
    if posts:
        items = "".join(f'<li>{directory_link(ctx, row)}</li>' for row in posts.values())
        body += f'<h4>独立文章与报告</h4><ul>{items}</ul>'
    return (f'<details id="directory-{esc(topic["id"])}" class="directory-topic">'
            f'<summary>{esc(topic["label"])} <small>（{len(rows)} 项）</small></summary>{body}</details>')


def blog_directory(ctx, rows):
    topics = [directory_topic(ctx, topic, [r for r in rows if r["topic"] == topic["id"]])
              for topic in ctx.site["topics"]]
    return ('<div class="guide-panel" data-guide-panel="directory">'
            '<section id="directory" aria-labelledby="directory-heading">'
            '<div class="directory-header"><h3 id="directory-heading">全站分类树状目录</h3>'
            '<button type="button" class="directory-toggle-all" data-directory-toggle="false" hidden>'
            '展开全部主题</button></div>'
            '<div class="directory-topics">' + "".join(topics) + '</div></section></div>')


def blog_guide_hub(ctx, rows):
    routes_panel, research_panel, concepts_panel = learning_routes(ctx)
    directory_panel = blog_directory(ctx, rows)
    concept_count = len(ctx.site.get("concept_owners", []))
    tabs = (
        '<div class="guide-tabs" data-guide-tabs role="tablist" aria-label="学习与检索视图" hidden>'
        '<button type="button" class="guide-tab" role="tab" aria-selected="true" data-guide-target="routes">'
        '学习主线与生命周期</button>'
        f'<button type="button" class="guide-tab" role="tab" aria-selected="false" data-guide-target="concepts">'
        f'核心概念速查（{concept_count}）</button>'
        '<button type="button" class="guide-tab" role="tab" aria-selected="false" data-guide-target="research">'
        '专项复习与研究路线</button>'
        '<button type="button" class="guide-tab" role="tab" aria-selected="false" data-guide-target="directory">'
        '全站树状目录</button></div>'
    )
    return (
        '<section id="navigation-hub" class="blog-guide-hub" aria-labelledby="guide-hub-heading">'
        '<div class="section-heading"><div>'
        '<p class="section-kicker">Curriculum &amp; Knowledge Index</p>'
        '<h2 id="guide-hub-heading">体系化学习与快速检索导览</h2></div>'
        '<a class="section-more" href="references/">全部引用文献 →</a></div>'
        + tabs + routes_panel + concepts_panel + research_panel + directory_panel +
        '</section>'
    )


def grouped_catalog(ctx, rows):
    groups = []
    for topic in ctx.site["topics"]:
        entries = [e for e in rows if e["topic"] == topic["id"] and e["reading_role"] == "core"]
        if entries:
            groups.append(f'<section class="catalog-group"><div class="catalog-group-head">'
                          f'<h3>{esc(topic["label"])}</h3><span>{len(entries)} 项</span></div>'
                          f'<div class="note-grid">'
                          + "".join(card(ctx, e, chapters=True, heading="h4") for e in entries) + "</div></section>")
    for role, label in (("reference", "推导、代码、题库与完整报告参考"), ("tracker", "前沿滚动追踪")):
        entries = [e for e in rows if e["reading_role"] == role]
        if entries:
            groups.append(f'<section class="catalog-group"><div class="catalog-group-head">'
                          f'<h3>{label}</h3><span>{len(entries)} 项</span></div>'
                          f'<div class="note-grid">'
                          + "".join(card(ctx, e, chapters=True, heading="h4") for e in entries) + "</div></section>")
    return "".join(groups)


def card(ctx, row, path="/blog/", chapters=False, heading="h3"):
    topic = next(t["label"] for t in ctx.site["topics"] if t["id"] == row["topic"])
    form = next(t["label"] for t in ctx.site["types"] if t["id"] == row["type"])
    label = row["updated"] or "更新时间待确认"
    suffix = " · 系列章节" if row["kind"] == "chapter" else ""
    is_project = "Personal Project" in row.get("tags", [])
    project_badge = '<span class="badge-project">个人研究项目</span>' if is_project else ""
    link = row["url"] if row["origin"] == "external" else ctx.rel(path, row["url"])
    series_class = " series-card" if row["kind"] == "series" else (" project-note-card" if is_project else "")
    children = []
    if row["kind"] == "series":
        children = sorted((e for e in ctx.entries if e["series"] == row["id"]
                           and e["status"] == "published"), key=lambda e: e["order"])
    count_badge = f'<span class="note-type">{len(children)} 章连续阅读</span>' if children else ""
    body = (f'<article class="note-card{series_class}" data-entry="{esc(row["id"])}">'
            f'<div class="tag">{project_badge}<span>{esc(topic)}</span>'
            f'<span class="note-type">{esc(form)}{suffix}</span>{count_badge}</div>'
            f'<{heading} class="note-card-title"><a href="{esc(link)}">{esc(row["title"])}</a></{heading}>'
            f'<p>{esc(row["summary"])}</p><div class="card-bottom">'
            f'<span class="note-date">{esc(label)}</span>'
            f'<a class="card-open" href="{esc(link)}" aria-label="阅读{esc(row["title"])}">'
            f'{"进入专题" if row["kind"] == "series" else "阅读笔记"}{open_icon()}</a></div>')
    if chapters and children:
        body += f'<details><summary>展开本专题 {len(children)} 个教学小节</summary><ol>' + "".join(
            f'<li><a href="{ctx.rel(path, public_target(e, "", ctx.by_id)[0])}'
            f'{"#" + public_target(e, "", ctx.by_id)[1] if parent_of(e, ctx.by_id) else ""}">{esc(e["title"])}</a></li>'
            for e in children) + "</ol></details>"
    return body + "</article>"


def open_icon():
    return ('<svg viewBox="0 0 24 24" fill="none" aria-hidden="true">'
            '<path d="M5 12h14m-6-6 6 6-6 6" stroke="currentColor" '
            'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def featured_series(ctx, row, path="/blog/"):
    children = sorted((e for e in ctx.entries if e["series"] == row["id"]
                       and e["status"] == "published"), key=lambda e: e["order"])
    topic = next(t["label"] for t in ctx.site["topics"] if t["id"] == row["topic"])
    link = ctx.rel(path, row["url"])
    def chapter_title(entry):
        return esc(re.sub(r"^\d+\s*·\s*", "", entry["title"]))
    chapters = "".join(
        f'<li><a href="{ctx.rel(path, e["url"])}">'
        f'<span class="chapter-number">{e["order"]:02}</span>'
        f'<span>{chapter_title(e)}</span></a></li>'
        for e in children)
    return (f'<article class="note-card featured-card" data-entry="{esc(row["id"])}">'
            '<div class="featured-main"><div class="featured-label">推荐系列</div>'
            f'<div class="tag"><span>{esc(topic)}</span>'
            f'<span class="note-type">{len(children)} 个章节</span></div>'
            f'<h2><a href="{esc(link)}">{esc(row["title"])}</a></h2>'
            f'<p>{esc(row["summary"])}</p><div class="card-bottom">'
            f'<span class="note-date">{esc(row["updated"] or "更新时间待确认")}</span>'
            f'<a class="card-open" href="{esc(link)}" aria-label="浏览{esc(row["title"])}">'
            f'浏览系列{open_icon()}</a></div></div>'
            '<div class="featured-chapters"><h3>按章节阅读</h3>'
            f'<ol class="chapter-list">{chapters}</ol></div></article>')


def render_home(ctx):
    _, about = load_md(ctx.root / "content/pages/about.md")
    bio = md(about.split("## ", 1)[0].strip())
    selected = re.search(r"(?ms)^## Selected Work\s*\n(.*?)(?=^## |\Z)", about)
    work = md(selected.group(1).strip()) if selected else ""

    def summarize_work(match):
        # Keep the source heading, opening description and detail links.
        # Full methods and evaluation results remain on About and the CV.
        content = match.group(2)
        heading = re.search(r"(?s)<h3\b[^>]*>.*?</h3>", content)
        paragraphs = re.findall(r"(?s)<p(?:\s[^>]*)?>.*?</p>", content)
        descriptions = [p for p in paragraphs if not p.startswith('<p class="profile-work-label"')]
        if heading is None or len(descriptions) < 2 or "<a " not in descriptions[-1]:
            raise ValueError("home: selected work needs a heading, description and detail links")
        return match.group(1) + heading.group() + descriptions[0] + descriptions[-1] + match.group(3)

    work = re.sub(r'(?s)(<article class="profile-work">)(.*?)(</article>)',
                  summarize_work, work)
    papers = "".join(
        '<article class="academic-paper">'
        f'<h3><a href="{ctx.rel("/", p["url"])}">{esc(p["meta"]["title"])}</a></h3>'
        '<p class="academic-paper-meta">'
        f'{esc(publication_date(p["meta"]))} · {esc(p["meta"]["venue"])}</p>'
        '</article>'
        for slug in ctx.site["publications"]["featured"]
        for p in ctx.publications if p["slug"] == slug)
    template = Template((ctx.root / "templates/home.html").read_text(encoding="utf-8"))
    body = template.substitute(bio=bio, work=work, papers=papers)
    ctx.page("/", "Academic homepage", body,
             "Stein at Fudan University. Agentic RL, Scientific Agentic task synthesis, "
             "diffusion LLMs, AI4Science, and GUI Agents.",
             lang="en", styles=("/assets/site/home.css",))


def render_my_work(ctx, record, meta, body):
    """Assemble the project folder from the existing catalog, without another registry."""
    projects = [row for row in ctx.entries
                if "Personal Project" in row.get("tags", []) and row["status"] == "published"]
    reviews_by_id = {item["entry"]: item for item in ctx.site.get("project_reviews", [])}
    cards = []
    for row in projects:
        review = reviews_by_id.get(row["id"], {})
        entry_url = ctx.rel(record["url"], row["url"])
        topic_label = next(t["label"] for t in ctx.site["topics"] if t["id"] == row["topic"])
        field_text = f'{review["role_tag"]} · {topic_label}' if review.get("role_tag") else topic_label
        pipeline_html = (f'<p class="work-pipeline">{esc(review["pipeline"])}</p>'
                         if review.get("pipeline") else "")
        digest_html = (
            '<dl class="work-digest">'
            f'<div><dt>核心机制与实验结果</dt><dd>{esc(review["highlights"])}</dd></div>'
            f'<div><dt>证据与口径边界</dt><dd>{esc(review["boundary"])}</dd></div>'
            '</dl>' if review.get("highlights") else f'<p>{esc(row["summary"])}</p>'
        )
        jumps_html = ""
        if review.get("quick_links"):
            jumps = "".join(
                f'<a href="{esc(entry_url)}#{esc(q["anchor"])}">{esc(q["label"])}</a>'
                for q in review["quick_links"]
            )
            jumps_html = f'<div class="work-quick-jumps" aria-label="{esc(row["title"])}快速跳转">{jumps}</div>'
        full_entry = ctx.by_id.get(review.get("full_entry", ""))
        full_cta = (f'<a class="work-read-secondary" href="{esc(ctx.rel(record["url"], full_entry["url"]))}">完整技术报告 →</a>'
                    if full_entry else "")
        paper_ctas = "".join(
            f'<a class="work-read-secondary" href="{esc(ctx.rel(record["url"], p["url"]))}">论文记录 →</a>'
            for slug in review.get("publication_ids", [])
            for p in ctx.publications if p["slug"] == slug
        )
        cards.append('<article class="work-project">'
                     f'<p class="work-field">{esc(field_text)}</p>'
                     f'<h2><a href="{esc(entry_url)}">{esc(row["title"])}</a></h2>'
                     + pipeline_html + digest_html + jumps_html +
                     '<div class="work-tags">' + "".join(
                         f'<span>{esc(tag)}</span>' for tag in row["tags"]
                         if tag not in {"Personal Project", "My Work"}) + '</div>'
                     f'<div class="work-actions"><a class="work-read" href="{esc(entry_url)}">方法导读与面试复盘 →</a>'
                     f'{full_cta}{paper_ctas}</div>'
                     '</article>')
    content = ctx.md(body).replace("<!-- WORK:PROJECTS -->",
                                  '<div class="work-grid">' + "".join(cards) + '</div>')
    ctx.page(record["url"], record["title"],
             '<div class="my-work-folder"><header class="work-header">'
             '<p class="eyebrow">Research Portfolio &amp; Review</p>'
             f'<h1>{esc(meta["title"])}</h1><p class="intro">{esc(meta["description"])}</p>'
             '</header>' + content + '</div>', meta["description"], lang="zh-CN",
             styles=("/assets/site/my-work.css",),
             script="/assets/site/scroll-region.js")


def render_blog(ctx):
    rows = public_entries(ctx)
    local = ordered([e for e in rows if e["origin"] == "local"
                     and e["status"] == "published" and e["kind"] != "chapter"])
    external = [e for e in rows if e["origin"] == "external"]
    archived = [e for e in rows if e["status"] == "archived"]
    project_count = len(ctx.site.get("project_reviews", []))
    chapter_count = sum(e["kind"] == "chapter" and e["status"] == "published" for e in ctx.entries)
    def select(name, label, options):
        return (f'<label class="catalog-field"><span class="catalog-label">{label}</span>'
                f'<select name="{name}" id="filter-{name}"><option value="">全部</option>' +
                "".join(f'<option value="{esc(o["id"])}">{esc(o["label"])}</option>'
                        for o in options) + "</select></label>")
    chips = ('<button type="button" class="topic-chip" data-topic="" aria-pressed="true">'
             '全部</button>' + "".join(
                 f'<button type="button" class="topic-chip" data-topic="{esc(t["id"])}" '
                 f'aria-pressed="false">{esc(t["label"])}</button>' for t in ctx.site["topics"]))
    body = ('<header class="catalog-hero"><div>'
            '<p class="eyebrow">Research &amp; study notes</p>'
            '<h1 class="catalog-wordmark">Stein’s<span>Notes.</span></h1></div>'
            '<div class="catalog-intro"><h2>博客、课程体系与研究复盘</h2>'
            '<p>从原理推导到训练工程，系统整理 LLM、Agent 与扩散模型的知识主线及个人研究项目。'
            '可按路线循序学习，或直达核心算例与面试追问快速复习。</p>'
            '<p class="catalog-hero-links"><a href="#project-review">个人项目复盘</a> · '
            '<a href="#learning-paths">完整学习主线</a> · <a href="#concept-index">核心概念速查</a> · '
            '<a href="./#directory">全站目录</a> · <a href="references/">文献查阅</a></p>'
            f'<div class="catalog-stats"><span><strong>{len(local)}</strong>笔记集合</span>'
            f'<span><strong>{chapter_count}</strong>教学小节</span>'
            f'<span><strong>{project_count}</strong>研究项目</span>'
            f'<span><strong>{len(ctx.site["topics"])}</strong>技术主题</span></div></div></header>'
            '<form id="catalog-form" class="catalog-controls" action="/blog/" method="get" '
            f'data-catalog-version="{esc(ctx.metadata["input_digest"][:16])}">'
            '<div class="catalog-toolbar"><div class="catalog-search"><label class="search-field">'
            '<span class="visually-hidden">关键词</span>'
            '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
            '<circle cx="10.5" cy="10.5" r="6.5" stroke="currentColor" stroke-width="1.5"/>'
            '<path d="m16 16 4 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>'
            '<input id="filter-q" type="search" name="q" autocomplete="off" '
            'placeholder="搜索笔记、章节、概念或项目关键词（如 GRPO、MoT、Harbor、KV）"></label>'
            '<button class="search-submit" type="submit">搜索</button></div>'
            '<div class="catalog-secondary">' +
            select("type", "类型", ctx.site["types"]) +
            '<label class="catalog-field"><span class="catalog-label">排序</span>'
            '<select name="sort" id="filter-sort"><option value="updated-desc">最近更新</option>'
            '<option value="title">标题</option></select></label>'
            '<button type="button" id="clear-filters" hidden>清除条件</button>'
            '</div></div><div id="topic-fallback" class="catalog-topic-fallback">' +
            select("topic", "技术主题", ctx.site["topics"]) + '</div>'
            f'<div id="topic-chips" class="topic-chips" role="group" aria-label="技术主题" hidden>{chips}</div>'
            '</form><p id="catalog-notice" role="status"></p>'
            '<noscript><p>当前未启用 JavaScript。以下完整展示项目总结、导览目录与全部文章；'
            '系列卡片内可直接浏览章节，交互筛选需启用 JavaScript。</p></noscript>'
            + project_review_section(ctx) + blog_guide_hub(ctx, local) +
            '<section aria-label="本地文章" id="all-notes"><div class="catalog-heading"><h2>全部专题与文章摘要</h2>'
            f'<p id="result-count" aria-live="polite">{len(local)} 个笔记集合</p></div>'
            '<div id="catalog-results" class="catalog-groups">' + grouped_catalog(ctx, local) +
            '</div><p id="no-results" class="no-results" hidden>没有匹配内容。'
            '<a href="/blog/">清除条件，查看全部文章</a></p></section>'
            '<section id="external" class="supplemental"><h2>独立子站</h2><p>早期课程笔记与专项面试复习材料。</p>'
            '<div class="note-grid">' + "".join(card(ctx, e, heading="h3") for e in external) +
            '</div></section><section id="archive" class="supplemental"><h2>历史版本</h2>'
            '<p>保留原始内容与旧链接，便于对照阅读。</p><div class="note-grid">' +
            "".join(card(ctx, e, heading="h3") for e in archived) + '</div><p><a href="history/">下载重编前原稿</a></p></section>'
            '<p class="catalog-footnote">日期表示内容更新时间，未知日期保留为待确认。'
            '科研材料的逐项事实复核仍在进行。</p>'
            )
    data = {"entries": rows, "topics": ctx.site["topics"], "types": ctx.site["types"],
            "compatibility": ctx.redirects.get("query_compatibility", {}).get("blog", {}),
            "concept_owners": ctx.site.get("concept_owners", [])}
    ctx.write("/blog/catalog.json", json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    ctx.page("/blog/", "博客与笔记", body, "分类目录、关键词搜索与系列章节。",
             script="/assets/site/catalog.js")
