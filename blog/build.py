#!/usr/bin/env python3
"""Build the blog from Markdown: posts/NAME.md -> NAME/index.html, the list of posts, the RSS feed and the "Blog" part of ../index.html.

A post starts with "key: value" lines (date, title.sk, title.en, summary.sk, summary.en, tech, cover), then the text
after the line "=== sk ===" and the same text after "=== en ===". Pictures are in NAME/. A post with "draft: yes" is skipped.
Markdown that works: ## heading, - list, **bold**, `code`, [text](link), ``` code block, ![description](picture.webp "caption").
Pictures on lines right below each other are placed side by side.
"""
import datetime as dt, html, os, re, struct

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://me.mhamrak.top"
MONTHS = ("januára februára marca apríla mája júna júla augusta septembra októbra novembra decembra".split(),
          "January February March April May June July August September October November December".split())
E = lambda s: html.escape(s, quote=True)
two = lambda sk, en, tag="span": f'<{tag} lang="sk">{sk}</{tag}><{tag} lang="en">{en}</{tag}>'


def date2(d): return two(f"{d.day}. {MONTHS[0][d.month - 1]} {d.year}", f"{d.day} {MONTHS[1][d.month - 1]} {d.year}")


def size(path):        # width and height of a WebP picture, so the page does not jump while loading
    b = open(path, "rb").read(30)
    if b[12:16] == b"VP8X": return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if b[12:16] == b"VP8L": n = struct.unpack("<I", b[21:25])[0]; return (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
    return tuple(x & 0x3FFF for x in struct.unpack("<HH", b[26:30]))


def inline(s):
    s = E(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|/[^)\s]*)\)", r'<a href="\2">\1</a>', s)
    return re.sub(r"(?<=[\s(])([aikosuvzAIKOSUVZ]) ", "\\1\u00a0", s)        # Slovak: no single letter at the end of a line


def body(text, name, first):
    out = []
    for block in re.split(r"\n{2,}(?=(?:[^`]|`(?!``)|```[^`]*```)*$)", text.strip()):
        lines = block.split("\n")
        if block.startswith("```"): out.append(f"<pre>{E(chr(10).join(lines[1:-1]))}</pre>")
        elif block.startswith("## "): out.append(f"<h2>{inline(block[3:])}</h2>")
        elif lines[0].startswith("- "): out.append("<ul>" + "".join(f"<li>{inline(x[2:])}</li>" for x in lines) + "</ul>")
        elif lines[0].startswith("!["):
            pics = []
            for x in lines:
                alt, src, cap = re.fullmatch(r'!\[([^\]]*)\]\(([\w.-]+)(?: "([^"]*)")?\)', x).groups()
                w, h = size(f"{HERE}/{name}/{src}")
                pics.append(f'<figure{" class=tall" if h > w else ""}><img src="{src}" alt="{E(alt)}" width="{w}" height="{h}"{"" if first else " loading=lazy"}>' + (f"<figcaption>{inline(cap)}</figcaption>" if cap else "") + "</figure>")
                first = False
            out.append(f'<div class="pics">{"".join(pics)}</div>' if len(pics) > 1 else pics[0])
        else: out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(out)


def load(name):
    raw = open(f"{HERE}/posts/{name}.md", encoding="utf-8").read()
    head, sk, en = re.split(r"^=== (?:sk|en) ===$", raw, flags=re.M)
    p = dict(re.findall(r"^([\w.]+): *(.+)$", head, re.M))
    p.update(name=name, date=dt.date.fromisoformat(p["date"]), sk=body(sk, name, True), en=body(en, name, True))
    return p


