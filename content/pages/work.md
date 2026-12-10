+++
title = "lynn's work"
path = "work"
aliases = ["/projects/", "/projects.html/"]
+++



<!-- >  This is a dynamic list and may never be able to satisfy particular standards for completeness. You can help by adding [missing items](https://github.com/lynnpepin?tab=stars) with [reliable sources](https://github.com/lynnpepin). -->

I've been a working professional in various capacities since 2015. I've been a STEM tutor, a PhD student researcher in artificial intelligence as applied to cybersecurity, a GPU server system administrator for my lab, a full-stack software engineer, and I've developed interactive virtual submarine training simulations in Godot.

In my free time, I get up to variety of digital art and works. I enjoy 3D modeling with Blender, videogame development (GameMaker 2006-2014, Godot since 2016), Linux, and self-hosting and community system administration.

# Featured

<div class="project-grid">
<a class="project-card" href="https://carrion.0xpossum.dev/demake86/"><img class="pixelated" src="/img/projects/demake86.webp" alt="DEMAKE86 title screen: pixel-art lettering reading 'Legally distinct action adventure platforming game set on a Meteoroid', over a cavernous alien level." loading="lazy" decoding="async"/><span class="project-card__body"><span class="project-card__title">Demake86</span><span class="project-card__text">An homage for Metroid's 40th anniversary made with absolutely no AI. A tiny Metroidvania, free, open source, playable in browser.</span></span></a>
<a class="project-card" href="https://joeysboard.app/"><img src="/img/projects/joeysboard.webp" alt="The JoeysBoard app icon, an opossum above a keyboard, next to two iPhone screenshots of the keyboard." loading="lazy" decoding="async"/><span class="project-card__body"><span class="project-card__title">JoeysBoard</span><span class="project-card__text">The iOS keyboard I've always wanted. No algorithmic nonsense, a number row, and long press punctuation.</span></span></a>
<a class="project-card" href="https://cara.app/opossumcarrion"><span class="card-media"><img src="/img/projects/cara/1_tetra_art_2_7.webp" alt="A ring of dark triangular shards over a golden desert lake, lit from behind by a glowing triangle." loading="lazy" decoding="async"/><span class="card-slides" aria-hidden="true"><span class="eager" style="--src: url(/img/projects/cara/2_eclipse.webp)"></span><span class="eager" style="--src: url(/img/projects/cara/3_interrobang.webp)"></span><span style="--src: url(/img/projects/cara/4_suit_varia.webp)"></span><span style="--src: url(/img/projects/cara/5_even_in_death.webp)"></span></span></span><span class="project-card__body"><span class="project-card__title">Art on Cara</span><span class="project-card__text">I've been a digital artist since I was 5; here's a small portfolio of recent works.</span></span></a>
<a class="project-card" href="https://resolang.dev/"><img class="pixelated contain" src="/posts/images/reso_logo.gif" alt="An image of a logo that looks almost like a circuit, blinking with the letters R E S O." loading="lazy" decoding="async"/><span class="project-card__body"><span class="project-card__title">Reso</span><span class="project-card__text">A visual logic circuit design language, compiler, and editor, with in-browser tooling.</span></span></a>
<a class="project-card project-card--wide" href="#academic-research"><span class="project-card__body"><span class="project-card__title">Artificial intelligence academic career, publications, and research</span><span class="project-card__text">From 2018-2022, I was a PhD student researcher under Prof. Fei Miao at the University of Connecticut. I was primarily a researcher in deep learning artificial intelligence, with an interest in cybersecurity and cyber-physical systems.</span></span></a>
<a class="project-card project-card--jump" href="#miscellaneous-projects"><span class="project-card__body"><span class="project-card__title">Jump to misc projects</span></span></a>
<a class="project-card project-card--jump" href="#professional-experience"><span class="project-card__body"><span class="project-card__title">Jump to professional timeline</span></span></a>
</div>

<hr>
<!-- TODO Blog photo -->


<!-- Demake86, Data analysis and scraping in New Haven, rayhunter -->

# Projects

<!-- Each project has a <div class="project-section"> bubble. Keep blank lines inside so Markdown renders! -->

<div class="project-section">

# Demake86

{{ <image
  src="/img/projects/demake86_screenshot.webp"
  alt="A Demake86 gameplay screenshot: the orange-clad player in a dark pixel-art cavern, with green text reading 'E VIAL INJECTED'."
  position="center"
  style="width: 384px; image-rendering: pixelated;"
/> }}

[Demake86](https://carrion.0xpossum.dev/demake86/), 2024-2026. Demake86, or the Legally Distinct Action Adventure Platforming Game set on a Meteoroid, is a tiny Metroidvania which takes place in a 8^6 pixel meteoroid: 8×8 pixels per tile, 8×8 tiles per room, 8×8 rooms in the whole meteoroid. Can you beat it in 86 seconds?

Demake86 is free and open-source, tiny Metroidvania, made in homage for Metroid's 40th anniversary. A passion project made with absolutely no AI :)

- Watch [**the trailer on Vimeo**](https://vimeo.com/1215988276),
- Read more [on **the homepage**](https://carrion.0xpossum.dev/demake86/),
- or [**play it for free on Itch.io now**](https://opossumcarrion.itch.io/demake86)!

[Check out the source code here.](https://github.com/lynnpepin/demake86)

</div>

<div class="project-section">

# Resolang v1

{{ <image
  src="/posts/images/reso_logo.gif"
  alt="An image of a logo that looks almost like a circuit, blinking with the letters R E S O."
  position="center"
  style=""
/> }}

[Resolang](https://github.com/lynnpepin/reso) (Python, 2018-2026) is a graph-automata circuit-programming language inspired by redstone and wireworld. It is Turing complete, but not very pretty to use.

[I updated and presented Reso for !!Con 2021](https://bangbangcon.com/2021/speakers.html#:~:text=off%20her%20skateboard.-,Lynn%20Pepin,-Making%20a%20pixel).

In 2024, I ported Reso to Rust (see [GitHub](https://github.com/resolang/reso), [website](https://resolang.dev/), [crates.io](https://crates.io/crates/reso)), with implementation and algorithmic improvements [yielding a 20,000x speedup](https://lynndotpy.dev/posts/reso-2023/).

See [an introduction to Reso here](@/posts/reso_intro.md), or [play with Reso in your browser](https://resolang.dev/), now with a [web editor](https://resolang.dev/editor/).

</div>

<div class="project-section">

# DIY static-site-generator

[My old blog engine](https://github.com/lynnpepin/diy-static-site-generator), 2020-2023, Python, HTML, CSS. Using Pandoc for the real work, this was a quick-and-dirty static site generator! I started this in 2020 to learn basic web design. I like to think I made a minimal, lightweight, and nice looking static site. :) I've since moved this blog to Zola.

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

# 5095: Particle Swarm Network Simulator

{{ <image
  src="/img/projects/5095.gif"
  alt="A swarm of cyan particle drones circling with motion trails, with matrix visualizations in the corners."
  position="center"
  style="width: 450px;"
/> }}

[5095](https://github.com/lynnpepin/5095), 2022, course project. This is a toy simulator of networked particle drones communicating on a simulated wireless physical layer, measuring raw broadcast throughput.

</div>

<div class="project-section">

# Apocalypse Sirens: FOSS Trading Card Game

{{ <image
  src="/posts/images/sirens_proj.png"
  alt="A spread of Apocalypse Sirens trading cards with titles like 'Test Print', 'Cease and…' and 'Good Coffee'."
  position=""
  style=""
/> }}

**Apocalypse Sirens**, 2020, is a small GIMP Python (PythonFu) script to automate editing for a trading card game. The rules are forgotten and bad.

Modifying images by hand is a chore, especially when you have 60+ cards that follow the same structure. Scripting GIMP lets us automate most of this work.

[Check out the source code here.](https://github.com/lynnpepin/apocalypsesirens_full)

</div>

<div class="project-section">

# Godot Animal Crossing "rolling log" shader

{{ <image
  src="/posts/images/displacement_video_smol_optimized.gif"
  alt="A two-second clip showing a white figure navigating a green landscape, which is distorted so it appears to roll 'away' from the viewer."
  position="center"
  style=""
/> }}

[Rolling Log "Animal Crossing" shader](https://github.com/lynnpepin/rollinglogshader), 2020, Godot 3. This is a vertex shader that recreates the "rolling log" effect that is popular in the Animal Crossing series. Watch as your planar world wraps itself over an invisible cylinder, and hangs as if cloth!

</div>

<div class="project-section">

# Cellular Automata

<div class="figure-row">
{{ <figure
  src="/posts/images/rgblife_med.gif"
  alt="A conways-game-of-life esque simulation, with three parties intermingling."
  position="center"
  style=""
  caption="RGBLife"
/> }} {{ <figure
  src="/posts/images/brainbow_med.gif"
  alt="A brians-brain esque automata with three colored states, bouncing around."
  position="center"
  style=""
  caption="Brainbow"
/> }}
</div>


[RGBLife](https://github.com/lynnpepin/RGBLife) and [Brainbow](https://github.com/lynnpepin/brainbow), 2017-2018, Python. These are both cellular automata with four states (red, green, blue, and dead) with some neat behavior. By the way, I learned ["test-driven development"](https://en.wikipedia.org/wiki/Test-driven_development) (TDD) when working on these projects. I highly recommend TDD to anyone who hasn't tried it, it really improved the way I code. :)

</div>

---

# Miscellaneous Projects {#miscellaneous-projects}

<!-- Each item is a <div class="misc-item"> with a title line (links, *dates/tech*) and a text line. Keep the blank lines so the Markdown inside is rendered!! -->
<div class="misc-grid">

<div class="misc-item">

**Postmill contributions and community sysadmin** *2024-present*

I have made minor documentation and reporting contributions to [Postmill](https://codeberg.org/Postmill/Postmill), a FOSS Reddit-style link aggregator. This work is used by institutions including Microsoft, MIT, Carnegie Mellon, NYU, and more in multi-agent AI training arenas.

</div>

<!--
<div class="misc-item">

[Atkinson Hyperlegible Next Rounded](https://github.com/lynnpepin/lynndotpy_xyz/tree/main/static/fonts/atkinson-round) *2026*

A modification of the Atkinson Hyperlegible Next ([wikipedia](https://en.wikipedia.org/wiki/Atkinson_Hyperlegible#Atkinson_Hyperlegible_Next), [font](https://www.brailleinstitute.org/freefont/)) font, with round endings, made just for this site.

</div>
-->

<div class="misc-item">

**Cybersecurity communications and workshops**, *2025-ongoing, New Haven*

I hosted a small series of educational workshops in New Haven, virtually and in-person at Never Ending books.

<!-- see esp. 2025-Mar-6 workshop -->

</div>

<div class="misc-item">

[Arbitration opt out templates](https://github.com/lynnpepin/arbitration-opt-out-templates) *2023-2025*

I maintained a small repository of templates to help people find and follow the opt-out procedures for arbitration clauses in Terms of Service.

</div>

<div class="misc-item">

[USB Mouse Wiggler](https://lynndotpy.dev/posts/mouse-wiggler-python/) *2024*

Just what it says on the tin, I needed a mouse wiggler which I could trust with high certainty, and I had a Trinkey laying around.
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

[cli-tui-py](https://github.com/lynnpepin/cli-tui-py)

A Python "starter template" for CLI+TUI projects.

</div>

<!-- <div class="misc-item">

[Phantasm](https://github.com/lynnpepin/phantasm) *2022-2023*

A fantasy assembly language, written for education. v2 is on hold.

</div> -->

<div class="misc-item">

[VoxelNet](https://github.com/lynnpepin/voxelnet) implementation *2021-2022*

VoxelNet reimplementation in TensorFlow 2.0, Keras. This reimplementation was a study and motivated by issues with other implementations. This reimplementation emphasized code-quality, minimal non-TensorFlow dependencies, functional-programming approaches, reasonable default arguments, modularity (flat library over a deep system) and parameter transparency (fewer dicts-as-arguments; `params` and `args` are an antipattern). It's well made and documented, albeit mostly complete per conflicting deadlines.

</div>

<div class="misc-item">

[Python Snippets](https://github.com/lynnpepin/some_snippets) *2019, Python (mostly)*

A small collection of mostly-Python snippets, tricks, or writeups. Sometimes for others' benefit, sometimes my own. Nothing too fancy here!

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

[RegionMapper](https://github.com/lynnpepin/Region-Mapper) *2018-2020*

For use in [Reso v1](#resolang-v1).

</div>

<div class="misc-item">

**Smaller open source contributions**

* [Bython](https://github.com/lynnpepin/bython) *2017*: "python with braces" improvement which hooks into Python's tokenizer and AST
* [irssi](https://github.com/lynnpepin/irssi) *2017*: Documentation contribution

</div>

</div>

---

# Professional Experience {#professional-experience}

<!-- Timeline ordered by most recent. Each entry is a misc-item with a title line (**role, org** *dates*) and the description. Again, keep blank lines!! -->
<div class="timeline">

<div class="milestone">

**November 2026-present**: Development of [JoeysBoard](https://joeysboard.app/) for iOS.

</div>

<div class="misc-item">

**Sabbatical** *2026*

I took the opportunity to build [Demake86](https://carrion.0xpossum.dev/demake86/), travel to places I've never been before, visit family and loved ones, and to hike new-to-me peaks.

</div>

<div class="misc-item">

**Full-stack software engineer, Solventum** *May 2022 - November 2025*

Solventum (formerly 3M Health Care). I was a member of Team Foundation Services. I was responsible for full-stack software lifecycle and deployments for internal services used throughout the company. I was also responsible for data analysis, monitoring, and reconciliation for inconsistencies between on-prem databases as we brought customers onto our cloud offerings.

Some projects I worked on were porting our core administration service from a Windows-only .NET 6 deployment to Docker on Linux; *Sentinel*, a Go tool unifying our database reconciliation and monitoring; a Rust parity-test suite comparing our legacy and ported REST APIs; and a custom fuzzy string matcher for reconciling hospital names across databases.

</div>

<div class="milestone">

**2024**: **M.S. in Computer Science & Engineering.** Graduated from the University of Connecticut School of Engineering.

</div>

<div class="milestone">

**2022**: Took a leave of absence from the PhD program and artificial intelligence research to pursue industry.

</div>

<div class="misc-item">

**PhD student researcher and graduate assistant, University of Connecticut** *2018-2022*

Under Prof. Fei Miao. See [academic publications below](#academic-research). I was also a TA for graduate-level machine learning courses as well as a freshman-level course following the [SICP textbook](https://en.wikipedia.org/wiki/Structure_and_Interpretation_of_Computer_Programs).

- TA for CSE 5819: Graduate level Introduction to Machine Learning, covering traditional methods through modern deep learning artificial intelligence.
- TA for CSE 1729: Introduction to Principles of Programming, a freshman-level course following the [SICP textbook](https://en.wikipedia.org/wiki/Structure_and_Interpretation_of_Computer_Programs)

</div>

<div class="milestone">

**2018**: **B.S.E. in Computer Science & Engineering, minor in Math.** Graduated *summa cum laude* from the University of Connecticut School of Engineering, GPA 3.98.

</div>

<div class="misc-item">

**Software Engineer Intern, Electric Boat** *Summer 2016, Summer 2017, Winter 2017-2018*

I worked on Virginia Ship Control, and successfully completed numerous projects relating to the engineering and design of VR training sims for Virginia Ship Control System, using Blender and Godot. I integrated with 1990s backend sub firmware (C++, C, Ada, OpenGL). I also built companion GUI apps (Qt Creator/QML, C++, CSS, JavaScript) and custom RHEL kickstarts to deploy the sim on x86 SBCs.

</div>

<div class="misc-item">

**Tutor, University of Connecticut** *2015-2018*

I worked professionally as a tutor for the University of Connecticut, focusing on math, chemistry, and physics.

</div>

<div class="milestone">

**2014**: Graduated valedictorian from Grasso Technical High School, Computer-Aided Drafting and Design.

</div>

</div>

---

<div class="academia">

# Academic Career {#academic-research}

<!-- More bubbles. One <div class="pub"> per publication (title line with *venue, pages, date*, then authors with my name in bold), then the description. Related versions of one work share a bubble. Note to self, again, keep the blank lines or you'll mess up your Markdown rendering -->
<div class="misc-grid">

<div class="year-divider">2023</div>

<div class="misc-item">

<div class="pub">

[A Multi-Agent Reinforcement Learning Approach for Safe and Efficient Behavior Planning of Connected Autonomous Vehicles](https://arxiv.org/pdf/2003.04371) *IEEE Transactions on Intelligent Transportation Systems, 25(5): 3654–3670, December 2023*

Songyang Han, Shanglin Zhou, **Lynn Pepin**, Jiangwei Wang, Caiwen Ding, Jie Fu, and Fei Miao

</div>

I was responsible for the design of CARLA simulator experiments, the Linux GPU AI server system administration, and much of the AI experimental design (neural network reinforcement learning architecture and training).

</div>

<div class="misc-item">

<div class="pub">

[Surrogate Lagrangian Relaxation: A Path to Retrain-free Deep Neural Network Pruning](https://dl.acm.org/doi/10.1145/3624476) *ACM Transactions on Design Automation of Electronic Systems (TODAES), September 2023*

Shanglin Zhou, Mikhail Bragin, Deniz Gurevin, **Lynn Pepin**, Fei Miao, and Caiwen Ding

</div>

<div class="pub">

[Enabling Retrain-free Deep Neural Network Pruning using Surrogate Lagrangian Relaxation](https://www.ijcai.org/proceedings/2021/344) *International Joint Conference on Artificial Intelligence (IJCAI), pp. 2497–2504, August 2021*

Deniz Gurevin, Mikhail Bragin, Caiwen Ding, Shanglin Zhou, **Lynn Pepin**, Bingbing Li, and Fei Miao

</div>

A neural network weight-pruning method that improved on the state of the art in both accuracy and compression, achieving 15% better accuracy and a 9.5x model compression ratio. I was responsible for AI experimental design, architecture, and training.

</div>

<div class="misc-item">

<div class="pub">

[Data-Driven Distributionally Robust Electric Vehicle Balancing for Autonomous Mobility-on-Demand Systems under Demand and Supply Uncertainties](https://arxiv.org/pdf/2211.13797) *IEEE Transactions on Intelligent Transportation Systems, 24(5): 5199–5215, May 2023*

Sihong He, Zhili Zhang, Shuo Han, **Lynn Pepin**, Guang Wang, Desheng Zhang, John Stankovic, and Fei Miao

</div>

<div class="pub">

[Data-Driven Distributionally Robust Electric Vehicle Balancing for Mobility-on-Demand Systems under Demand and Supply Uncertainties](https://ieeexplore.ieee.org/document/9341481) *IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), pp. 2165–2172, October 2020*

Sihong He, **Lynn Pepin**, Guang Wang, Desheng Zhang, and Fei Miao

</div>

Responsible for AI experimental design (neural network based prediction model and training setup).

</div>

<div class="misc-item">

<div class="pub">

[Shared Information-Based Safe and Efficient Behavior Planning for Connected Autonomous Vehicles](https://arxiv.org/abs/2302.04321) *DCAA Workshop at the 37th AAAI Conference on Artificial Intelligence (Best Paper Award), 2023*

Songyang Han, Shanglin Zhou, Jiangwei Wang, **Lynn Pepin**, Jie Fu, Caiwen Ding, and Fei Miao

</div>

Reinforcement learning for autonomous vehicle behavior planning using information shared vehicle-to-vehicle (V2V). Responsible for CARLA experimental design, technical design, and AI experimental design (data collection and normalization, neural network training and architecture).

</div>

<div class="year-divider">2022</div>

<div class="misc-item">

<div class="pub">

[Botnets Breaking Transformers: Localization of Power Botnet Attacks Against the Distribution Grid](https://arxiv.org/pdf/2203.10158) *arXiv preprint, 2022*

**Lynn Pepin**, Lizhi Wang, Jiangwei Wang, Songyang Han, Pranav Pishawikar, Amir Herzberg, Peng Zhang, and Fei Miao

</div>

The design and implementation of a stealthy "power botnet" attack allowing overseas hackers to silently and expensively degrade power infrastructure by compromising consumer devices, simulated with RTDS. This paper also presents a deep-learning, AI-based solution enabling power grid operators to detect and locate compromised devices even with only aggregate-level reporting.

</div>

<div class="year-divider">2021</div>

<div class="misc-item">

<div class="pub">

[Data-Driven Distributionally Robust Vehicle Balancing for Mobility on Demand Systems](https://dl.acm.org/doi/10.1145/3418287) *ACM Transactions on Cyber-Physical Systems (TCPS), 5(2): Article 17, January 2021*

Fei Miao, Sihong He, **Lynn Pepin**, Shuo Han, Abdeltawab M. Hendawi, Mohamed E. Khalefa, John A. Stankovic, and George J. Pappas

</div>

Responsible for AI experimental design (neural network based prediction model and training setup).

</div>

<div class="year-divider">2020</div>

<div class="misc-item">

<div class="pub">

[A game-theoretic security framework for quantum cryptography: Performance analysis and application](https://link.springer.com/article/10.1007/s11128-020-02861-9) *Quantum Information Processing, 19(10): Article 349, September 2020; reviewer (not a co-author)*

Songyang Han, Walter O. Krawec, and Fei Miao

</div>

I helped in reviewing and revising this work prior to publication.

</div>

<div class="misc-item">

**Conditional PassGANs** *2020, unpublished*

Improvement on PassGAN for state-of-the-art password cracking by improving neural candidate suggestion by utilizing a conditional GAN architecture. GANs were the dominant model for generative AI at the time. The conditional architecture was near SOTA, but we did not publish for lack of resources and time.

</div>

<div class="year-divider">2019</div>

<div class="misc-item">

<div class="pub">

[Securing Power Distribution Grid Against Power Botnet Attacks](https://par.nsf.gov/servlets/purl/10181657) *IEEE Power & Energy Society General Meeting (PESGM), pp. 1–5, August 2019, for NSF*

Lizhi Wang, **Lynn Pepin**, Yan Li, Fei Miao, Amir Herzberg, Peng Zhang, and Christopher Leigh

</div>

Design and OpenDSS simulation of power botnet attacks against the distribution grid, as well as a proposed AI (deep learning neural network) design for detecting these attacks.

</div>

<div class="misc-item">

[Pepperoni](https://github.com/lynnpepin/pepperoni-reinforcement) *2019*

Bridge design using reinforcement learning and finite element methods, utilizing OpenAI Gym (now Farama Gymnasium). Applied deep learning course project in collaboration with mechanical engineers.

</div>

<div class="misc-item">

[Depresjon](https://github.com/lynnpepin/depresjon-classification) *2019*

Depression classification using Neural ODEs. Course project.

</div>

<div class="misc-item">

[torchdiffeq](https://github.com/lynnpepin/torchdiffeq) *2019*

Latent-space experiments with neural ODEs. We created a small dataset of unique shapes with the task of interpolation and extrapolation. Neural ODEs were superior to RNNs, which were still one of the dominant sequential architecture classes of the era.

</div>

<div class="year-divider">2018</div>

<div class="misc-item">

<div class="pub">

[STDN](https://github.com/lynnpepin/STDN) *2018, unpublished*

</div>

<div class="pub">

[3D Spatio-Temporal Capsule Networks for Traffic Demand Prediction](https://github.com/lynnpepin/tdpcapsnet) *2018, unpublished*

</div>

Extending spatial-temporal dynamics network with 3D capsulenets for traffic demand prediction. Included bespoke 3D Capsule Networks implementation. While novel work which provided useful new technology, I failed to beat SotA and so we did not pursue further work.

</div>

<div class="misc-item">

[NYC Dataset Processing](https://github.com/lynnpepin/NYCDatasetProcessing) *May 2018*

Widely used data-preprocessing library for the NYC taxi traffic dataset, for use in spatial-temporal traffic demand analysis and prediction work. Emphasis on code quality and documentation made this library a stand-out in otherwise dire academia.

</div>

<div class="misc-item">

[Natural Language Processing of Software Test Cases](https://github.com/lynnpepin/sdp-cgi) *2017-2018*

Senior design project; I was the chief architect, lead, engineer, and documentation author. In addition to this work, I hosted educational workshops to upskill my team and impart Python lessons and catch us up on the state of neural network design and training.

I helped invent "hacks" which would go on to be mainstays of the AI boom of the 2020s: Dataset synthesis and augmentation via permutation, and reinforcement learning with human-feedback to train the models live and eke out improvement on performance.

As students, we only had weak laptops to train and run inference on. We utilized SpaCy for NLP preprocessing of test cases, allowing for extremely efficient representations suitable for training tiny neural networks. Work done in relation with CGI, Inc. Read more [here](@/pages/sdp-cgi.md).

</div>

</div>

</div>

<!--## Language Experience

TODO

Python: Most recent

Mostly for coursework: Java: 

Only for coursework: SML, Scheme (Dr. Racket, taught it!), more todo

## TODO
