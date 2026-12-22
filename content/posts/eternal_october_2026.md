+++
title = "It might be December, but October 2026 will never end, huh"
date = 2026-12-02
description = "The year 2026 was an emotional rollercoaster regarding advances in AI, and October and November represented tipping points. This isn't a technical post, it's a feelings post. Things feel electric right now, more inside."

[taxonomies]
tags = ["post", "blog", "security"]
+++

Hi, this post was written hastily. It's not a technical post. This is a blogpost about the emotional turmoil of the AI-driven cybersecurity era of late 2026, and the foreboding of what is to come.

I feel stressed right now, and I wanted to chronicle this moment in time.

<!-- more -->

I spent some time as a cybersecurity researcher and AI researcher. Since 2018 or so, I was very aware that there is a theoretical risk that anyone with a laptop and an internet connection, if they could find the magic string of characters, could hack the planet and cause worldwide armageddon overnight, causing the events of [Leave the World Behind (2020)](https://en.wikipedia.org/wiki/Leave_the_World_Behind_(novel)).

The "genius hacker with a million 0days" fear ranked below, say, a giant meteor hitting the earth, or nuclear war. That'd be silly. But in 2026, we saw the theoretical concerns of AI-driven vulnerability discovery come true.

The same number of human defenders had a much higher caseload to deal with. LLMs allowed people without the time, knowledge, or skills to be able to reverse engineer exploits from patches when they wouldn't have been able to otherwise. And longstanding 0days just kept popping up. Everyone will remember php2shell, but that bombshell came *after* the eMudhra private-key-is-four thing earlier that same day.

## I started selfhosting seriously in 2019 as a longtime Linux user in an effort to completely degoogle

I started selfhosting seriously in 2019, and while it has paid dividends for me, I became aware over the years that "set it and forget it" was a fantasy. No amount of tooling can change the fact that selfhosting means being a sysadmin, and being a sysadmin means having responsibilities and chores. But for years, it was a normal churn. Your LTS is out of date, you need to fix your dependencies, Docker promises to fix these woes for you, you need to patch this security exploit, etc.

I took up a new selfhosting gig when a beloved internet forum of mine went down in 2024. It was a Heroku app which mostly worked, until a botched forced PostgreSQL migration killed the site in ways the sysadmins didn't know how to fix. I found myself manually fixing a broken Postgres dump and hosting the forum on a proper VPS.

I didn't mind the selfhosting, I actually enjoy it. I certainly don't regret taking on these responsibilities. I have most of my regrets from choosing not to selfhost. When I went with MelonCube in ~2021, I thought it would lighten my load. It was cheaper and less maintenance, I thought. That was until they pushed a control plane update which, on top of being a cosmetic travesty, also deleted my commands, disabled my whitelist, and deleted my backups, allowing griefers to irreparably destroy my world.

MelonCube's forced and atrocious migration was around ~Jan 2025, and was the last time I'd been burned by forgoing selfhosting.


## December 2019, I felt foreboding about Covid much like I feel foreboding now.

The last time I felt this degree of foreboding was in the time spanning from December 2019 through February 2020.

I forget all the details. Somewhere, I think on Hacker News, I read about the mysterious flu in Wuhan, and its potential to become the pandemic people worried SARS was going to be. Over the coming months, it spread, trackers started appearing, and professors of mine started plainly anticipating a total shift in the global economy.

I felt more uncertainty than I ever had in my life. What if the entire global economy shut down? What do I stock up on? What do I not?

We don't talk about this much any more. Everyone accepts and understands that 2020 was probably the most transformative year most people alive today have experienced.

So far, at least.

## August 2026, I was offline for a week, an unimaginable luxury now

On August 6th, I released a passion project of mine called [Demake86](https://opossumcarrion.itch.io/demake86). I spent over a year crunching hard on it on and off, with the most extreme crunch in the months leading up to release. It was very stressful.

I immediately went on a string of travel, including a vacation where I was not on my phone or internet at all. I was completely offline.

Doesn't that sound lovely? To spend a week offline?

So now, December 2nd 2026, I wonder when the opportunity will arise again.

## Black October 2026 turned me into a doomscroller

October 2026 is when I became a doomscroller. I check my phone with frequency now, and for good reason. I never know when I'll need to take down a server or run a patch. I'm happy to have a terminal from my phone.

We call this "Black October". It came to a boil a month later in November 2026. For posterity, I need to paint a picture:

1. Before 2026, we had math problems like the "Unique Games Conjecture", "Matrix multiplication theoretical runtime", and the "Riemann Hypothesis". These are among the questions most of us thought would never get solved.
2. The AI-cybersecurity rumor mill had been spot on, and has reliably forecasted 0days like php2shell which required immediate action on my part.
3. The AI-maths rumor mill had also been spot on, with my math academia people reliably rumoring about what was about to drop.
4. The AI-maths rumor mill suggested that the math questions on which cryptography (and so internet security) rely were about to be the latest slate of maths to be proven.

Maybe you're reading this in 2027 when this is quaint, old news. Just a few months prior, I was feeling dire over maths like the Unique Games Conjecture being proven, and Terence Tao was predicting the Riemann Hypothesis might get broken open and proven as early as 2050 (which was still considered fantastically early in October 2026. It would have been a ludicrous prediction even in October 2025).

## And then November 2026 saw our biggest math questions shattered and rumors that cryptography was soon to follow.

So, questions like "is there a polytime integer factorization algorithm" or "is P=NP" were on the table to be solved at any moment. As I'm writing this, it feels like these could drop at any second.

So, leading up to the US Thanksgiving holiday, the rumor mill suggested that integer factorization and the discrete log were broken. The context was of multiple outages across multiple services, including Apple, Microsoft, and the third ever FAA nationwide ground stop. At first blush people blamed this on botched AI integrations, but it seemed more likely this was the result of rushed cryptographic patches.

So the question is: What did they know? Why were they moving *this fast* to update their infrastructure? What is coming that the big tech companies know about that we don't know?

On November 25th, trustworthy (or, at the time) voice in quantum and cryptography, Scott Aaronson, put out a blogpost with the uncharacteristic title [HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT](https://scottaaronson.blog/?p=10379) on the matter. Soon after, the [Cryptography Incident Review Group](https://cirg.org/) was formed with nothing but a "forthcoming statement".

What the CIRG announced on November 30th was ultimately a nothingburger. I wondered if the hype was about the scarier result, or if they released that nothingburger to change the narrative and prevent panic.

But for five days from the 25th through the 30th? I was left with this unease. I saw a spectrum of possibilities:

1. Best case, the coming storm is only a storm. It's years of Y2K-style relentless patching. We see hacks and outages, but that's all.
2. Worst case, it's a flood which wipes out the world. Cryptography is broken forever, WWIII starts one day and ends 40 minutes later. Everything goes dark and doesn't come back on. Nobody knows how to transition to a pre-20th-century style economy and hundreds of millions die.
3. Something in between.
4. Or, the rumor mill is entirely false, but I still need to be on edge. *The fucking Riemann Hypothesis* was proven. Anything is possible for the rest of my life.

I started panicking, admittedly. What do I do? Do I abandon computers? Do I take money out of the bank? Do I start prepping? Should I tell my friends?

I consider myself a grateful person, but I was looking at the world with fresh eyes on these days. I was grappling with the possibility *all of this* might come to an end. The yellow pigment and the plastic molding and the light bulbs that go into the McDonald's sign, the people to put it together. The woman calling her husband to pull up to the Goodwill parking lot, and him dutifully arriving. Someone next to me standing scrolling TikTok and smoking a cigarette. The food in my belly now, the food in my belly next.

I attended two Thanksgivings this year, carrying the solemn gravity that the world might be upturned by this time next year.


## And now, December 2nd 2026. I am emotionally exhausted.

Now, December 2nd 2026, [the NSA has published](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) an advisory recommending immediate upgrade to post-quantum cryptography, and [trustworthy cryptography expert Filippo Valsorda](https://words.filippo.io/nsa-advisory/) has published an advisory and summary.

I'm wondering, what can I do? What do I do? Well, it looks like I just need to `sudo apt update; sudo apt upgrade` my servers whenever the patches roll out, which is also what almost all of these patches looked like. But only probably. I'll wait until I hear specifics about my stack.

I wonder if the loudest voices in the rumor mill weren't paid a visit by the NSA or DoD, asking them kindly to keep it under wraps. I wonder if the CIRG's announcement was not something meant to placate panic. Maybe P-time integer factorization and discrete log really is out there, and maybe it's not galactic.

But now, for the first time in years, I am realizing: *I am exhausted by selfhosting*, but not from fear or stress. I have to admit that I enjoy the stress. I enjoy being on edge, I enjoy my heart pounding. I enjoy existing in drama. It's been almost 20 years since I first started using Linux, but it still feels kind of cool to open up a terminal, or to say phrases like "I need to keep international hackers out of my servers" or "I need to transition to post-quantum cryptography". Most people don't get to say words that are these cool.

But I'm too high, too on-edge. It's like selfhosting in late 2026 comes with stimulants delivered directly to your veins.

So at the same time, my insomnia has flared up, and I am taking moments to check my phone all day every day. I am scared about the unknowable horrors. I worry about scenarios like getting hospitalized, and finding out I was pwned because I spent a mere 40 hours offline.

## December 3rd, 2026? What about January 2027?

I don't know what comes next. I update OpenSSH, Let's Encrypt, Caddy, and so forth? I tell my friends they need to update their phones?

The world is changing so fast. Maybe this is just what that "exponential curve" is supposed to feel like.
