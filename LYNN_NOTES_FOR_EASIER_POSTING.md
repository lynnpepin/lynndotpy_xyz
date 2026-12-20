# Notes for easier posting

Ideas for miniposts, sharing friends' posts, and posting from the phone. Nothing here is built yet.

## Miniposts ("notes")

A new `content/notes/` section with one small Markdown file per note, named by timestamp (e.g. `2026-12-20-1432.md`): just a date, optional tags, a few lines of text, maybe an image, and no title.

- Not `transparent`, so notes stay off the main blog index and out of the main feed.
- Their own page: a single-column timeline styled like the existing bubbles, each note's date linking to the note itself.
- Their own Atom feed (Zola can give a section its own feed).
- A small `tools/note.py "text"` script creates the file, so writing a note is one command, not a front-matter chore.
- Later, that script could also cross-post to Mastodon through its API. The site stays the original copy, it still reaches people there, and no server is needed.

## Sharing friends' posts

Make a share a kind of note rather than a separate system. A note with `[extra] share = "https://friend.blog/post"` (plus their name and an optional quote) shows your comment above a small link card with their title, site, and excerpt, similar to a reblog.

- Curated by hand: you only share what you choose, and the build doesn't depend on anyone else's server.
- Optional, for a passive "what my friends are writing" list: a `tools/friends.py` script pulls their RSS/Atom feeds into a committed `data/friends.json` (the same pattern as `tools/og_image.py`), and a blogroll page renders the latest few posts from each. Don't have Zola fetch feeds live during `zola build`, which would make builds need the network and put unpredictable changes into `public/`.

Suggested order: notes, then shares as notes, then the blogroll only if it's still wanted.

## Posting from the phone

Goal: skip the copy-paste. Write in Obsidian directly in the repo.

1. **Obsidian + Working Copy (iOS), recommended.** Working Copy is a git client that clones the repo and shares a folder with Obsidian through its "Setup Folder Sync". Share just `content/` (or later `content/notes/`) and open it as an Obsidian vault. Write in Obsidian, then commit and push in Working Copy, or from a one-tap iOS Shortcut using its Shortcuts actions. Pushing needs Working Copy's paid unlock. This also skips cloning `public/` and the fonts onto the phone.
2. **The Obsidian Git plugin.** It works on mobile, but on iOS it uses a slow pure-JavaScript git that tends to struggle with a repo this size (the committed `public/`, fonts, images). It's fine if the vault is a small separate repo.
3. **Post to Mastodon or Bluesky first and import later.** Post as usual from the app; a `tools/import_notes.py` script turns recent posts into note files back at the laptop. This is the easiest way to post from the phone, but the site becomes the copy instead of the original. It suits miniposts, and is worse for shares and real posts.

### Front matter

Zola also accepts YAML front matter (`---`), which is what Obsidian's Properties panel writes. Notes can use YAML, and an Obsidian template (core Templates or Templater) can fill in `date` and `tags` with a hotkey. Existing TOML (`+++`) posts can stay as they are. The date must be in a format Zola accepts, e.g. `2026-12-20T14:32:00-05:00`, so build the template around that.

### Images: paste in Obsidian, works in Zola

**Write new posts as page bundles.** No config change or rearranging needed: Zola supports this out of the box, and existing posts stay as they are. Make a folder instead of a file, `content/posts/my-post/index.md`, with the images beside it. Zola copies images that sit beside a post, and relative links like `![alt](photo.jpg)` just work. The URL and slug come from the folder name (`/posts/my-post/`, same as `my-post.md`). It's still a normal post (only `_index.md` makes a section), so it shows up on the home page, archive, feed, and tags as usual. `tools/og_image.py` reads posts from the built site and `open_graph.html` uses `page.slug`, so preview cards work too. Worth one test build with a sample bundled post before relying on it.

**Tell Obsidian to save pasted images there, as standard Markdown** (Settings → Files & Links):

- Default location for new attachments: "Same folder as current file"
- New link format: "Relative path to file"
- Use [[Wikilinks]]: off (Zola doesn't understand `![[...]]`)

Then pasting an image saves it next to `index.md` and inserts `![](Pasted%20image%2020261220143200.png)`, which Zola renders as is. This works on the phone too, since images are committed with the note.

Two catches:

- **Alt text:** Obsidian leaves the brackets empty. Fill them in before committing.
- **File size:** phone screenshots paste in as big PNGs, committed twice (`content/` and `public/`). The community plugin **Image Converter** converts to WebP on paste, shrinks to a max width, and can rename files (e.g. `{note}-{n}.webp`). Set it up once.

### What changes in the workflow

The phone only commits source files, so `public/` is out of date until the laptop rebuilds. That's fine, since deploys happen from the laptop anyway: back home, `git pull`, then `./update_and_push.sh` as usual.

If phone posts should ever go live without the laptop, a GitHub Action could build and rsync to `face` on push. That would replace the manual deploy, so it's a deliberate choice, not a default.
