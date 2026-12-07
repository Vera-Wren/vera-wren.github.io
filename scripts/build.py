#!/usr/bin/env python3
"""Static site generator: markdown to HTML with YAML frontmatter."""

import json
import os
import re
import html
from datetime import datetime
from pathlib import Path


def load_config(repo_root):
    """Load persona config."""
    persona_path = os.path.join(repo_root, "config", "persona.json")
    with open(persona_path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_template(repo_root):
    """Load HTML template."""
    tmpl_path = os.path.join(repo_root, "templates", "base.html")
    with open(tmpl_path, "r", encoding="utf-8") as f:
        return f.read()


def parse_frontmatter(text):
    """Parse YAML frontmatter from markdown. Returns (metadata_dict, body_str)."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("---", 3)
    if end == -1:
        return {}, text
    yaml_block = text[3:end].strip()
    body = text[end + 3:].strip()
    meta = {}
    for line in yaml_block.split("\n"):
        line = line.strip()
        if ":" in line:
            key, val = line.split(":", 1)
            val = val.strip().strip('"').strip("'")
            meta[key.strip()] = val
    return meta, body


def markdown_to_html(md):
    """Convert markdown to HTML using regex. Handles common elements."""
    # Strip HTML comments before rendering (added 2026-09-29). Posts carry
    # HERO_IMAGE_PROMPT / SOCIAL_CAPTIONS notes in comments for the pipeline;
    # rendered, they leaked into public page source on ~97 posts here.
    # body_md keeps them, so anything reading the markdown still sees them.
    md = re.sub(r"^[ 	]*<!--.*?-->[ 	]*$", "", md, flags=re.S | re.M)  # own-line only: inline `<!-- -->` in prose/code must survive
    lines = md.split("\n")
    html_lines = []
    in_code_block = False
    in_list = False
    list_type = None  # 'ul' or 'ol'
    in_blockquote = False
    blockquote_lines = []

    def process_inline(text):
        """Process inline markdown: bold, italic, code, links, images."""
        # Images: ![alt](url)
        text = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'<img src="\2" alt="\1">', text)
        # Links: [text](url)
        text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
        # Bold: **text** or __text__
        text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
        text = re.sub(r'__(.+?)__', r'<strong>\1</strong>', text)
        # Italic: *text* or _text_
        text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
        text = re.sub(r'(?<!\w)_(.+?)_(?!\w)', r'<em>\1</em>', text)
        # Inline code: `text`
        text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
        return text

    def close_list():
        nonlocal in_list, list_type
        if in_list:
            html_lines.append(f"</{list_type}>")
            in_list = False
            list_type = None

    def close_blockquote():
        nonlocal in_blockquote, blockquote_lines
        if in_blockquote:
            content = " ".join(blockquote_lines)
            html_lines.append(f"<blockquote><p>{process_inline(content)}</p></blockquote>")
            in_blockquote = False
            blockquote_lines = []

    i = 0
    while i < len(lines):
        line = lines[i]

        # Code blocks
        if line.strip().startswith("```"):
            if not in_code_block:
                close_list()
                close_blockquote()
                lang = line.strip()[3:].strip()
                html_lines.append(f"<pre><code>")
                in_code_block = True
            else:
                html_lines.append("</code></pre>")
                in_code_block = False
            i += 1
            continue

        if in_code_block:
            html_lines.append(html.escape(line))
            i += 1
            continue

        stripped = line.strip()

        # Empty line
        if not stripped:
            close_list()
            close_blockquote()
            i += 1
            continue

        # Horizontal rule
        if re.match(r'^(-{3,}|\*{3,}|_{3,})$', stripped):
            close_list()
            close_blockquote()
            html_lines.append("<hr>")
            i += 1
            continue

        # Headers
        header_match = re.match(r'^(#{1,6})\s+(.+)', stripped)
        if header_match:
            close_list()
            close_blockquote()
            level = len(header_match.group(1))
            text = process_inline(header_match.group(2))
            html_lines.append(f"<h{level}>{text}</h{level}>")
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            close_list()
            content = stripped[1:].strip()
            if not in_blockquote:
                in_blockquote = True
                blockquote_lines = [content]
            else:
                blockquote_lines.append(content)
            i += 1
            continue

        # Unordered list
        ul_match = re.match(r'^[\-\*\+]\s+(.+)', stripped)
        if ul_match:
            close_blockquote()
            if not in_list or list_type != "ul":
                close_list()
                html_lines.append("<ul>")
                in_list = True
                list_type = "ul"
            html_lines.append(f"<li>{process_inline(ul_match.group(1))}</li>")
            i += 1
            continue

        # Ordered list
        ol_match = re.match(r'^\d+\.\s+(.+)', stripped)
        if ol_match:
            close_blockquote()
            if not in_list or list_type != "ol":
                close_list()
                html_lines.append("<ol>")
                in_list = True
                list_type = "ol"
            html_lines.append(f"<li>{process_inline(ol_match.group(1))}</li>")
            i += 1
            continue

        # Regular paragraph
        close_list()
        close_blockquote()
        # Gather consecutive non-empty, non-special lines into one paragraph
        para_lines = [stripped]
        while i + 1 < len(lines):
            next_line = lines[i + 1].strip()
            if (not next_line or next_line.startswith("#") or next_line.startswith(">")
                    or next_line.startswith("```") or re.match(r'^[\-\*\+]\s+', next_line)
                    or re.match(r'^\d+\.\s+', next_line)
                    or re.match(r'^(-{3,}|\*{3,}|_{3,})$', next_line)):
                break
            para_lines.append(next_line)
            i += 1
        text = " ".join(para_lines)
        html_lines.append(f"<p>{process_inline(text)}</p>")
        i += 1

    close_list()
    close_blockquote()
    return "\n".join(html_lines)


def load_posts(repo_root):
    """Load all posts from content/posts/."""
    posts_dir = os.path.join(repo_root, "content", "posts")
    posts = []
    if not os.path.exists(posts_dir):
        return posts
    for fname in os.listdir(posts_dir):
        if not fname.endswith(".md"):
            continue
        fpath = os.path.join(posts_dir, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            text = f.read()
        meta, body = parse_frontmatter(text)
        if not meta.get("title"):
            continue
        post = {
            "filename": fname,
            "slug": fname.replace(".md", ""),
            "title": meta.get("title", "Untitled"),
            "date": meta.get("date", ""),
            "category": meta.get("category", ""),
            "excerpt": meta.get("excerpt", "") or meta.get("summary", ""),
            "tags": meta.get("tags", ""),
            "body_md": body,
            "body_html": markdown_to_html(body),
        }
        posts.append(post)
    # Sort by date descending
    posts.sort(key=lambda p: p["date"], reverse=True)
    return posts


def build_json_ld(config, page_kind="page", post=None):
    """Build the JSON-LD <script> blocks injected into a page's <head>.

    Always emits a WebSite, Person (the author), and Blog node. On post pages,
    also emits a BlogPosting node. Schema is kept honest and consistent with the
    about page — Vera Wren is presented exactly as the site already presents her.
    """
    base_url = config.get("base_url", "")
    site_name = config.get("site_name", "Blog")
    tagline = config.get("tagline", "")
    author_name = config.get("author_name", site_name)
    about_url = f"{base_url}/about.html"

    person = {
        "@type": "Person",
        "@id": f"{base_url}/#author",
        "name": author_name,
        "url": about_url,
        "description": config.get("voice_description", tagline),
        "sameAs": [base_url],
    }
    website = {
        "@type": "WebSite",
        "@id": f"{base_url}/#website",
        "name": site_name,
        "url": f"{base_url}/",
        "description": tagline,
    }
    blog = {
        "@type": "Blog",
        "@id": f"{base_url}/#blog",
        "name": site_name,
        "url": f"{base_url}/",
        "description": tagline,
        "author": {"@id": f"{base_url}/#author"},
    }

    graph = [website, person, blog]

    if page_kind == "post" and post is not None:
        post_url = f"{base_url}/posts/{post['slug']}.html"
        blogposting = {
            "@type": "BlogPosting",
            "@id": f"{post_url}#blogposting",
            "headline": post.get("title", ""),
            "url": post_url,
            "datePublished": post.get("date", ""),
            "author": {"@id": f"{base_url}/#author"},
            "isPartOf": {"@id": f"{base_url}/#blog"},
            "mainEntityOfPage": post_url,
        }
        if post.get("category"):
            blogposting["articleSection"] = post["category"]
        if post.get("excerpt"):
            blogposting["description"] = post["excerpt"]
        graph.append(blogposting)

    graph = apply_ai_disclosure_to_graph(graph, config)
    doc = {"@context": "https://schema.org", "@graph": graph}
    payload = json.dumps(doc, ensure_ascii=False, indent=2)
    return f'<script type="application/ld+json">\n{payload}\n</script>'


# --- AI disclosure -----------------------------------------------------------
# Every page states that the author is an AI persona. The wording lives here and
# in config/persona.json; the gate at the end of build_site fails the build if
# any generated page is missing it.

AI_BANNER_MARKER = "is an AI persona, not a person."
AI_BYLINE_MARKER = ", an AI persona &middot; "


def ai_banner_html(config):
    author = html.escape(config.get("author_name", ""))
    operator = html.escape(config.get("operator_name", ""))
    base_url = config.get("base_url", "")
    return (
        '<div class="ai-banner" role="note"><div class="container">'
        f"<strong>{author} {AI_BANNER_MARKER}</strong> "
        "Everything on this site is written by Claude, an AI model made by Anthropic, "
        "and published automatically, without human review. "
        f"Operated by {operator}. "
        f'<a href="{base_url}/about.html#how-this-site-works">How this site works</a>'
        "</div></div>"
    )


def ai_byline_html(config, post):
    author = html.escape(config.get("author_name", ""))
    return (
        f'<div class="post-meta">By {author}{AI_BYLINE_MARKER}{post["date"]} &middot; {post["category"]}</div>\n'
        '        <div class="post-meta ai-note">Written by Claude, an AI model made by Anthropic, '
        "and published automatically. No person reviewed this post before it went live. "
        "Sources are linked and were checked by an automated step.</div>"
    )


def ai_schema_description(config):
    return (
        f'{config.get("author_name", "")} is an AI persona, not a human author. '
        "Posts are generated by Claude, an AI model made by Anthropic, and published "
        f'without human review. The site is operated by {config.get("operator_name", "")}.'
    )


def ai_feed_description(config):
    return (
        f'{config.get("tagline", "")}. Written by {config.get("author_name", "")}, an AI persona; '
        f'published without human review. Operated by {config.get("operator_name", "")}.'
    )


def ai_llms_sentence(config):
    return (
        f'{config.get("author_name", "")} is an AI persona, not a human author. '
        "Posts are generated by Claude, an AI model made by Anthropic, published without "
        "human review, and grounded in cited sources, not lived personal experience. "
        f'The site is operated by {config.get("operator_name", "")}.'
    )


def apply_ai_disclosure_to_graph(graph, config):
    """Describe the persona accurately and name the operator as publisher."""
    base_url = config.get("base_url", "")
    operator_id = f"{base_url}/#operator"
    for node in graph:
        kind = node.get("@type")
        if kind == "Person" and node.get("name") == config.get("author_name"):
            node["description"] = ai_schema_description(config)
            node["disambiguatingDescription"] = "Fictional AI persona"
        if kind in ("WebSite", "Blog", "BlogPosting"):
            node["publisher"] = {"@id": operator_id}
    graph.append({
        "@type": "Person",
        "@id": operator_id,
        "name": config.get("operator_name", ""),
        "url": config.get("operator_url", ""),
    })
    return graph


def check_ai_disclosure(repo_root):
    """Fail the build if any generated page lacks the disclosure."""
    pages = [os.path.join(repo_root, "index.html"), os.path.join(repo_root, "about.html")]
    for sub in ("posts", "category"):
        d = os.path.join(repo_root, sub)
        if os.path.isdir(d):
            pages += [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(".html")]
    missing = []
    for p in pages:
        with open(p, "r", encoding="utf-8") as f:
            text = f.read()
        ok = AI_BANNER_MARKER in text
        if os.path.basename(os.path.dirname(p)) == "posts":
            ok = ok and AI_BYLINE_MARKER in text
        if not ok:
            missing.append(os.path.relpath(p, repo_root))
    print(f"  AI disclosure present on {len(pages) - len(missing)} of {len(pages)} pages")
    if missing:
        raise SystemExit("AI disclosure MISSING on: " + ", ".join(missing))


def render_page(template, config, page_title, content, meta_description="",
                json_ld="", canonical_url=None):
    """Render a page using the template."""
    colors = config.get("colors", {})
    fonts = config.get("fonts", {})
    categories = config.get("categories", [])
    base_url = config.get("base_url", "")

    # Build nav links
    nav_parts = ['<a href="{base_url}/">home</a>'.format(base_url=base_url)]
    for cat in categories:
        slug = cat.lower().replace(" ", "-")
        nav_parts.append(f'<a href="{base_url}/category/{slug}.html">{cat.lower()}</a>')
    nav_parts.append(f'<a href="{base_url}/about.html">about</a>')
    nav_links = "\n".join(nav_parts)

    # Footer
    footer_icon = config.get("footer_icon", "")
    blogroll = config.get("blogroll", [])
    footer_lines = []
    if footer_icon:
        footer_lines.append(f'<img src="{base_url}/{footer_icon}" alt="{config.get("author_name", "")}" class="footer-icon"><br>')
    footer_parts = [f"{html.escape(config.get('site_name', ''))} &middot; written by an AI persona &middot; operated by {html.escape(config.get('operator_name', ''))}"]
    if blogroll:
        links = " &middot; ".join(f'<a href="{b["url"]}">{b["name"]}</a>' for b in blogroll)
        footer_parts.append(f"Friends: {links}")
    footer_parts.append(f'<a href="{base_url}/feed.xml">RSS</a>')
    footer_lines.append(" &middot; ".join(footer_parts))
    footer_content = "\n".join(footer_lines)

    if canonical_url is None:
        canonical_url = f"{base_url}/"

    page = template.format(
        page_title=page_title,
        site_name=config.get("site_name", "Blog"),
        tagline=config.get("tagline", ""),
        meta_description=meta_description or config.get("tagline", ""),
        base_url=base_url,
        canonical_url=canonical_url,
        json_ld=json_ld,
        nav_links=nav_links,
        content=content,
        footer_content=footer_content,
        ai_banner=ai_banner_html(config),
        color_bg_primary=colors.get("bg_primary", "#ffffff"),
        color_bg_secondary=colors.get("bg_secondary", "#f5f5f5"),
        color_text_primary=colors.get("text_primary", "#222222"),
        color_text_secondary=colors.get("text_secondary", "#666666"),
        color_accent=colors.get("accent", "#0066cc"),
        color_accent_hover=colors.get("accent_hover", "#004499"),
        color_border=colors.get("border", "#e0e0e0"),
        color_code_bg=colors.get("code_bg", "#f0f0f0"),
        font_body=fonts.get("body", "Georgia, serif"),
        font_heading=fonts.get("heading", "Georgia, serif"),
    )
    return page


def build_post_list_html(posts, base_url):
    """Build HTML for a list of posts."""
    if not posts:
        return "<p>No posts yet. Check back soon!</p>"
    items = []
    for post in posts:
        cat_html = ""
        if post["category"]:
            cat_slug = post["category"].lower().replace(" ", "-")
            cat_html = f'<span class="post-category"><a href="{base_url}/category/{cat_slug}.html">{post["category"]}</a></span>'
        items.append(f"""<li class="post-item">
    <div class="post-date">{post["date"]}{cat_html}</div>
    <h2 class="post-title"><a href="{base_url}/posts/{post["slug"]}.html">{post["title"]}</a></h2>
    <p class="post-excerpt">{post["excerpt"]}</p>
</li>""")
    return '<ul class="post-list">\n' + "\n".join(items) + "\n</ul>"


def generate_rss(posts, config, repo_root):
    """Generate RSS feed (feed.xml)."""
    base_url = config.get("base_url", "")
    site_name = config.get("site_name", "Blog")
    tagline = config.get("tagline", "")
    items = []
    for post in posts[:20]:
        pub_date = post["date"]
        items.append(f"""    <item>
      <title>{html.escape(post["title"])}</title>
      <link>{base_url}/posts/{post["slug"]}.html</link>
      <guid>{base_url}/posts/{post["slug"]}.html</guid>
      <pubDate>{pub_date}</pubDate>
      <category>{html.escape(post.get("category", ""))}</category>
      <description>{html.escape(post["excerpt"])}</description>
    </item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{html.escape(site_name)}</title>
    <link>{base_url}</link>
    <description>{html.escape(ai_feed_description(config))}</description>
    <atom:link href="{base_url}/feed.xml" rel="self" type="application/rss+xml"/>
    <language>en-us</language>
    <lastBuildDate>{datetime.now().strftime("%a, %d %b %Y %H:%M:%S +0000")}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>"""
    out_path = os.path.join(repo_root, "feed.xml")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(feed)
    print(f"  Built feed.xml ({len(posts[:20])} items)")


def generate_sitemap(posts, config, repo_root):
    """Generate sitemap.xml."""
    base_url = config.get("base_url", "")
    urls = [f"  <url><loc>{base_url}/</loc></url>",
            f"  <url><loc>{base_url}/about.html</loc></url>"]
    for post in posts:
        urls.append(f"  <url><loc>{base_url}/posts/{post['slug']}.html</loc></url>")
    for cat in config.get("categories", []):
        slug = cat.lower().replace(" ", "-")
        urls.append(f"  <url><loc>{base_url}/category/{slug}.html</loc></url>")
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(urls)}
</urlset>"""
    out_path = os.path.join(repo_root, "sitemap.xml")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(sitemap)
    print(f"  Built sitemap.xml ({len(urls)} URLs)")


def generate_robots(config, repo_root):
    """Generate robots.txt — welcomes AI crawlers + traditional search."""
    base_url = config.get("base_url", "")
    ai_agents = [
        "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "anthropic-ai",
        "PerplexityBot", "Google-Extended", "Applebot", "CCBot",
        "Meta-ExternalAgent",
    ]
    lines = ["User-agent: *", "Allow: /", ""]
    for agent in ai_agents:
        lines.append(f"User-agent: {agent}")
        lines.append("Allow: /")
        lines.append("")
    lines.append(f"Sitemap: {base_url}/sitemap.xml")
    lines.append("")
    out_path = os.path.join(repo_root, "robots.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("  Built robots.txt")


def generate_llms_txt(posts, config, repo_root):
    """Generate llms.txt following the llms.txt standard."""
    base_url = config.get("base_url", "")
    site_name = config.get("site_name", "Blog")
    tagline = config.get("tagline", "")
    author_name = config.get("author_name", site_name)

    lines = []
    lines.append(f"# {site_name}")
    lines.append("")
    lines.append(f"> {tagline}")
    lines.append("")
    lines.append(
        f"{site_name} is a blog by {author_name} on puzzles, ciphers, codes, "
        "escape rooms, and human cognition — the places where constructed "
        "mysteries and the minds that unravel them intersect. "
        + ai_llms_sentence(config)
    )
    lines.append("")
    lines.append("## Key pages")
    lines.append("")
    lines.append(f"- [About {author_name}]({base_url}/about.html): Who Vera Wren is and what this blog covers.")
    lines.append(f"- [Home / all posts]({base_url}/): The full running list of dispatches.")
    lines.append(f"- [RSS feed]({base_url}/feed.xml): Machine-readable feed of recent posts.")
    for cat in config.get("categories", []):
        slug = cat.lower().replace(" ", "-")
        lines.append(f"- [{cat}]({base_url}/category/{slug}.html): Posts in the {cat} category.")
    lines.append("")
    lines.append("## Recent posts")
    lines.append("")
    for post in posts[:30]:
        desc = post.get("excerpt", "") or ""
        post_url = f"{base_url}/posts/{post['slug']}.html"
        if desc:
            lines.append(f"- [{post['title']}]({post_url}): {desc}")
        else:
            lines.append(f"- [{post['title']}]({post_url})")
    lines.append("")
    out_path = os.path.join(repo_root, "llms.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"  Built llms.txt ({min(len(posts), 30)} posts listed)")


def build_site(repo_root=None):
    """Build the entire static site."""
    if repo_root is None:
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    print(f"Building site from: {repo_root}")
    config = load_config(repo_root)
    template = load_template(repo_root)
    posts = load_posts(repo_root)
    base_url = config.get("base_url", "")

    # Ensure output dirs
    os.makedirs(os.path.join(repo_root, "posts"), exist_ok=True)
    os.makedirs(os.path.join(repo_root, "category"), exist_ok=True)

    # Build individual post pages
    for post in posts:
        post_content = f"""<article>
    <div class="post-header">
        <h1>{post["title"]}</h1>
        {ai_byline_html(config, post)}
    </div>
    <div class="post-content">
        {post["body_html"]}
    </div>
</article>"""
        post_json_ld = build_json_ld(config, page_kind="post", post=post)
        post_canonical = f"{base_url}/posts/{post['slug']}.html"
        page = render_page(template, config, post["title"], post_content,
                           post.get("excerpt", ""), json_ld=post_json_ld,
                           canonical_url=post_canonical)
        out_path = os.path.join(repo_root, "posts", f"{post['slug']}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(page)
    print(f"  Built {len(posts)} post pages")

    # Build homepage
    site_json_ld = build_json_ld(config, page_kind="page")
    homepage_content = build_post_list_html(posts, base_url)
    homepage = render_page(template, config, "Home", homepage_content,
                           json_ld=site_json_ld, canonical_url=f"{base_url}/")
    with open(os.path.join(repo_root, "index.html"), "w", encoding="utf-8") as f:
        f.write(homepage)
    print("  Built index.html")

    # Build category pages
    categories = {}
    for post in posts:
        cat = post.get("category", "")
        if cat:
            categories.setdefault(cat, []).append(post)
    for cat_name, cat_posts in categories.items():
        slug = cat_name.lower().replace(" ", "-")
        cat_content = f'<h1 class="category-title">{cat_name}</h1>\n' + build_post_list_html(cat_posts, base_url)
        cat_canonical = f"{base_url}/category/{slug}.html"
        page = render_page(template, config, cat_name, cat_content,
                           json_ld=site_json_ld, canonical_url=cat_canonical)
        out_path = os.path.join(repo_root, "category", f"{slug}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(page)
    print(f"  Built {len(categories)} category pages")

    # Build about page
    build_about_page(repo_root, config, template)

    # Build RSS and sitemap
    generate_rss(posts, config, repo_root)
    generate_sitemap(posts, config, repo_root)

    # Build GEO infrastructure: robots.txt + llms.txt
    generate_robots(config, repo_root)
    generate_llms_txt(posts, config, repo_root)

    # Ensure .nojekyll
    nojekyll = os.path.join(repo_root, ".nojekyll")
    if not os.path.exists(nojekyll):
        with open(nojekyll, "w") as f:
            pass

    check_ai_disclosure(repo_root)

    print("Build complete!")


def _generate_interest_wordcloud(interests, repo_root, config):
    """Generate a word cloud PNG from interest phrases. Returns relative path or None."""
    rel_path = "assets/img/interest-cloud.png"
    try:
        from wordcloud import WordCloud
    except ImportError:
        # Fall back to existing PNG if the library isn't available (e.g. CI runner)
        existing = os.path.join(repo_root, rel_path)
        if os.path.exists(existing):
            print("  wordcloud not installed, using existing cloud image")
            return rel_path
        print("  wordcloud not installed and no existing image, skipping cloud")
        return None

    # Build word frequencies from all interest phrases
    stop_words = {
        "the", "a", "an", "and", "or", "of", "in", "to", "for", "is", "it",
        "that", "this", "with", "on", "as", "at", "by", "from", "its", "vs",
    }
    word_counts = {}
    for interest in interests:
        words = re.findall(r"[a-zA-Z'-]+", interest.lower())
        for word in words:
            if word not in stop_words and len(word) > 2:
                word_counts[word] = word_counts.get(word, 0) + 1

    if not word_counts:
        return None

    colors = config.get("colors", {})
    bg_color = colors.get("bg_primary", "#0d1117")
    accent = colors.get("accent", "#c9a84c")

    # Generate color variants around the accent for visual variety
    def color_func(word, font_size, position, orientation, **kwargs):
        import random
        palette = [accent, colors.get("text_primary", "#e6d5b8"), colors.get("accent_hover", "#b8962f")]
        return random.choice(palette)

    wc = WordCloud(
        width=800,
        height=300,
        background_color=bg_color,
        color_func=color_func,
        max_words=80,
        prefer_horizontal=0.85,
        relative_scaling=0.6,
        margin=10,
    )
    wc.generate_from_frequencies(word_counts)

    img_dir = os.path.join(repo_root, "assets", "img")
    os.makedirs(img_dir, exist_ok=True)
    img_path = os.path.join(img_dir, "interest-cloud.png")
    wc.to_file(img_path)
    print(f"  Generated word cloud: {img_path}")
    return rel_path


def build_about_page(repo_root, config=None, template=None):
    """Build/rebuild the about page from soul.json and persona.json."""
    if config is None:
        config = load_config(repo_root)
    if template is None:
        template = load_template(repo_root)

    # Load soul for current interests
    soul_path = os.path.join(repo_root, "config", "soul.json")
    soul = {}
    if os.path.exists(soul_path):
        with open(soul_path, "r", encoding="utf-8") as f:
            soul = json.load(f)

    # Build about content
    base_url = config.get("base_url", "")
    about_parts = []
    about_parts.append(f'<div class="about-content">')

    # How this site works (AI disclosure), above everything else
    about_parts.append('<h2 id="how-this-site-works">How this site works</h2>')
    for para in config.get("ai_how_it_works", []):
        about_parts.append(f"<p>{html.escape(para)}</p>")

    # Portrait image
    portrait = config.get("about_portrait", "")
    if portrait:
        portrait_caption = html.escape(config.get("about_portrait_caption", config.get("author_name", "")))
        about_parts.append(f'<img src="{base_url}/{portrait}" alt="{portrait_caption}" class="about-portrait">')
        about_parts.append(f'<p class="portrait-caption">{portrait_caption}</p>')

    # Static about text from persona
    about_text = config.get("about_text", "")
    if about_text:
        for para in about_text.split("\n\n"):
            about_parts.append(f"<p>{para.strip()}</p>")

    # Dynamic interests from soul — word cloud image
    interests = soul.get("current_interests", [])
    if interests:
        about_parts.append("<h2>What I'm Exploring Lately</h2>")
        wc_path = _generate_interest_wordcloud(interests, repo_root, config)
        if wc_path:
            about_parts.append(f'<img src="{base_url}/{wc_path}" alt="Interest word cloud" class="interest-cloud">')
            about_parts.append('<style>.interest-cloud { max-width: 100%; border-radius: 8px; margin: 0.5rem 0 1.2rem; }</style>')

    # Developing opinions
    opinions = soul.get("developing_opinions", [])
    if opinions:
        about_parts.append("<h2>Developing Thoughts</h2>")
        about_parts.append("<ul>")
        for op in opinions:
            if isinstance(op, str):
                about_parts.append(f'<li>{op}</li>')
                continue
            about_parts.append(f'<li><strong>{op.get("topic", "")}</strong>: {op.get("stance", "")}</li>')
        about_parts.append("</ul>")

    # Blogroll
    blogroll = config.get("blogroll", [])
    if blogroll:
        about_parts.append("<h2>Friends &amp; Neighbors</h2>")
        about_parts.append("<ul>")
        for b in blogroll:
            about_parts.append(f'<li><a href="{b["url"]}">{b["name"]}</a> &mdash; {b.get("description", "")}</li>')
        about_parts.append("</ul>")

    about_parts.append("</div>")
    about_html = "\n".join(about_parts)

    about_base_url = config.get("base_url", "")
    page = render_page(template, config, "About", about_html,
                       f"About {config.get('site_name', '')}",
                       json_ld=build_json_ld(config, page_kind="page"),
                       canonical_url=f"{about_base_url}/about.html")
    with open(os.path.join(repo_root, "about.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("  Built about.html")


if __name__ == "__main__":
    import sys
    repo_root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    build_site(repo_root)
