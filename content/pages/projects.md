+++
description = "Lynn Pepin's personal projects"
title = "lynn's projects"
path = "projects"
aliases = ["/work/", "/projects.html/"]

[extra]
og_image = "img/og/projects.jpg"
og_image_alt = "Lynn's projects: a dense list of project names and descriptions, starting with Demake86, JoeysBoard, and Reso"
+++



<!-- >  This is a dynamic list and may never be able to satisfy particular standards for completeness. You can help by adding [missing items](https://github.com/lynnpepin?tab=stars) with [reliable sources](https://github.com/lynnpepin). -->

This is a page largely chronicling my hobby-craft, extra-professional output, particularly interesting course projects, and so forth. My [professional career and academic publications are chronicled on my career page](@/pages/career.md).

## Featured projects



<div class="project-grid">
<a class="project-card" href="https://carrion.0xpossum.dev/demake86/"><img class="pixelated" src="/img/projects/demake86.webp" alt="DEMAKE86 title screen: pixel-art lettering reading 'Legally distinct action adventure platforming game set on a Meteoroid', over a cavernous alien level." loading="lazy" decoding="async"/><span class="project-card__body"><span class="project-card__title">Demake86</span><span class="project-card__text">An homage for Metroid's 40th anniversary made with absolutely no AI. A tiny Metroidvania, free, open source, playable in browser.</span></span></a>
<a class="project-card" href="https://joeysboard.app/"><img src="/img/projects/joeysboard.webp" alt="The JoeysBoard app icon, an opossum above a keyboard, next to two iPhone screenshots of the keyboard." loading="lazy" decoding="async"/><span class="project-card__body"><span class="project-card__title">JoeysBoard</span><span class="project-card__text">The iOS keyboard I've always wanted. No algorithmic nonsense, a number row, and long press punctuation.</span></span></a>
<a class="project-card" href="https://cara.app/opossumcarrion"><span class="card-media"><img src="/img/projects/cara/1_tetra_art_2_7.webp" alt="A ring of dark triangular shards over a golden desert lake, lit from behind by a glowing triangle." loading="lazy" decoding="async"/><span class="card-slides" aria-hidden="true"><span class="eager" style="--src: url(/img/projects/cara/2_eclipse.webp)"></span><span class="eager" style="--src: url(/img/projects/cara/3_interrobang.webp)"></span><span style="--src: url(/img/projects/cara/4_suit_varia.webp)"></span><span style="--src: url(/img/projects/cara/5_even_in_death.webp)"></span></span></span><span class="project-card__body"><span class="project-card__title">Art on Cara</span><span class="project-card__text">I've been a digital artist since I was 5; here's a small portfolio of recent works.</span></span></a>
<a class="project-card" href="https://resolang.dev/"><img class="pixelated contain" src="/posts/images/reso_logo.gif" alt="An image of a logo that looks almost like a circuit, blinking with the letters R E S O." loading="lazy" decoding="async"/><span class="project-card__body"><span class="project-card__title">Reso</span><span class="project-card__text">A visual logic circuit design language, compiler, and editor, with in-browser tooling.</span></span></a>
<a class="project-card project-card--wide" href="/career/#academic-research"><span class="project-card__body"><span class="project-card__title">Academic career, publications, and research</span><span class="project-card__text">From 2018-2022, I was a PhD student researcher under Prof. Fei Miao at the University of Connecticut. I was primarily a researcher in deep learning artificial intelligence, with an interest in cybersecurity and cyber-physical systems. <strong>Check out my publications and research!</strong></span></span></a>
</div>

<hr>
<!-- TODO Blog photo -->


<!-- Demake86, Data analysis and scraping in New Haven, rayhunter -->

## More projects

<!-- Slop link hidden for now:
<div class="project-grid">
<a class="project-card project-card--wide project-card--slop" href="/slop/"><span class="project-card__body"><span class="project-card__title">✨ Slop Projects ✨</span><span class="project-card__text">I have had so many ideas for side projects over the years, and so little time. I had the spare LLM tokens, and I wanted to learn the pitfalls one finds when vibe-coding, so why not? Click here to see projects I've made using LLMs to generate large portions of the code.</span></span></a>
</div>
-->

<!-- Each project has a <div class="project-section"> bubble. Keep blank lines inside so Markdown renders! -->

<div class="project-section">

## Demake86

{{ <image
  src="/img/projects/demake86_screenshot.webp"
  alt="A Demake86 gameplay screenshot: the orange-clad player in a dark pixel-art cavern, with green text reading 'E VIAL INJECTED'."
  position="center"
  style="width: 384px; image-rendering: pixelated;"
  href="https://carrion.0xpossum.dev/demake86/"
/> }}

[Demake86](https://carrion.0xpossum.dev/demake86/), 2024-2026. Demake86, or the Legally Distinct Action Adventure Platforming Game set on a Meteoroid, is a tiny Metroidvania which takes place in an 8^6-pixel meteoroid: 8×8 pixels per tile, 8×8 tiles per room, 8×8 rooms in the whole meteoroid. Can you beat it in 86 seconds?

Demake86 is a free and open-source tiny Metroidvania, made in homage to Metroid's 40th anniversary. A passion project made with absolutely no AI :)

- Watch [**the trailer on Vimeo**](https://vimeo.com/1215988276),
- Read more [on **the homepage**](https://carrion.0xpossum.dev/demake86/),
- or [**play it for free on Itch.io now**](https://opossumcarrion.itch.io/demake86)!

[Check out the source code here.](https://github.com/lynnpepin/demake86)

</div>

<div class="project-section">

## Reso

{{ <image
  src="/posts/images/reso_logo.gif"
  alt="An image of a logo that looks almost like a circuit, blinking with the letters R E S O."
  position="center"
  style=""
  href="https://resolang.dev/"
/> }}

[Resolang](https://github.com/lynnpepin/reso) (Python, 2018-2022) is a graph-automata circuit-programming language inspired by redstone and wireworld. It is Turing complete, but not very pretty to use.

[I updated and presented Reso for !!Con 2021](https://bangbangcon.com/2021/speakers.html#:~:text=off%20her%20skateboard.-,Lynn%20Pepin,-Making%20a%20pixel). See [an introduction to Reso from this era here](@/posts/reso_intro.md).

In 2024, I ported Reso to Rust (see [GitHub](https://github.com/resolang/reso), [website](https://resolang.dev/), [crates.io](https://crates.io/crates/reso)), with implementation and algorithmic improvements [yielding a 20,000x speedup](@/posts/reso_2023.md).

In 2026, Reso hit v0.1.0, with an algorithmic improvement to circuit-design ergonomics, and a huge improvement to accessibility and utility: You can now run [Reso in your browser](https://resolang.dev/), with a [web editor](https://resolang.dev/editor/) and everything!!

</div>

<div class="project-section">

## DIY static-site-generator

[My old blog engine](https://github.com/lynnpepin/diy-static-site-generator), 2020-2023, Python, HTML, CSS. Using Pandoc for the markdown-to-html heavy lifting, this was a quick-and-dirty static site generator! I started this in 2020 to learn basic web design. I like to think I made a minimal, lightweight, and nice looking static site. :) I've since moved this blog to Zola.

</div>


<!-- **Overwrite Reddit Comments**, 2019, Python. A script using [PRAW](https://praw.readthedocs.io/en/latest/) to facilitate mass-deleting Reddit comments.

<!-- TODO NLP photo -->

<!-- **NLP for automated testing**, 2017-2018, Python, Keras, spaCy. A senior design team project I completed UConn with other students. I worked as engineering team lead as we worked on a tool to process human-language testing instructions to automatable tests.

<!-- TODO -->

<!-- **Java Swift UI, CSE 2012** https://github.com/lynnpepin/cse2102 todo

<!-- TODO -->

<!-- **MIPS sim** https://github.com/lynnpepin/mips-simulator

<!-- TODO -->

<!-- **OS 161** https://github.com/lynnpepin/4300os161


<!-- TODO: Image, change credits to Lynn Pepin -->

<!-- **Bython** https://github.com/lynnpepin/bython -->

<!--  I contributed a major change to Bython, a Python preprocessor that translates curly brakcets into indentatioin. -->

<div class="project-section">

## 5095: Particle Swarm Network Simulator

{{ <image
  src="/img/projects/5095.gif"
  alt="A swarm of cyan particle drones circling with motion trails, with matrix visualizations in the corners."
  position="center"
  style="width: 450px;"
  href="https://github.com/lynnpepin/5095"
/> }}

[5095](https://github.com/lynnpepin/5095), 2022, course project. This is a toy simulator of networked particle drones communicating on a simulated wireless physical layer, measuring raw broadcast throughput.

</div>

<div class="project-section">

## Apocalypse Sirens: FOSS Trading Card Game

{{ <image
  src="/posts/images/sirens_proj.png"
  alt="A spread of Apocalypse Sirens trading cards with titles like 'Test Print', 'Cease and…' and 'Good Coffee'."
  position=""
  style=""
  href="https://github.com/lynnpepin/apocalypsesirens_full"
/> }}

**Apocalypse Sirens**, 2020, is a small GIMP Python (PythonFu) script to automate editing for a trading card game. The rules are forgotten and bad.

Modifying images by hand is a chore, especially when you have 60+ cards that follow the same structure. Scripting GIMP lets us automate most of this work.

[Check out the source code here.](https://github.com/lynnpepin/apocalypsesirens_full)

</div>

<div class="project-section">

## Godot Animal Crossing "rolling log" shader

{{ <image
  src="/posts/images/displacement_video_smol_optimized.gif"
  alt="A two-second clip showing a white figure navigating a green landscape, which is distorted so it appears to roll 'away' from the viewer."
  position="center"
  style=""
  href="https://github.com/lynnpepin/rollinglogshader"
/> }}

[Rolling Log "Animal Crossing" shader](https://github.com/lynnpepin/rollinglogshader), 2020, Godot 3. This is a vertex shader that recreates the "rolling log" effect that is popular in the Animal Crossing series. Watch as your planar world wraps itself over an invisible cylinder, and hangs as if cloth!

</div>

<div class="project-section">

## Natural Language Processing of Software Test Cases

2017-2018. I was the lead for this senior design project. Very constrained by resources and time, I helped invent hacks which are now mainstays of the AI boom, especially data synthesis, augmentation via permutation, and reinforcement learning with human feedback. [Read the 2018 delivered document here.](@/pages/sdp-cgi.md)

</div>

<div class="project-section">

## Cellular Automata

<div class="figure-row">
{{ <figure
  src="/posts/images/rgblife_med.gif"
  alt="A Conway's Game of Life-esque simulation, with three parties intermingling."
  position="center"
  style=""
  caption="RGBLife"
  href="https://github.com/lynnpepin/RGBLife"
/> }} {{ <figure
  src="/posts/images/brainbow_med.gif"
  alt="A Brian's Brain-esque automaton with three colored states, bouncing around."
  position="center"
  style=""
  caption="Brainbow"
  href="https://github.com/lynnpepin/brainbow"
/> }}
</div>


[RGBLife](https://github.com/lynnpepin/RGBLife) and [Brainbow](https://github.com/lynnpepin/brainbow), 2017-2018, Python. These are both cellular automata with four states (red, green, blue, and dead) with some neat behavior. By the way, I learned ["test-driven development"](https://en.wikipedia.org/wiki/Test-driven_development) (TDD) when working on these projects. I highly recommend TDD to anyone who hasn't tried it; it really improved the way I code. :)

</div>

---

## Miscellaneous Projects {#miscellaneous-projects}

<!-- Each item is a <div class="misc-item"> with a title line (links, *dates/tech*) and a text line. Keep the blank lines so the Markdown inside is rendered!! -->
<div class="misc-grid">

<div class="misc-item">

**Postmill contributions and community sysadmin** *2024-present*

In December 2026, I found, disclosed, and fixed an [XSS vulnerability](https://postmill.xyz/2026/12/18/markdown-preview-xss.html) in Postmill's post/comment preview system.

Before that, I made minor documentation and reporting contributions to [Postmill](https://codeberg.org/Postmill/Postmill), a FOSS Reddit-style link aggregator. In research, I've found numerous Postmill instances used by institutions including Microsoft, MIT, Carnegie Mellon, NYU, and more in multi-agent AI training arenas.

</div>

<!--
<div class="misc-item">

[Atkinson Hyperlegible Next Rounded](https://github.com/lynnpepin/lynndotpy_xyz/tree/main/static/fonts/atkinson-round) *2026*

A modification of the Atkinson Hyperlegible Next ([wikipedia](https://en.wikipedia.org/wiki/Atkinson_Hyperlegible#Atkinson_Hyperlegible_Next), [font](https://www.brailleinstitute.org/freefont/)) font, with round endings, made just for this site.

</div>
-->

<div class="misc-item">

**Cybersecurity communications and workshops** *2025-present, New Haven*

I hosted a small series of educational workshops in New Haven, virtually and in-person at Never Ending Books.

<!-- see esp. 2025-Mar-6 workshop -->

</div>

<div class="misc-item">

[Arbitration opt out templates](https://github.com/lynnpepin/arbitration-opt-out-templates) *2023-2025*

I maintained a small repository of templates to help people find and follow the opt-out procedures for arbitration clauses in Terms of Service.

</div>

<div class="misc-item">

[USB Mouse Wiggler](@/posts/mouse_wiggler_python.md) *2024*

Just what it says on the tin: I needed a mouse wiggler which I could trust with high certainty, and I had a Trinkey lying around.

</div>

<div class="misc-item">

[genuary2025](https://github.com/lynnpepin/genuary2025) and [genuary](https://github.com/lynnpepin/genuary) *2024-2025, Rust, Nannou, and Bevy*

Procedural art challenges for [Genuary](https://genuary.art/).

</div>

<div class="misc-item">

[reed-solomon-cli](https://github.com/lynnpepin/reed-solomon-cli) *2024*

A small CLI around the [reed-solomon crate](https://crates.io/crates/reed-solomon).

</div>

<div class="misc-item">

[rust_bin_lib_plus](https://github.com/lynnpepin/rust_bin_lib_plus) *2024*

"bin lib plus", a "starter template" for binary+library Rust projects.

</div>

<div class="misc-item">

[cli-tui-py](https://github.com/lynnpepin/cli-tui-py) *2023*

A Python "starter template" for CLI+TUI projects.

</div>

<!-- <div class="misc-item">

[Phantasm](https://github.com/lynnpepin/phantasm) *2022-2023*

A fantasy assembly language, written for education. v2 is on hold.

</div> -->

<div class="misc-item">

[VoxelNet](https://github.com/lynnpepin/voxelnet) implementation *2021-2022*

VoxelNet reimplementation in TensorFlow 2.0, Keras. This reimplementation was a study and motivated by issues with other implementations. This reimplementation emphasized code-quality, minimal non-TensorFlow dependencies, functional-programming approaches, reasonable default arguments, modularity (flat library over a deep system) and parameter transparency (fewer dicts-as-arguments; `params` and `args` are an antipattern). It's well made and documented, though some parts were left unfinished because of conflicting deadlines.

</div>

<div class="misc-item">

[CARLA spawnmap](https://github.com/lynnpepin/carla_spawnmap) *2022*

A utility for plotting maps and vehicle starting positions from the [CARLA autonomous vehicle simulator](https://carla.org/).

</div>

<div class="misc-item">

[Yodalist](https://github.com/lynnpepin/yodalist) *2021-2022*

A "Star Wars indexed" list, implemented in Python.

</div>

<div class="misc-item">

[CSE5520 data-visualization project](https://github.com/lynnpepin/cse5520) · [report](https://github.com/lynnpepin/cse5520/blob/main/report.pdf) *2021*

A small hosted data-vis project.

</div>

<div class="misc-item">

[Python Snippets](https://github.com/lynnpepin/some_snippets) *2019, Python (mostly)*

A small collection of mostly-Python snippets, tricks, or writeups. Sometimes for others' benefit, sometimes my own. Nothing too fancy here!

</div>

<div class="misc-item">

[RegionMapper](https://github.com/lynnpepin/Region-Mapper) *2018-2020*

For use in the Python version of [Reso](#reso).

</div>

<div class="misc-item">

**Smaller open source contributions**

* [Postmill](https://postmill.xyz/2026/12/18/markdown-preview-xss.html) *2026*: Found, disclosed, and fixed an XSS vulnerability in post and comment previews
* [Bevy website](https://github.com/bevyengine/bevy-website/pull/1603) *2024*: Light mode for the documentation (draft PR, [later finished by `doup`](https://github.com/bevyengine/bevy-website/pull/1771))
* [Helix](https://github.com/helix-editor/helix/pull/11356) *2024*: Documented a ulimit fix for integration test errors
* [oranda](https://github.com/axodotdev/oranda/pull/685) *2024*: Documentation fix
* [Postmill wiki](https://codeberg.org/Postmill/Postmill/wiki/Serving-Postmill-using-Docker-and-Caddy) *2024*: Wrote the guide to serving Postmill with Docker and Caddy
* [zola-theme-terminimal](https://github.com/pawroman/zola-theme-terminimal/pull/45) *2023*: Light and automatic light/dark color schemes
* [RetroHub](https://github.com/retrohub-org/retrohub/pull/43) *2022*: Designed the logo, [still in use](https://retrohub-org.github.io/)
* [weywot](https://github.com/spxak1/weywot/pull/6) *2022*: Typo fixes in the Pop!_OS dual-boot guide
* [OpenPCDet](https://github.com/open-mmlab/OpenPCDet/pull/436) *2021*: Fixed commands in the getting-started docs broken by trailing spaces
* [bibtex-python-package-citations](https://github.com/leonoverweel/bibtex-python-package-citations/pull/3) *2019*: Updated and added citations
* [CubicNoise](https://github.com/jobtalle/CubicNoise/pull/2) *2018*: Python 3 implementation
* [Bython](https://github.com/mathialo/bython/pull/9) *2017*: "python with braces" improvement which hooks into Python's tokenizer and AST ([plus docs](https://github.com/mathialo/bython/pull/10))
* [irssi](https://github.com/irssi/irssi/pull/731) *2017*: Clarified the autogen.sh error for a missing dependency

</div>

</div>

