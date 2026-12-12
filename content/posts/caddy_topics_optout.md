+++
title = "How to Opt Out of Chrome Topics API on Caddy servers"
date = 2023-07-13
description = "Short post describing how to opt-out of Chrome's new Topic API with Caddy by updating your Caddyfile"

[taxonomies]
tags = ["how-to", "caddy", "privacy"]
+++

> **TLDR:** Set the following in your Caddyfile for each site: `header Permissions-Policy "interest-cohort=(),browsing-topics=()"`. This disables both the old FLoC and the new Topics.


Here is an abbreviated version of my Caddyfile, showing how I set the `header` directive in my Caddyfile for `lynndotpy.dev`:

```caddyfile
lynndotpy.dev {
  header {
    Permissions-Policy "interest-cohort=(),browsing-topics=()"
  }
}
```

To confirm the header is set, you can use Firefox or Chrome's devtools, open the Network tab, and look for the Permissions-Policy response header. More context below the cut.

<!-- more -->

**More context:** Google has renamed and tweaked its controversial 2021 ["Federated Learning of Cohorts"](https://en.wikipedia.org/wiki/Federated_Learning_of_Cohorts) tracking project and replaced it with the [Topics API](https://www.theverge.com/2022/1/25/22900567/google-floc-abandon-topics-api-cookies-tracking). These are surveillance capitalism tools built into Chromium-based browsers. Unless you explicitly set the `Permissions-Policy "browsing-topics=()"` header, **every website will participate in Google's Topics API** when a Chrome user visits it.

Here is the full "Opt out your site" section from Google's "Topics API developer guide" (see `https://developer.chrome.com/docs/privacy-sandbox/topics/#site-opt-out`), accessed 2023-Jul-13:

> You can opt out of topic calculation for specific pages on your site by including the `Permissions-Policy: browsing-topics=()` [Permissions-Policy](https://developer.mozilla.org/docs/Web/HTTP/Headers/Feature-Policy) header on a page to prevent topics calculation for all users on that page only. Subsequent visits to other pages on your site will not be affected: if you set a policy to block the Topics API on one page, this won't affect other pages.
> 
> You can also control which third parties have access to topics on your page by using the `Permissions-Policy` header to control third-party access to the Topics API. As parameters to the header, use `self` and any domains you would like to allow access to the API. For example, to completely disable use of the Topics API within all browsing contexts except for your own origin and `https://example.com`, set the following HTTP response header:
> 
> > ```text
> > Permissions-Policy: browsing-topics=(self "https://example.com")
> > ```
