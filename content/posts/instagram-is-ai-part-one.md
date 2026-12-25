+++
title = "Instagram is an AI App - Part one: Your Instagram feed is a chatbot"
date = 2026-12-26
description = "The first in a six-part series where I explain how Instagram is an app that is largely powered by AI, including its most common features. Scrolling Reels is like scrolling AI."
draft = true

[taxonomies]
tags = ["Instagram", "Facebook", "blog", "privacy", "AI", "internet", "post", "PSA", "web"]

[extra]
mermaid = true
+++

**Instagram is an AI app**, run by an AI company called Meta, and every common Instagram feature requires interfacing with an AI. Scrolling Instagram Reels is similar to chatting with an AI chatbot.

Like every other AI app, you use Instagram by interacting with an LLM produced by an AI company. The only difference is that the LLM isn't powering a chatbot, it's powering your Feed (among other things). Scrolling your feed is bad for the environment and can be bad for your brain, just like using any other AI app. Instagram is not alone in this - this is true of its competitors as well. But Instagram is *particularly* evil.

If you use Instagram every day, you use AI every day. This is a series meant to provide sources and citations on that. But this has grown too large for one post, so I decided to break it up. In each part, I will be going into one aspect, breaking down *how* and *why* Instagram is best understood as an AI app, *especially in 2026*, and what that means for you.


| Post                                                                                                                                                   |
| ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Part 1: Your Instagram feed is a chatbot** - *You are here*                                                                                          |
| Part 2: Meta is one of the largest AI companies                                                                                                        |
| Part 3: Scrolling Reels harms the environment, just like using any other AI                                                                            |
| Part 4: Your feed is giving you "AI psychosis"                                                                                                         |
| Part 5: It's not just Instagram: This is true of TikTok, YouTube, and others                                                                           |
| Part 6: Teen suicides, Trump's election, genocide in Myanmar, and WhatsApp gives the US power in the EU. We should have dumped Instagram a decade ago. |


> **About me** - I'm a published researcher in artificial intelligence and cybersecurity. In 2022, I left research over ethical concerns about the dual-use harms of my research. I've been critical of Facebook since 2012, and I largely stopped using Facebook in 2020 over various concerns, including about the ecological toll Facebook and Instagram's datacenters have on the environment. While most of my peers are active Instagram users *and* consider themselves anti-AI, I believe few people are aware to the extent to which Instagram is an AI app. So, I thought I'd write this post on the matter.

---

In this post, I will:

- Argue that feed curation is generative AI,
- Show that Meta agrees: Their feed curation is generative AI; they call it **generative recommendations**,
- and diagram how scrolling your LLM-powered feed is the same as talking to an LLM chatbot.

<!-- more -->

## Feed curation *is* generative AI

> **tldr**: There's no two ways about it. Instagram's feed recommendations are generative AI, just like ChatGPT or Claude.
> 
> Meta says it themself. It's not a secret: Meta makes their money on **generative recommendations**.

In this section, I will argue that Instagram's features (like its Reels feed) are generative AI. Most importantly, Meta has said this themselves on countless occasions.


