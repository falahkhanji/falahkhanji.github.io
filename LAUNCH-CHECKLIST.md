# Launch checklist

What I need from you before the site goes live. Items marked ⚠ are visible on the site as yellow placeholders until done.

## Must have

- [ ] Your GitHub URL → `github` in `src/data/site.ts`
- [ ] Live address → `SITE_URL` in `.github/workflows/deploy.yml` and `astro.config.mjs`
- [ ] CV PDF saved as `public/Falah_Khanji_CV.pdf` (the Download CV buttons point here)
- [ ] ⚠ Relocation line → `relocation` in `src/data/site.ts` (cities you'd move to, or delete the line)
- [ ] Confirm the three home-page proof points in `src/data/site.ts`. They are taken from your CV: 60% analysis-time cut, ~4.5x iROAS from geo-lift tests, ~$1.2M a month in estimated savings. Swap any you wouldn't want to defend in detail.
- [ ] Repo link for project 1 (measurement warehouse) → `repo` in its Markdown file, then set `status: live`

## Per project, as each one is built

- [ ] ⚠ Key result (one chart or table) exported from the repo into `public/images/`
- [ ] ⚠ "What I'd tell a CMO" paragraph
- [ ] ⚠ Limitations specific to that project
- [ ] dbt docs site link for project 1 (GitHub Pages from the dbt repo)
- [ ] 30-second demo recording for project 5 (AI agent on the dashboard)

## Nice to have

- [ ] Custom domain (add `public/CNAME`)
- [ ] Replace `public/og-default.png` with your own social preview image if you want a photo on it
- [ ] Headshot: deliberately not included. Add one only if you want it; most analytics portfolios do fine without.

## Before you share the link

- [ ] Search the repo for `class="ph"` and `[`: nothing left that you didn't mean to keep
- [ ] Open the site on your phone
- [ ] Paste the link into a LinkedIn draft post to check the preview card
- [ ] Run Lighthouse in Chrome DevTools (target 95+ on performance, accessibility, SEO)
