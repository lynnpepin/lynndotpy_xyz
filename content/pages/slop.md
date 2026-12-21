+++
title = "Slop"
path = "slop"
+++

Vibecoding is an important part of one's portfolio in 2027, I have spare LLM credits, and I have over a decade of backlogged projects I want to get done, already in helpful Markdown format. What's not to love about that? I thought I might as well share some of the more interesting products of this work.

<!-- Each project has a <div class="project-section"> bubble, like /projects/. Keep blank lines inside so Markdown renders! -->

<div class="project-section">

# Whetstone

{{ <image
  src="/img/projects/slop/whetstone.webp"
  alt="The Whetstone home page in dark mode: a short description of the daily problem sets, then collapsible sections for Elementary Mathematics and Further Mathematics."
  position="center"
  style=""
  href="https://whetstone.lynndotpy.dev/"
/> }}

*[Daily math practice for the dulling college graduate.](https://whetstone.lynndotpy.dev/)*

After graduating college, I felt my hard-earned skills slipping away. But maintaining them meant hoarding a small treasure of textbooks, whose problem sets were hardly inexhaustible. Daily math-practice sites are sticky and jiggly (I prefer something static and simple), and they tend to target the lower end of K-12. *Whetstone* is my TODO

</div>

<div class="project-section">

# Octave theory of time and aging

{{ <image
  src="/img/projects/slop/octaves.webp"
  alt="Two number lines of ages from 1 to 64 years. On the top, linear one, ages 1, 2, 4, and 8 crowd together at the left. Curves connect each age to the bottom line, measured in octaves, where they are evenly spaced."
  position="center"
  style=""
/> }}

*Octaves, steps, and cents as perceptually-linear measurements of age and time.*

When I was 15 years old, nearing on 16, I had the idea that age might be better measured by *maturity*, which grows sub-linearly. This is not a unique observation: A 60 year old is not much more experienced or wiser than a 50 year old, but a 10 year old is fantastically more than a newborn. With how much natural phenomena is perceived logarithmically, it is only sensible age is too. **Octave theory** replaces decades, years, and days with octaves, steps, and cents, and provides a way of discussing perceptually-linear expanses of time across age.

</div>

<div class="project-section">

# Digital ocarina

{{ <image
  src="/img/projects/slop/ocarina.webp"
  alt="An orange clay ocarina with ten finger holes, with a few music notes drifting off a staff beside it."
  position="center"
  style=""
/> }}

*A small Bevy game around an embeddable acoustic model of an ocarina.*

In 2019, I found myself procrastinating on PhD studies by wondering how one might model an ocarina, digitally. A twelve-hole ocarina can play a 21 note range from A4 to F6, but has $2^{12} = 4096$ fingerings, not counting half fingerings. While studying the acoustics of the ocarina, I ended up deriving an optimization problem, for which brute-forcing generated many scales. My procrastination ended there.

</div>

<div class="project-section">

# Tones

{{ <image
  src="/img/projects/slop/tones.webp"
  alt="Four small piano keyboards stacked in pastel bands, each with a different pattern of black and white keys per octave."
  position="center"
  style=""
/> }}

*A piano for every possible scale.*

In 2019, I found myself procrastinating on my procrastinating (see above). In a Python terminal, I wrote a script which brute-force searched over a few choices of integer- and non-integer octaves in just-intonation (integer-ratio). I didn't even save that code, but I made a few half-hearted Jupyter notebooks afterward. This project describes the musical scale as an optimization problem, describes the 12-tone chromatic scale as one such solution to it, and then presents _all the other solutions_. I'm so happy to FINALLY get this out of my head.

</div>
