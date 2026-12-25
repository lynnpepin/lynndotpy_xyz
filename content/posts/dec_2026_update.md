+++
title = "A December 2026 update from me: Reso web editor, arbitration templates, and my experiences with 'vibecoding'."
date = 2026-12-24
description = "A retrospective on December projects. New Reso web editor, new arbitration template site, and some personal thoughts on the experience of vibecoding."

[taxonomies]
tags = ["post", "blog", "meta", "reso", "legal"]

[extra]
mermaid = true
+++

> **tldr**: This post is a retrospective on December projects, and some personal thoughts on the experience of vibecoding. I've started embracing LLMs to finish some side-projects and other years-old backburner projects. I now have a [slop section](https://lynndotpy.dev/slop/) dedicated to listing projects written with heavy LLM-aided development. These include:
> 
> - The [web editor for Reso](https://resolang.dev/), putting my (non-AI) bitmap logic language into an accessible in-browser GUI app,
> - [Arbitration Be Gone](https://arbitration.lynndotpy.dev/), taking my [2023 arbitration-opt-out-templates](https://github.com/lynnpepin/arbitration-opt-out-templates) to a much more accessible place,
> - I updated the style of this site and [introduced a custom font](https://lynndotpy.dev/posts/rounded-atkinson-hyperlegible-next/) for style and legibility.
> - I also updated the [Projects](https://lynndotpy.dev/projects/) and [Career](https://lynndotpy.dev/career/) pages to more accurately reflect the output of my career.
> - As well as some projects coming soon: An [iOS keyboard](https://joeysboard.app/) that doesn't suck, a microtonal scale solver and playground, a tool for measuring perceived durations in octaves, and an ultimate tic-tac-toe app.
> 
> This post ends with a small journal describing my experience slowly embracing LLMs for these kinds of uses.

More below:

<!-- more -->

## On LLMs:

The writing has been on the wall, LLMs are changing how software is produced, *forever*. I guess I gotta face the music eventually. Even the ever-shrinking never-AI crowd must contend with this new world. I  used to be in this crowd, until I realized, say, I hated the iOS keyboard or forced arbitration clauses _more_ than I hated LLMs. In lieu of the phrase vibecoding, I call this "spite driven development".

But I get ahead of myself. We're in an inflection point, and it feels like the old way of producing art is slipping out of our hands, like sand in our fingers. This is why it was important for me to finish and publish [Demake86 in 2026](https://lynndotpy.dev/posts/demake86/) using absolutely no AI. I wanted to bring one public, personal project *to 100%* the traditional way.

While I found LLMs useful as far back as the earliest offerings in 2022, I've long resisted them, for their already-well-discussed ethical and quality concerns. But, as I finish my sabbatical, I am looking at an employment market which demands experience with LLMs. There is now a professional onus to have a portfolio of slop.

Further, in my regular experiments, I found that the current offerings are now remarkably useful. So it was an easy choice: Kill two birds with one stone, throw my spare tokens at projects that have been on my backburner.

So, there is now a new section to my site, appropriately called [Slop](https://lynndotpy.dev/slop/). These are my projects that came from my backburner, ideas I've had kicking around in my head forever, which weren't really worth finishing, or were too laborious to finish while also fulfilling the obligations in my life.

## [Reso](https://resolang.dev/), finally in the browser

I first started toying with the idea of Reso in 2015, and I implemented it in 2018, with a [major revision for BangBangCon!! in 2021](https://lynndotpy.dev/posts/reso-intro/) and a [rewrite in Rust in 2024](https://lynndotpy.dev/posts/reso-2023/).

But Reso had remained shackled to the command line. This is onerous for anyone to use, especially those stuck on Windows, and completely inaccessible for those using iOS devices. Reso was always meant to be a toy for experimenting with digital logic.

So at the end of 2026, in embracing the slop, [I put Reso on the web](https://resolang.dev/). Reso is now running under Wasm, a change to its circuit region mapping to make wiring easier to do, and with a dedicated editor and component library, and replete with examples. On one hand, I feel as if I've desecrated something special to me. On the other hand, I'm happy I can actually *show off my fun language* and get it in the hands of people.

## [Arbitration opt-out-templates](https://arbitration.lynndotpy.dev/), finally in a useful format

In 2023, I [started up a repository of "arbitration opt out templates"](https://github.com/lynnpepin/arbitration-opt-out-templates) as part of my personal crusade against these evil clauses. But this never got very far, and it stayed out of date.

It's onerous and laborious for an individual to opt out of these arbitration clauses as they come, and it's just not possible for an individual to keep up.

While LLM companies largely serve the interests of capital, and help to exacerbate the shifting of power towards those with capital, we've seen them be briefly useful to reverse this flow of power, such as the short-lived [Reverse Engineer Anything](https://www.404media.co/reverse-engineer-anything-is-the-new-wild-west-of-ai/) movement that was quickly [shot down by corporate LLM providers](https://www.404media.co/reverse-engineer-anything-ai-companies-crack-down-on-the-coolest-thing-people-were-doing-with-ai/). Nobody should rely on these companies perpetually providing uncensored access to their "frontier models". Even now, December 2026, Anthropic and OpenAI are both facing backlash for overbearing model censorship.

Already, sites like Amazon block automated access to their Terms of Service page, while sites like ExpressVPN go so far as to obfuscate their email address from scrapers and bots. Even with heavy LLM use, this took a lot of manual effort just to get it to this place.

I don't know how long [my new Arbitration-Be-Gone tool](https://arbitration.lynndotpy.dev/) can last, but I hope it's useful while it does.

## New style, new me

I wrote already about [Atkinson Hyperlegible Next - Rounded](https://lynndotpy.dev/posts/rounded-atkinson-hyperlegible-next/), a variation on an existing typeface I am now using on this site. This was part of a larger reworking of the style on this blog. This is something I've done every few years since I started this blog in 2020.

Since 2020, I'd been toying with the color scheme on this site. The [first iteration of this blog](https://web.archive.org/web/20210220010844/https://lynndotpy.xyz/) used orange on black. I found myself torn between fun colors, like I had in [2023](https://web.archive.org/web/20230410174219/https://lynndotpy.xyz/), an academic typesetting of black-ink on white-paper [a-la Tufte CSS](https://edwardtufte.github.io/tufte-css/#), or a "hacker aesthetic" a-la [oxide.computer](https://oxide.computer/) of off-RGBCYM colors, giving terminal hues.

Since 2016, I've been drawn to perceptually linear color spaces on displays, casually tracking the research that led to Oklab. My favorite palette has been Kepano's [Flexoki](https://stephango.com/flexoki). I loved the feeling of ink pressed into paper, the feeling of math, but also a desire for "fun colors" that communicate I'm not beholden to the aesthetic of austerity. These values all coexist, and the Flexoki palette provided a great constraint for this. These ideas marinated until a visit to a friend's apartment, brimming from floor to ceiling with vintage artwork, gave me the final bit of inspiration I needed. This, with my love for web design of 2010 (static sites, but those replete with letterpressed effects and gradients) gave me my answer.

I cautiously employed LLMs here, and the speed of iteration really helped me settle down on a design I felt comfortable with. (It also helps that it found bugs along the way, and helped me proofread my posts. I was amazed by how many mistakes my posts had.)

I really like my new site :)

## New CV, also new me

Despite having a decade of constant hard work under my belt, this website has been very scant. I simply haven't kept up - embarrassing for me! This is one bit of professional housekeeping I've failed to keep up with.

But I've been using Markdown for over ten years, and it's paying dividends. I had a notetaking process for my "Main CV", an accounting of absolutely everything I'd done. It works like this:

1. Collate **read-only** sources, like university transcripts, which go into my CV
2. Create a "Main CV" of *absolutely everything*.
3. **Write-only** sources are updated with *some* of the information from my Main CV. For example, I wouldn't include recognitions I achieved in high school, even though those are still in my Main CV.
4. **Looped sources** are both read-and-write. When I update my LinkedIn, I would do well to update my Main CV, as well as other Looped sources, as well as Write-only sources.

```mermaid
flowchart LR
    ro["Read-only sources (transcript, etc)"] -->|read| master[("Main CV")]
    master -->|write| looped["Looped sources (LinkedIn, etc)"]
    looped -->|write|master
    master -->|write| out["Output sources (Resume PDF, etc)"]
```

Being that this process was already well documented, handles only information about me I want to be public, and is just a bunch of *labor* of managing text files, I found this to be a super useful application of LLMs.

The end result is that my [Projects page](https://lynndotpy.dev/projects/) and new [Career page](https://lynndotpy.dev/career/) contain a *much* more thorough accounting of the work I've produced. Given your average slop-pumping grifter might call themself an "AI researcher" nowadays, it's helpful to point to my publications in real journals in affiliation with a university.

## Coming soon: More slop, I guess

I've got some other projects I'm working on with LLM use. An [iOS keyboard](https://joeysboard.app/) that doesn't suck (in review), a digital ocarina toy, a microtonal scale solver and playground (following ~2019 work which formulates scales as an optimization problem to be solved by search), a tool for measuring age and durations in perceptual octaves, and a little game.

## Side note - Some thoughts on vibecoding in EOY 2026

Hate to say it, but I started exploring vibecoding sincerely in November of this year. I found macOS just too busted, onerous, and feature-incomplete to use compared to Linux, but I wasn't ready to jump ship to a vibecoded Asahi-fork. Claude helped me find noSwoosh and LinearMouse (as Google search blocks me and Kagi and DuckDuckGo are not so useful), but it also helped me generate a macOS Stopwatch widget I'd been missing.

My frustrations with iOS's selection of keyboards led me to create [JoeysBoard](https://joeysboard.app). While not exactly vibecoded, I did use LLMs more heavily for its development than any of my pre-AI work. At that point, I decided to try to see if I could hit 100% of my Claude usage.

In doing so, I was astounded that it could produce several complete-albeit-vapid Godot games from one prompt, a complete UltimateTicTacToe app with bots, and even halfway decent MIDI music. It took a lot of "slop" to try and hit that 100%.

Then, Anthropic gave me a free usage reset, then a usage reset with a 2x usage allotment. I think Anthropic wants to keep one hooked (and they're afraid of losing users to other providers).

I am perpetually surprised by the pace of development, though. I guess this is something one can expect if on an exponential curve of progress. The code vibecoding produces is fantastically poor quality, but that might change by this time next month. But even then, how much does human maintenance matter for most applications?

Vibecoding is not a way to create large projects in need of maintenance. Isolated apps without a database or separate services seem like a good application for vibecoding. Vibecoding, at least right now, seems to work only for the "leaves" of the tree of software dependencies.

## And some predictions

People rightfully point out that LLMs will struggle to produce art, and can only rehash existing content. But from my perspective, every gamer older than 25 is yearning for whatever their favorite game was when they were 10 years old. So, a prediction: **By end-of-year 2028, it will be commonplace to play AI-generated games**. Halo fans will have a buffet of games just like Halo 3, Animal Crossing fans will have a buffet of games just like Animal Crossing, etc.

With software being increasingly cheap, Anthropic recently releasing their [vibecode a widget](https://claude.com/resources/articles/make-widgets) tool, etc., it will become increasingly easy to replace one annoying piece of software with a vibecoded clone which fits the user's preferences. Either this, or existing offerings lock down their existing users in more onerous ways. So I think, **by EOY 2030, UI/UX customizability will be required to keep one's moat**. This is not true in general (where will Apple users jump ship to?). This one might be more optimistic.
