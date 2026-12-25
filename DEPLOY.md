# Put Padhai Tube online (videos play inside the page)

The whole app is one file: `docs/index.html`. Any static host works. Videos play in-page only from a real website (https), not from claude.ai and not by double-clicking the file.

## Try it on your computer first
    cd docs
    python3 -m http.server 8000
Open http://localhost:8000 and click a video.

## Option A: GitHub Pages (free)
1. On github.com, create a new public repository, for example `padhai-tube`.
2. Add file > Upload files > upload the whole project (with the `docs` folder) > Commit.
3. Settings > Pages > Source: "Deploy from a branch", Branch: `main`, folder `/docs` > Save.
4. After a minute or two the site is at `https://<your-username>.github.io/padhai-tube/`.

## Option B: Vercel (free)
1. Push the same repository to GitHub (as in Option A, steps 1 and 2).
2. On vercel.com: Add New > Project > Import that repository.
3. Framework Preset: Other. Leave build command empty, output directory `.` > Deploy.
   (Or from a terminal inside `docs/`: `npx vercel`.)

## Updating videos or chapters
1. Edit `videos-found.tsv` (one video per line, tab separated) or `chapters.py`.
2. Run `python3 build.py`. It rewrites `docs/index.html` and `data.json`.
3. Upload the new `docs/index.html` (GitHub: replace the file; Vercel redeploys by itself).
