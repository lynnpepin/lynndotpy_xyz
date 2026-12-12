# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Personal blog/site for https://lynndotpy.dev, built with [Zola](https://www.getzola.org/) (static site generator, currently built with zola 0.23.x). There are no tests, linters, or package managers — Zola is the only dependency.

## Commands

- `zola serve` — local dev server with live reload
- `zola build` — render the site into `public/`
- `zola check` — build and validate internal/external links
- `./update_and_push.sh` — the author's publish flow: `zola build`, `git add .`, commit (prompts for message), push to both remotes (`gh` = GitHub, `gl` = GitLab), then `rsync` `public/` to `face:caddyroot/lynndotpy_xyz/public/` (what Caddy serves). No `--delete`: that server directory also holds hand-uploaded files not in git. **Never run it** — the author deploys manually.

**`public/` is committed.** The built output is tracked in git and deployed from there, so after changing content, templates, or Sass, run `zola build` so `public/` stays in sync with the sources.

**Git workflow:** after each update, commit (work on `main`) and push to both remotes: `git push gh main && git push gl main`. `main` has no upstream, so name the remote and branch. Prefer one commit per feature, with a rebuilt `public/` included or committed right after.

## Writing on the site

Ask the author before adding any Claude-written prose to the site (post text, page copy, card blurbs, headings, alt text, captions). Simple edits the author asks for are fine. Otherwise, propose the wording and wait for approval.

## Architecture