CSS = """
:root{--bg:#141617;--text:#f2f3f3;--soft:#a9aeb1;--line:#2d3133;--sun:#ffc928;--accent:#ffc928;color-scheme:dark}
:root[data-theme=light]{--bg:#fbfbfa;--text:#17191a;--soft:#555b5f;--line:#dcdfe0;--accent:#7d5800;color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:400 1.0625rem/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
html[lang=sk] [lang=en],html[lang=en] [lang=sk]{display:none}
a{color:inherit;text-underline-offset:.2em;text-decoration-color:var(--soft)}a:hover{text-decoration-color:var(--sun)}
:focus-visible{outline:2px solid var(--sun);outline-offset:4px}
h1,h2,p,figure{margin:0}
.wrap{max-width:68rem;margin:0 auto;padding-inline:clamp(1.25rem,4vw,2rem)}
header{border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:1rem;min-height:4rem}
.bar nav{display:flex;gap:1.4rem}
.bar nav a{padding:.6rem 0;font-size:.9688rem;color:var(--soft);text-decoration:none}.bar nav a:hover{color:var(--text)}
.tools{display:flex;gap:.5rem}
button{font:600 .875rem/1 inherit;font-family:inherit;color:var(--text);background:var(--bg);border:1px solid var(--line);border-radius:.5rem;width:2.75rem;height:2.75rem;padding:0;cursor:pointer;display:grid;place-items:center}
button:hover{border-color:var(--sun)}button svg{width:1rem;height:1rem}
main{padding-block:clamp(2.5rem,7vw,4.5rem) 4rem}
h1{max-width:20ch;font-size:clamp(2.25rem,6vw,3.75rem);line-height:1.05;letter-spacing:-.035em;font-weight:750}
.date{color:var(--soft)}
h1+.date{margin-top:1.25rem}
.sum{margin-top:1.25rem;max-width:46ch;font-size:1.25rem;line-height:1.5}
.tech{margin-top:.4rem;color:var(--accent);font-size:.9375rem;font-weight:550}
.text{margin-top:2.5rem}
.text>*+*{margin-top:1.15rem}
.text p,.text ul,.text pre{max-width:66ch}
.text h2{margin-top:3rem;font-size:1.625rem;line-height:1.2;letter-spacing:-.025em;font-weight:700}
.text ul{padding-left:1.2rem}.text li+li{margin-top:.5rem}.text li::marker{color:var(--accent)}
.text figure,.text .pics{margin-block:2rem}
.text .pics figure{margin:0}
.pics{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr));gap:1.5rem;max-width:44rem}
figure img{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:.75rem}
.tall{max-width:24rem}
figcaption{margin-top:.6rem;font-size:.9375rem;color:var(--soft)}
code,pre{font:500 .9em/1.6 ui-monospace,"SF Mono",Menlo,Consolas,monospace}
pre{overflow:auto;padding:1rem 1.2rem;border:1px solid var(--line);border-radius:.5rem}
.posts{list-style:none;margin:2.5rem 0 0;padding:0}
.posts li{display:grid;grid-template-columns:18rem 1fr;gap:1rem 2.5rem;padding-block:2rem;border-top:1px solid var(--line)}
.posts img{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:.5rem}
.posts h2{font-size:1.5rem;line-height:1.25;letter-spacing:-.02em}.posts h2 a{text-decoration:none}.posts h2 a:hover{text-decoration:underline;text-decoration-color:var(--sun)}
.posts p+p{margin-top:.5rem}
.next{margin-top:4rem;padding-top:1.5rem;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:.75rem 2rem}
@media (max-width:46rem){.posts li{grid-template-columns:1fr}}
@media print{header,.next{display:none}}
"""
JS = """
(function(){
  var d=document.documentElement,L=document.getElementById('lang'),T=document.title.split(' | ');
  function save(k,v){try{localStorage.setItem(k,v)}catch(e){}}
  function lang(l){d.lang=l;document.title=T[l==='sk'?0:1]+' – Michal Hamrák';L.textContent=l==='sk'?'EN':'SK';L.setAttribute('aria-label',l==='sk'?'Switch to English':'Prepnúť do slovenčiny')}
  var s;try{s=localStorage.getItem('lang')}catch(e){}
  lang(s==='sk'||s==='en'?s:/^(sk|cs)/i.test(navigator.language||'sk')?'sk':'en');
  L.onclick=function(){lang(d.lang==='sk'?'en':'sk');save('lang',d.lang)};
  document.getElementById('theme').onclick=function(){d.dataset.theme=d.dataset.theme==='dark'?'light':'dark';save('theme',d.dataset.theme)};
})();
"""


