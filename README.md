# Falah Khanji · portfolio site

Static portfolio built with [Astro](https://astro.build), hosted on GitHub Pages.

## Run it locally

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # outputs to dist/
```

## Where things live

| What | File |
|---|---|
| Name, links, CV path, home page proof points, experience timeline | `src/data/site.ts` |
| One file per project | `src/content/projects/*.md` |
| Colours, fonts, spacing | `src/styles/global.css` |
| Stack diagram on the home page | `src/components/StackDiagram.astro` |
| Interactive response curve in the hero | `src/components/ResponseCurve.astro` |
| Light/dark toggle | `src/layouts/Base.astro` (saves the choice in the browser) |
| CV, images, favicon, social preview image | `public/` |

Anything in yellow on the live site is a placeholder (`<mark class="ph">…</mark>` in the Markdown). Search the repo for `class="ph"` and `[` in `site.ts` to find them all.

## Add a project in under 5 minutes

1. Copy `PROJECT-TEMPLATE.md` to `src/content/projects/<slug>.md`. The file name is the URL.
2. Fill in the front matter. Leave `repo`, `docs` and `demo` as `''` until they exist; the site shows "coming soon".
3. Put charts in `public/images/` and reference them as `../../images/<file>.png`.
4. Set `status: live` once the repo is public.
5. `npm run build` to check, then push to `main`. The GitHub Action deploys it.

The build fails if a required front-matter field is missing, so a broken page never goes live.

## Deploy

1. Create a repo named `<username>.github.io` (site at the root) or any name (site at `/<repo>`).
2. In `.github/workflows/deploy.yml`, set `SITE_URL` to your address. For a project repo, also add `BASE_PATH: /<repo-name>` under `env`.
3. In the repo: Settings → Pages → Source: **GitHub Actions**.
4. Push to `main`.

For a custom domain, add a `public/CNAME` file containing the domain and set `SITE_URL` to it.
