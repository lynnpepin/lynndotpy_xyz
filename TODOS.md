
# NEW TODOS

- [ ] Revise every post
   - [ ] Add description
   - [ ] Mark posts with math (`katex = true` in `[extra]`?) and load KaTeX only on those, not site-wide
   - [ ] Fix dead links (`zola check`, 2026-12-12; ignore 403/429s and strudel.cc `#` anchors, those are bot-blocking/false alarms):
      - [ ] career: github.com/lynnpepin/tdpcapsnet and github.com/lynnpepin/sdp-cgi (404, renamed or private?)
      - [ ] 2023_eoy_wiwo: github.com/lynnpepin/reso-rust/.../src/regionmap.rs (404)
      - [ ] mouse_wiggler_python: CircuitPython 9.0.x `neopixel_write` docs (404)
      - [ ] i_love_helix_editor: lunarvim.org (site down)
      - [ ] 2024_retrospective: opensource.axo.dev oranda and cargo-dist (site down)
      - [ ] zed_is_easy_to_build: Zed macOS docs `#troubleshooting` anchor gone
      - [ ] recommendations: Wikipedia Blender `#Release_history` anchor gone

- [ ] Homepage / post-list link previews: `templates/posts.html` (used by `/`, `/page/N/`, `/posts/`) has its own `<head>` without `partials/open_graph.html` or `partials/katex.html`, so those pages have no description/OpenGraph tags and math in summaries isn't rendered. Fix: include both partials, and give `content/_index.md` a `description` (needs wording).

# OLD TODOS

- [ ] Smaller font; ET-Book

- [ ] Monospace font

- [ ] Go through old TODOs

---

Stack:
- [ ] "Test your internal SMTP"
-
- [ ] Add KaTeX, footnotes to Terminimal


Major features:
- [ ] Gallery view
  - [ ] Make thumbnails + reasonable res for art
  - [ ] Upload art. Pleroma?
  - [ ] No hotlinking
- [ ] ~~Stop using Hack font?~~ (nevermind)
- [ ] Add KaTeX to Terminimal?
- [ ] interactivity?
  - [ ] "like" button? comment box? discourse? viewcounter?
- [ ] PP. (Nothing but logs!!)
- [ ] Paginate
- [ ] Only load KaTeX with a perp-page env var. (Adds ~100KiB!)


Update content:
- [ ] Rolling log shader post
  - [ ] Upload Godot demo
- [ ] Reso contents
- [ ] Network simulator
- [ ] cli-tui-py
  - Philosophy: CLI args and interactive TUIs should be one and the same
  - Provide a demo? (How to package so people can use it?)
- [ ] rust bin lib plus
  - Philosophy: I want my libraries to also provide a CLI exposing their functionality
  - Plus: I want an interactive CLI if flags are not set
- [ ] New art on each post
- [ ] Creating your Python grimoire
  - lynnkit.py
  - ooo.py
  - `some_snippets`

Silly CSS stuff:
- [ ] Random accent each load?

Art:
- [ ] Opossum raven art
- [ ] self photo
- [ ] discord arbitration
- [ ] things i read
- [ ] python phone

- [x] titles should work

Do projects:
- [ ] notanaasm
- [ ] arbitration opt out as a service
- [ ] privacy label hall of shame
- [ ] voxelnet reimplementation



Contributions:
- RetroHub icon
- Terminimal theme
- Bython preprocessor
- IRSSI readme
- Internet of Production
- Old: Pre-GMS GameMaker
- bibtex python package citations
- Academic writings

Finished posts:
- [ ] Python main-main 

Posts:
- [ ] Make a project post for all projects, with tags
- [ ] All Security Obscurity
- [ ] Feeld analysis
- [ ] Apple password analysis
- [ ] Adjusted world wheel
- [ ] My Fastmail + IWN setup
  - Why I went
    - Gmail -> Protonmail -> Tutanota
    - Gmail -> Nextcloud -> Fastmail CardDAV, CalDAV
    - Keep -> Nextcloud Notes -> Obsidian and Dav (reminders)
    - Drive -> StackEdit -> Nextcloud Notes -> Obsidian
