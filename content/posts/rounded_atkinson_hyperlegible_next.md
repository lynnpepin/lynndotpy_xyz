+++
title = "Introducing a variation on a typeface: Atkinson Hyperlegible Next Rounded"
date = 2026-12-11
description = "Updating the style for my site, I wanted a hyperspecific font: A rounded Atkinson Hyperlegible. Some details here"

[taxonomies]
tags = ["post", "project", "web"]
+++

I took the excellent [Atkinson Hyperlegible Next](https://en.wikipedia.org/wiki/Atkinson_Hyperlegible) font from [the Braille Institute](https://www.brailleinstitute.org/freefont/) and used a script to round its corners to make it more like [Nunito](https://fonts.adobe.com/fonts/nunito). As of this post, I use this new typeface everywhere on this site.

{{ <image src="/posts/images/atkinson_round_comparison.svg" alt="The letter A in Atkinson Hyperlegible Next and in Atkinson Round, with a close-up of the bottom-left of the A and its crossbar, showing the rounded shape over a teal silhouette of the original." position="left" /> }}

You can [download the rounded variant of Atkinson Hyperlegible Next](https://github.com/lynnpepin/lynndotpy_xyz/tree/main/static/fonts/atkinson-round).

<!-- more -->

---

Before I get into motivation, here are all the links:

**[Atkinson Hyperlegible Next Rounded](https://github.com/lynnpepin/lynndotpy_xyz/tree/main/static/fonts/atkinson-round)**: Regular ([.ttf](/fonts/atkinson-round/AtkinsonRound-Regular.ttf), [.otf](/fonts/atkinson-round/AtkinsonRound-Regular.otf)), Italic ([.ttf](/fonts/atkinson-round/AtkinsonRound-Italic.ttf), [.otf](/fonts/atkinson-round/AtkinsonRound-Italic.otf)), Bold ([.ttf](/fonts/atkinson-round/AtkinsonRound-Bold.ttf), [.otf](/fonts/atkinson-round/AtkinsonRound-Bold.otf)), Bold Italic ([.ttf](/fonts/atkinson-round/AtkinsonRound-BoldItalic.ttf), [.otf](/fonts/atkinson-round/AtkinsonRound-BoldItalic.otf)). It installs as **Atkinson Round**.

**[Atkinson Hyperlegible Next Rounded Mono](https://github.com/lynnpepin/lynndotpy_xyz/tree/main/static/fonts/atkinson-round-mono)**: Regular ([.ttf](/fonts/atkinson-round-mono/AtkinsonRoundMono-Regular.ttf), [.otf](/fonts/atkinson-round-mono/AtkinsonRoundMono-Regular.otf)), Italic ([.ttf](/fonts/atkinson-round-mono/AtkinsonRoundMono-Italic.ttf), [.otf](/fonts/atkinson-round-mono/AtkinsonRoundMono-Italic.otf)), Bold ([.ttf](/fonts/atkinson-round-mono/AtkinsonRoundMono-Bold.ttf), [.otf](/fonts/atkinson-round-mono/AtkinsonRoundMono-Bold.otf)), Bold Italic ([.ttf](/fonts/atkinson-round-mono/AtkinsonRoundMono-BoldItalic.ttf), [.otf](/fonts/atkinson-round-mono/AtkinsonRoundMono-BoldItalic.otf)). It installs as **Atkinson Round Mono**.

---

In my writing, I am inspired by dyslexia-friendly style guides. In the early 2010s, I read a paper emphasizing **bullet points** and **formatting** to make writing more dyslexia-friendly. The 2018 report [*The Equifax Data Breach*](https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf) by the U.S. House Oversight committee was a masterclass in clear writing: I did not expect a stuffy government body to write so forward-thinking a paper where the Table of Contents doubled as a summary.

Bullet-point everything and Table-of-Contents-as-summary aren't suitable for short-form text like this, though. And such a writing style makes writing look more like slop. But I digress. The point is that I am always looking to make writing *more legible and easy-to-read*.

In 2008, I adopted a small caps "architectural lettering" handwriting style, eschewing my cursive education as soon as I could. Lettering and typefaces are an easy place to improve on readability "for free".

So, the [2011 OpenDyslexic font](https://en.wikipedia.org/wiki/OpenDyslexic) intrigued me, but... I just *don't like the font*. It strikes a funner tone than I'd like to give off and I personally find it harder to read. I respect its creator, [Abbie Gonzalez](https://abbiegonzalez.com/), very much, and she uses it on her site to good effect. But it simply isn't for me.

So, when [Atkinson Hyperlegible Next](https://en.wikipedia.org/wiki/Atkinson_Hyperlegible) hit in 2025, I was excited. It was ugly in all the *right ways*. The number 0 has that lovely diagonal, the letter I gets its distinguishing serifs, etc. I have no respect for typeface conventions when they sacrifice legibility, and I'm happy Atkinson Hyperlegible doesn't either.

But...

I *really* like two things:

- **Rounded** fonts, like [Nunito](https://fonts.adobe.com/fonts/nunito), or SF Compact Rounded. I think they look better at every size, and
- **Letterpressed** text using CSS shadows, giving the implication of engraved ink ([e.g.](https://css-tricks.com/almanac/properties/t/text-shadow/)), as was common in the 00s and early 2010s. In iOS, this constant is named `NSTextEffectLetterpressStyle`.

These work especially well together. Letterpressed ink is stamped by metal into the soft flesh of heavy paper, which naturally rebounds a bit, curving it. The rounded typeface better implies a letterpressed effect. And at high resolutions this effect simply _looks_ better without sharp angles which might break the illusion.

So... my dream font then was a rounded variant of Atkinson Hyperlegible Next. I tried my hand at this, and it promptly and permanently went on my back-burner TODO list. I simply could not do it. You won't be surprised to learn this was a "throw an LLM at it and see if it works" task. Sorry to my never-AI friends. My preferred LLM service did this better than I ever could and I'm *very* happy with the result.

The script it generated to convert the fonts is [`roundfont.py`](https://github.com/lynnpepin/lynndotpy_xyz/blob/main/tools/roundfont.py).

In keeping with the original license, both fonts are licensed under the [SIL Open Font License 1.1](/fonts/atkinson-round/OFL.txt).