The Terminimal theme (fork of panr's Hugo "Terminal" theme) is **vendored directly at the repo root** rather than living under `themes/` — `templates/`, `sass/`, `static/`, `theme.toml`, `screenshot.png`, `LICENSE*`, and `README.md` all come from upstream and have been modified in place. `README.md` is the upstream theme's README, not documentation for this site; it's still the best reference for theme config options (`[extra]` keys, the `image`/`figure` shortcodes in `templates/components/`, menu config, etc.). `config_bak.toml` is the theme's original default config, kept for reference.

- **Content**: `content/posts/*.md` are blog posts (TOML `+++` front matter with `title`, `date`, and `[taxonomies] tags`). `content/posts/_index.md` is `transparent = true`, so posts appear on the root index, sorted by date. The root `content/_index.md` paginates 3 per page (`/`, `/page/N/`), and `/posts/` paginates 5 per page. `<!-- more -->` marks the summary break shown on the index — it's easy to forget (see git history). `content/pages/` holds about/projects/now/art/archive; its `_index.md` has `render = false`. Post images go in `content/posts/images/`.
- **Drafts/unpublished**: `content/posts/unlisted/template.md` is a starter template for new posts; top-level `unlisted/` (outside `content/`) holds drafts that Zola doesn't build.
- **Colors**: `config.toml` `extra.accent_color` selects `sass/color/<name>.scss`, loaded by `templates/partials/head.html` as `color/<name>.css`. The site uses the custom `lynn-flexoki` scheme: the earlier `lynn-paper` design rebuilt from the [Flexoki 2.0](https://stephango.com/flexoki) palette, where every color is a Flexoki swatch (`$fx-*` Sass variables at the top of the file), sometimes with alpha. Light mode is paper with red accents and cyan links; dark mode (`@mixin night`, via `prefers-color-scheme`) has a blue-950 page background, cards and bubbles in blue-950 lifted by 5% paper (`color-mix`), and red-400/cyan-400. It defines extra CSS variables the base Sass relies on (`--surface`, `--surface-2`, `--link`, `--link-hover`, `--emboss-hi/lo`, `--text-emboss`, `--gloss`, `--shadow-*`, `--on-accent`, `--background-glow-*`, `--academia-*`), so a different scheme must define them too. Text has a subtle letterpress `text-shadow`: a highlight 1px below and a fainter shadow 1px above. It comes in four weights: `--text-emboss-soft` (body, set on `body`), `--text-emboss-link` (links), `--text-emboss` (`strong`/`b` and a few labels), and `--text-emboss-heading` (`h1`–`h6`, including linked headings such as post titles). `--emboss-link-c`/`--emboss-link-top-c` are its two colors, reused as `drop-shadow`s on SVG icons. The base Sass falls back to no shadow if a scheme omits them, and `pre` blocks turn it off. The dark-mode `--gloss` and `--emboss-hi` are kept very faint on purpose, so bubbles and cards don't show a light band. It also sets the logo pill's `--logo-*` colors. `lynn-paper` (plus `lynn-paper-backup`) is the previous scheme, kept for reference. `lynn-auto*` are older still.
- **Menu**: `extra.menu_items` in `config.toml`, rendered by `templates/partials/menu_for.html` (styles in `sass/header.scss`). Besides `name`/`url`/`newtab`, an item can set `right = true` to push it to the right end of the row. It can also set `icon = "github"` to show only an inline SVG from `templates/partials/icons/`, in the link color with the link letterpress, with `name` as its `aria-label`/`title`. Icons are inline; nothing is loaded from external hosts.
- **Fonts**: body text is "Atkinson Round" (`static/fonts/atkinson-round/`, `@font-face` in `sass/main.scss`), a rounded derivative of Atkinson Hyperlegible Next generated by `tools/roundfont.py` (OFL; keep the renamed family and `OFL.txt`). Code uses "Atkinson Round Mono" (`static/fonts/atkinson-round-mono/`), the same treatment applied to Atkinson Hyperlegible Mono (pass the family name as `roundfont.py`'s 6th arg). That is the Next-generation mono: its upstream is googlefonts/atkinson-hyperlegible-next-mono, and its files are identical to google/fonts' `ofl/atkinsonhyperlegiblemono`. There is no separate "Next Mono" release, with Hack as fallback. Each font folder also holds downloadable full-glyph-set `.ttf` builds (the `.ttf` `roundfont.py` writes before subsetting to the web `.woff2`) and `.otf` builds converted from them by `tools/ttf2otf.py`. The site itself only loads the `.woff2` files.
- **Components**: `templates/components/*.html` output is re-parsed as Markdown, so keep it on unindented lines with no blank lines or it renders as a code block (this broke figcaptions before).
- **Math**: `extra.katex = true` makes `templates/index.html` include `templates/partials/katex.html`, which loads the vendored KaTeX from `static/katex/` and auto-renders `$...$` / `$$...$$` site-wide. Apart from the small hash-preserving redirect script in `templates/internal/alias.html`, this is the site's only JavaScript.
- **Feeds/tags**: Atom feed (`atom.xml`) and a `tags` taxonomy (`templates/tags/`) are enabled.
- **Legacy URLs**: the site migrated from a DIY SSG at lynndotpy.xyz; `aliases` in front matter keep old URLs (e.g. `/about.html`, `/posts/index.html`) working — preserve them when editing pages.

- **Projects and career pages** (`content/pages/projects.md` at `/projects/`, `content/pages/career.md` at `/career/`; `/work/` and `/projects.html` redirect to projects via `aliases`, and `templates/internal/alias.html` sends old `/work/#professional-experience` / `#academic-research` links to career; the SDP/CGI write-up `content/pages/sdp-cgi.md` is at `/career/sdp-cgi/`). Projects: Featured cards (raw HTML `project-card`s), then one `<div class="project-section">` bubble per project sorted by completion date (newest first), then Miscellaneous Projects. Career: intro blurb, a Professional Experience `timeline` (newest first), and Academic Career (`#academic-research`: papers plus a few course/research projects) as `misc-item` bubbles. Bubble bodies are Markdown, so keep the blank lines inside each `<div>`. Publication details (venue, pages, date, authors) come from http://feimiao.org/publications.html; list all authors with the author's name in bold.

`TODOS.md` is the author's personal backlog of site features and post ideas.
