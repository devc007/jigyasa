# Jigyasa (version 2)

Jigyasa (जिज्ञासा) means curiosity. The app was first called Padhai Tube; the repository keeps that name.

A HackerTube-style study video finder for Class 9 and 10 students who think in Hindi.
Pick class, subject and chapter; watch a picked YouTube video, read a short summary, and learn the key English words with Hindi meanings.

## What's new in version 2 (Dec 26, 2026)
- The whole interface switches between Hindi and English (top bar, or the language screen on first open). Summaries come in both languages, with a link to read the other one.
- Phone-first chapter list with progress, a "continue" card and a "Only Hindi-medium videos" switch.
- Chapter page: player on top, then Videos / Summary / Words tabs on phones (side by side on wide screens). The first video is marked "Start here".
- A speaker button on each key English word reads it aloud, for students who read English better than they hear it.
- Installable: `docs/` has a web app manifest, icon and a small service worker, so phones can add it to the home screen once it is online.

## Files
- `docs/index.html` – the whole app in one file (data inlined). Host it anywhere static; see `DEPLOY.md`. On your own site videos play inside the page through YouTube's player. On the claude.ai preview they open on YouTube, because claude.ai pages can't embed other sites.
- `DEPLOY.md` – steps for GitHub Pages and Vercel.
- `template.html` – the page code without data.
- `chapters.py` – chapter list, Hindi names, Hindi summaries and key words.
- `summaries_en.py` – the same summaries in simple English.
- `docs/manifest.webmanifest`, `docs/icon.svg`, `docs/sw.js` – make the site installable on phones.
- `videos-found.tsv` – every video picked, with channel and language tag (tab separated).
- `data.json` – built data (chapters + videos).
- `build.py` – rebuilds `data.json` and `docs/index.html`: `python3 build.py`.

## Coverage (Dec 25, 2026)
- Class 10 Maths: all 14 chapters. Class 10 Science: all 13 chapters (current NCERT books).
- Class 9 Maths: Ganita Manjari Part 1, chapters 1 to 8 (new 2026-27 book). Class 9 Science: Exploration, chapters 2 to 13 (chapter 1 is an introduction).
- 53 videos, each checked to exist and allow embedding (YouTube oEmbed), plus 3 Hindi-medium course playlists for Class 10 Science.

## Known limits
- Language tags are guesses from channel and title, not from watching. Most picks are Hinglish; true Hindi-medium videos are few so far.
- Summaries describe the NCERT chapter, not the specific video.
- Picks were made by hand from big, trusted channels (one-shot full chapter videos), not ranked by student comments yet.