- Meta's Vice President of Global Affairs Nick Clegg, [in 2021](https://nickclegg.medium.com/you-and-the-algorithm-it-takes-two-to-tango-7722b19aa1c2), which lays out - with [helpful diagrams](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*CXuNuzx_gVUxeMxp8dLBEg.png) - how "the algorithm" works, while putting the onus on users to "train their algorithm".
- Meta's [January 2021](https://engineering.fb.com/2021/01/26/ml-applications/news-feed-ranking/) post describing the recommendation feeds as "powered by state-of-the-art ML, such as multitask learning on neural networks, embeddings, and [offline learning systems](https://ai.facebook.com/blog/online-and-offline-tests-to-improve-news-feed-ranking/)".
- Meta's [2023 post](https://about.fb.com/news/2023/06/how-ai-ranks-content-on-facebook-and-instagram/) "sharing more details about how our AI systems rank content for your Feed, Reels, Stories, and other surfaces".
- [Meta's 2024 paper](https://arxiv.org/abs/2402.17152) introducing huge 1-trillion-parameter models and **Generative Recommenders**.
- Meta's 2025 [Generative Ads Model](https://engineering.fb.com/2025/11/10/ml-applications/metas-generative-ads-model-gem-the-central-brain-accelerating-ads-recommendation-ai-innovation/), which they call "GEM".

But this ramped up in the latter half of 2026, with Meta keeping their recommendation system on track with AI:
- [Meta's "Instagram Feed Recommendations" AI system](https://transparency.meta.com/features/explaining-ranking/ig-feed-recommendations) page, as of December 2026, details the *numerous* ways AI models interface with very fine-grained information you provide by scrolling.
- Meta's [2026 LIGE-GR](https://arxiv.org/pdf/2609.18148) paper, a "generative recommendation paradigm" which successfully increases time spent on Instagram Reels and Facebook Video.
- Meta's [July 2026 preprint](https://arxiv.org/abs/2607.12281), SlimPer, describes a new transformer-based recommendation system deployed on Instagram Reels and Feed, describing the discriminative problem of recommendation in terms of the generative modeling task that LLMs perform.
- Especially blatant are [Meta's 2026 Q2 earnings call](https://s21.q4cdn.com/399680738/files/doc_financials/2026/q2/META-Q2-2026-Earnings-Call-Transcript.pdf) and [Meta's 2026 Q3 earnings call](https://s21.q4cdn.com/399680738/files/content_files/META-Q3-2026-Earnings-Call-Transcript.pdf), cited exhaustively at the end.
- Meta's [December 2026 "Your Algo"](https://about.instagram.com/blog/announcements/reels-algorithm-control/) feature, stressing "now using AI, your algorithm can change with you".

Put simply, interacting with Instagram's feed looks much the same as interacting with a chatbot. They're both powered by an LLM, like so:

<!--
mermaid
flowchart LR
    U1[User] -- "input prompt" --\> C[ChatGPT chatbot LLM]
    C -- "response text" --\> U1

    U2[User] -- "scrolling and engagement" --\> I[Instagram's recommendation LLM]
    I -- "post recommendations" --\> U2
-->

```mermaid
flowchart TB
    subgraph ChatGPT
        direction TB
        A1["User input<br/>text (prompt)"] --> A2["Model"]
        A2 --> A3["Output<br/>next text"]
        A3 -- "user replies, repeat" --> A1
    end

    subgraph Instagram
        direction TB
        B1["User input<br/>watch time, scrolling,<br/>likes, shares, follows"] --> B2["Models"]
        B2 --> B3["Output<br/>next posts and Reels"]
        B3 -- "user scrolls, repeat" --> B1
    end
```

... That's really all there is to it! There's no two ways about it.

The rest of this post is supporting text.



## Addendum 1: Excerpts from Meta's Q2 [July 29th 2026 Earnings Call](https://s21.q4cdn.com/399680738/files/doc_financials/2026/q2/META-Q2-2026-Earnings-Call-Transcript.pdf)

> > This section is excerpts from Meta's 2026 Q2 earnings call, emphasis and elisions mine, largely from page 6. Note that Instagram is optimizing to maximize time spent on your feed: **The point is to get you addicted to AI**.
> 
> On Instagram, **global time spent this quarter grew double digits** year-over-year, largely driven by improvements to our Feed and Reels recommendations. On Facebook video time spent increased 9% globally year over year and over 10% within the US & Canada, where it was driven by ranking improvements.
> 
> We are finding that **LLMs are increasingly capable of delivering ranking and recommendations gains**. First, they make our existing systems smarter by understanding what the content is actually about and generating better training data. And second, LLM-powered agents are also helping with engineering development by evaluating content quality, detecting trends, and testing ranking changes.
> 
> Earlier this year we reached a milestone of **every public Reels and Feed post on Instagram being automatically processed through an LLM** and analyzed across dimensions from topics to tone, and we're working towards including more surfaces on Facebook as well. These signals can then be passed to downstream applications across ranking, recommendations, and content policy enforcement, which is a key building block toward greater personalization. This quarter we also began using our Muse family of models to conduct content understanding across signals like video topic classification and summarization, and we've seen positive early results.
> 
> Finally, our recommendations are also becoming more personalized, surfacing more fresh content while giving people more direct control over what they see.
> 
> On Reels, we shipped our largest single-release ranking improvement to date, combining **faster inference with a new architecture** \[*Note: "inference" and "architecture" implies they are using an AI model here*] that draws on deeper user history to improve predictions. This drove a 15 basis point increase in sessions on Instagram, with particular strength in reshares and time spent, which are both strong indicators of better content-to-user matching. We are now bringing this to Feed, where early results look comparable.
> 
> ...
> 
> We’re also giving people more direct control of the content they see. Today, Instagram users can visit the “Your Algo” page, which lets users write **natural-language prompts to tune their recommendations**. \[*Note: This is only possible because they use a generative AI recommendation system*.] Similarly, on Facebook, we launched “Shape Your Feed”. Early results show over 80% retention among users who engage with it.
> 
> Looking forward, we are executing on our longer-term efforts to develop the next generation of our recommendation systems. This includes building foundation models that are designed to power **organic content and ads recommendations** simultaneously, as well as developing LLM-native recommender systems. ...

## Addendum 2: Excerpts from Meta's Q3 [October 21st 2026 Earnings Call](https://s21.q4cdn.com/399680738/files/content_files/META-Q3-2026-Earnings-Call-Transcript.pdf)

> > This section is excerpts from Meta's 2026 Q3 earnings call. Continuing with the above theme, Meta is full-steam ahead on making Instagram a 100% AI app. In short: Meta is building out massive compute to power Muse, and they can afford to do so from the profits of their large user base.
> > 
> > Again, notes, emphasis, and elisions are mine.
> 
> 
> \[*From Mark Zuckerberg*]: In the last few months we have had several major milestones towards our goal of delivering **personal superintelligence to everyone**. We had one of our most successful launches ever with the Muse personal agent; we shipped Muse Wonder as our first frontier model; and we shipped several new glasses and gadgets with Muse integration, including coming soon to our new audio glasses. ...
> 
> In just a month and a half, **more than 10 million people in the US and Canada have set up Muse personal agents**. Growth continues to be strong and we have been #1 in the App Store almost every day.
> 
> \[*Susan Li, CFO speaking now*]: On the first, we continue to see significant gains from our **content recommendation initiatives**. On Instagram, global time spent per user reached an all-time high and grew double-digits year-over-year in Q3, with strength across both Reels and Feed. On Facebook, Reels time spent reached all-time highs both globally and in the US, with both growing double-digits year-over-year. ...
> 
> On Facebook Feed and Reels, we completed the global launch of a **new generative retrieval architecture which, inspired by LLMs**, labels pieces of content with semantic representations and generates potential recommendations, helping our systems surface relevant new posts before they’ve accumulated significant engagement. This new architecture is now rolled out to roughly one-quarter of unconnected Feed views and half of Reels views and increased Reels watch time by 1%. ...
> 
> **LLMs are also helping us** understand content more deeply. We continue to **process public Instagram posts each day through LLM-based content-understanding systems**. These signals have improved the engagement with Instagram search results by 1% through the end of this quarter. ...
> 
> Our **AI investments** are already delivering substantial incremental advertising revenue through stronger engagement, **better recommendations**, and more efficient monetization. ...


## Addendum 3: What generative AI is

> **Section TLDR**: It might be worth some notes on what generative AI *is*, and specifically, why Meta's apps *really are generative AI now*.

"Models" refers generally to *statistical* models, which can be used to describe or analyze data. *Generative* models describe the distribution of data, as opposed to *discriminative models* which are used to learn a mapping, i.e. to classify or make decisions on the data. Generative models are so called because they describe the data well enough that they can be used to *generate* data about it, too.

"Generative AI" is a term coined by the AI industry in a way that is somewhat divorced from the original statistical meaning of a "generative model". Like all taxonomies, it lacks hard boundaries. It's a useful term to have, but when you adopt a taxonomy, you adopt constraining language. Trying to define "generative AI" in this modern time might be like trying to define humans as "featherless bipeds".

When discussed in the news, we think of generative AI as models which produce content for direct human consumption. Text, images, audio, but also post recommendations, email sorting, and more.

Older recommendation systems are best described as discriminative, but Meta's new recommendation systems are *definitely generative AI models*. 

## Addendum 4: How generative AI is implemented nowadays

> **Section TLDR**: It might be worth some notes on what generative AI *is*. Some words worth knowing when reading sources: **Transformers** are the dominant generative AI architecture, using **attention** mechanisms. **Tokens** are the basic units or "chunks" these models work with.

When ["Attention is All You Need"](https://arxiv.org/abs/1706.03762) introduced the Transformer architecture in 2017, it quickly became the dominant sequence-to-sequence (seq2seq) model, as well as the dominant generative model. There were two other dominant architectures at that time:

- The [variational auto-encoder](https://arxiv.org/abs/1312.6114) (VAE) from 2013. This improves on the "auto-encoder" architecture. One half is optimized to compress the input to the much-smaller "latent space", and the other half is optimized to generate the original input from this "latent space". 
- The [generative-adversarial network](https://arxiv.org/abs/1406.2661) (GAN) from 2014. This pits two networks in a game: A generator network which is optimized to fool its opponent, a discriminator network which is optimized to tell whether it's getting an input from the real-world dataset or from its generator opponent.
- Then later, in 2020, the [diffusion model](https://arxiv.org/abs/2006.11239) was released, which is still used today with transformer architectures. This works by training it to remove noise (static) from an image. Then you take that trained model and throw pure noise at it.

Because it's worth understanding some of this vocabulary: **Tokens** are the basic unit of input and output to LLMs. Transformers work by repeatedly sending the input through "multi-headed attention mechanisms" to identify relational aspects of the input. Further layers identify more complex, higher-order relations, before outputting one new token. Then the *whole thing* starts over again on the input, with the new token concatenated onto it.
