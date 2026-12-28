# Jigyasa (version 3)

Jigyasa (जिज्ञासा) means curiosity. The app was first called Padhai Tube.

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
- `fetch_topics.py` – reads timestamps from video descriptions into `topics.json` (needs a YouTube API key).
- `.github/workflows/topics.yml` – runs it on GitHub with the key saved as a secret.
- `build.py` – rebuilds `data.json` and `docs/index.html`: `python3 build.py`.

## Coverage (Dec 28, 2026)
- Class 10 Maths: all 14 chapters. Class 10 Science: all 13 chapters (current NCERT books).
- Class 9 Maths: Ganita Manjari Part 1, chapters 1 to 8 (new 2026-27 book). Class 9 Science: Exploration, chapters 2 to 13 (chapter 1 is an introduction).
- 151 different videos across the 47 chapters, each marked as checked in `videos-found.tsv` (exists and allows embedding, YouTube oEmbed). Two of them serve two chapters each.
- By language tag: about two thirds Hindi, most of the rest Hinglish, and a few unknown.
- 100 of the chapter entries are from Khan Academy India - Hindi medium. Every chapter has at least one Hindi-tagged video except chapter 13 of Class 9 Science and chapter 13 of Class 10 Science.
- 3 Hindi-medium course playlists for Class 10 Science. Two of them are not checked yet.

## Known limits
- Language tags are guesses from channel and title, not from watching.
- Summaries describe the NCERT chapter, not the specific video.
- The first picks were chosen by hand from big, trusted channels (one-shot full chapter videos). The Khan Academy videos were matched to chapters by title. Nothing is ranked by student comments yet.
- Topic jump points do not show yet: `topics.json` has not been created. See the next section to create it.

## Topic jump points (version 3, Dec 27, 2026)
Under each video, Jigyasa lists the parts of the video with their start times, taken from the timestamps the teacher wrote in the video's own YouTube description. Tapping one jumps the player there (YouTube IFrame Player API), the part playing now is highlighted, and search also finds these topics. Videos whose description has no timestamps show no list. Nothing is made from captions, transcripts or AI; labels are kept exactly as written (Devanagari labels count as Hindi, the rest as English).

`fetch_topics.py` reads the descriptions with the YouTube Data API (`videos.list`, about 1 quota unit per 50 videos; the free daily quota is 10,000 units) and writes `topics.json`. `build.py` puts them into the site.

### Get a free YouTube Data API key
1. Open the Google Cloud console (console.cloud.google.com) with your Google account and create a project, for example `jigyasa`.
2. APIs & Services > Library > search "YouTube Data API v3" > Enable.
3. APIs & Services > Credentials > Create credentials > API key. Then Edit the key > API restrictions > Restrict key > tick YouTube Data API v3 > Save.

### Run it
- On GitHub: repository Settings > Secrets and variables > Actions > New repository secret, name `YOUTUBE_API_KEY`, paste the key. Then Actions > "Fetch topic jump points" > Run workflow. It also runs by itself when `videos-found.tsv` changes, and commits the new `topics.json` and site.
- Or on your computer: `YOUTUBE_API_KEY=your-key python3 fetch_topics.py && python3 build.py`

Never put the key in a file in this repository.
