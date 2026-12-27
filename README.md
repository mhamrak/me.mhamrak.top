# me.mhamrak.top

Source of my personal website: **https://me.mhamrak.top**

[![Michal Hamrák, Infrastructure Engineer](og.jpg)](https://me.mhamrak.top)

- One HTML file with inline CSS and JavaScript. No frameworks, no third-party requests.
- The [blog](https://me.mhamrak.top/blog/) is written in Markdown and turned into plain HTML by one small Python script.
- Slovak and English, light and dark theme, works without JavaScript except for the switches.
- The server rack and the small moving icons are plain SVG and CSS, and respect reduced-motion settings.
- Served by Nginx from my own server with a strict Content Security Policy.

| File | |
|---|---|
| `index.html` | the whole page |
| `blog/posts/` | blog posts in Markdown, both languages in one file |
| `blog/build.py` | makes the blog pages, the list of posts and the RSS feed |
| `photo.webp` | portrait |
| `og.jpg` | preview picture for shared links |
| `favicon.ico`, `apple-touch-icon.png` | icons |

Photo and texts © Michal Hamrák. Company logos belong to their owners.