def page(url, title, desc, image, content, kind):
    return f"""<!DOCTYPE html>
<html lang="sk" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title[0])} | {E(title[1])}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{url}">
<meta property="og:title" content="{E(title[0])}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:type" content="{kind}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#141617">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Michal Hamrák – blog" href="/blog/feed.xml">
<script>try{{var t=localStorage.getItem('theme');document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme:light)').matches?'light':'dark')}}catch(e){{}}</script>
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap bar">
  <nav aria-label="Menu"><a href="/">{two("O mne", "About me")}</a><a href="/blog/">Blog</a></nav>
  <div class="tools"><button type="button" id="lang" aria-label="Switch to English">EN</button><button type="button" id="theme" aria-label="Svetlý alebo tmavý režim / Light or dark mode"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M8 1a7 7 0 0 1 0 14z" fill="currentColor"/></svg></button></div>
</div></header>
<main class="wrap">
{content}
</main>
<script>{JS}</script>
</body>
</html>
"""


def write(path, text):
    with open(path, "w", encoding="utf-8") as f: f.write(text)


posts = sorted((load(f[:-3]) for f in os.listdir(f"{HERE}/posts") if f.endswith(".md")), key=lambda p: (p["date"], p["name"]), reverse=True)
posts = [p for p in posts if p.get("draft") != "yes"]
T = lambda p, k: two(inline(p[k + ".sk"]), inline(p[k + ".en"]))

for p in posts:
    write(f"{HERE}/{p['name']}/index.html", page(f"/blog/{p['name']}/", (p["title.sk"], p["title.en"]), p["summary.sk"], f"/blog/{p['name']}/og.jpg", f"""<article>
<h1>{T(p, "title")}</h1>
<p class="date"><time datetime="{p['date']}">{date2(p['date'])}</time></p>
<p class="sum">{T(p, "summary")}</p>
<div class="text" lang="sk">
{p['sk']}
</div>
<div class="text" lang="en">
{p['en']}
</div>
</article>
<p class="next"><a href="/blog/">{two("Všetky články", "All posts")}</a></p>""", "article"))

rows = "\n".join(f"""<li><a href="/blog/{p['name']}/" tabindex="-1" aria-hidden="true"><img src="/blog/{p['name']}/{p['cover']}" alt="" width="{size(f"{HERE}/{p['name']}/{p['cover']}")[0]}" height="{size(f"{HERE}/{p['name']}/{p['cover']}")[1]}"></a><div><h2><a href="/blog/{p['name']}/">{T(p, "title")}</a></h2><p class="date">{date2(p['date'])}</p><p>{T(p, "summary")}</p><p class="tech">{E(p.get('tech', ''))}</p></div></li>""" for p in posts)
write(f"{HERE}/index.html", page("/blog/", ("Blog", "Blog"), "Články o veciach, ktoré si staviam a prevádzkujem.", "/og.jpg",
      f'<h1>Blog</h1>\n<p class="sum">{two("O veciach, ktoré si staviam a prevádzkujem, a ako fungujú.", "About the things I build and run, and how they work.")}</p>\n<ul class="posts">\n{rows}\n</ul>', "website"))

items = "".join(f"<item><title>{E(p['title.sk'])}</title><link>{SITE}/blog/{p['name']}/</link><guid>{SITE}/blog/{p['name']}/</guid><pubDate>{p['date']:%a, %d %b %Y} 08:00:00 +0100</pubDate><description>{E(p['summary.sk'])}</description></item>" for p in posts)
write(f"{HERE}/feed.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Michal Hamrák – blog</title><link>{SITE}/blog/</link><description>Články o veciach, ktoré si staviam a prevádzkujem.</description><language>sk</language>{items}</channel></rss>\n')

home = open(f"{HERE}/../index.html", encoding="utf-8").read()
new = "".join(f"""<li><p class="when">{date2(p['date'])}</p><div><h3><a href="/blog/{p['name']}/">{T(p, "title")}</a></h3><p class="desc">{T(p, "summary")}</p></div></li>""" for p in posts[:3])
home, n = re.subn(r"(<!-- posts -->).*?(<!-- /posts -->)", lambda m: m[1] + new + m[2], home, flags=re.S)
assert n == 1, "the marks <!-- posts --> are missing in index.html"
write(f"{HERE}/../index.html", home)
print(f"blog: {len(posts)} posts")