- [ ] Reading blogpost
  - Braiding Sweetgrass
  - Before Me
  - Moth Monster
- [ ] RIP DIY SSG 2020-2023
- [ ] octaves of life
- [ ] Fixed hamming-weight construction
- [ ] Some toy floating-points
- [ ] retones
- [ ] stop pretending manpages are good
  - dense, no examples, assumes other knowledge people might not have
  - alphabetical flags useful for reference, not for learning.
    - no culture valuing order of importance
  - less: "opposite of more"
    - "opposite of more" is about as inaccurate as it can get
    - description doesn't explain *what* `less` is, except in relation to `more` and `vi`
    - `man more` gives `file perusal filter for vrt viewing`, but on macos, `more` is aliased to `less`
- [ ] Implementing the Library of Babel
  - Integer index to/from content with invertible injection
    - Choose one that looks random: Bit substitution
  - "X results" for search easy
- [ ] Some Phone Things The Boomers Know And Care About
  - A lot of fellow youngins think of boomers as completely tech illiterate
  - It's unfair to throw away any consideration we have for people just because they dare to reach out to us for help sometimes.
  - Some things "Boomers" (and Gen X) have complained about, despite being obstensibly not tech literate:
    - Lightning when everything is on USB C
    - New iPhones with no bezels or home buttons
    - Loss of CD drives
    - Subscription services
    - Windows 11
- [ ] Programming languages worth learning and why
  - All of these are likely to remain relevant
  - Python:
    - Interpreted and interactive; scripting which can run anywhere
    - Hella tools, "2nd best at everything"
  - Javascript:
    - Never going away
    - Learning pure vanilla JS will serve you no matter what framework-of-the-week is out there
    - Interpreter available on most machines, even locked down ones
    - not That Bad
  - Rust:
    - Fast
    - More widely supported than your typical New Language
    - Tied with WASM and web tech, likely to stay relevant for a long long time
  - C:
    - Still relevant, still written
    - Very close analogy to what's happening on the bare metal
    - If you study DS&A, you should do it through C
- [ ] Minimal base64 encoded 1x1 transparent pixels    
- [ ] Things which worked for me in CS
  - Already using Linux and Git and knowing Python.
  - Doing coursework in advance over a summer.
  - Speccing heavily into the languages used in the course.
  - No alcohol. 
- circuit playground ball bearing
- "selfhosting guide"
  - choose a domain name provider (iwantmyname)
  - choose a vps provider (digitalocean, linode, iwantmyname)
  - secure your distro (ssh, updates)
  - set up caddy and ssl
  - choose software
    - static? wordpress? something else?
    - etc
  - publish and use RSS 

---

COMPLETE:

Major features:
- [x] Get hosting
- [x] Fix all links
- [x] Fork terminimal and create light themes
- [x] Liberapay
- [x] KaTeX

Update content:
- [x] Sorting in linear time graph
- [x] `main-main` pattern

Fixes:
- [x] Fix through and fix all links
- [x] Fix all LaTeX

Other / Old:
- [x] Blog index homepage
- [x] Fix images
- [x] Copy about
- [x] Cleanup / remove archive
- [x] Copy projects
- [x] Remove Zola intro stuff
- [x] Favicon
- [x] Make sure old URLs still work:
  - [x] https://lynndotpy.xyz/projects.html
  - [x] https://lynndotpy.xyz/about.html
  - [x] https://lynndotpy.xyz/index.html
  - [x] https://lynndotpy.xyz/posts/discord_optout_2023.html (etc)
    - [x] Posts are under `/posts/post_title/` but no redirect (yet) for `/posts/post_title.html`.
