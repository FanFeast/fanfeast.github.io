# fanfeast.github.io

Personal website for Mukul Ganwal, served at https://fanfeast.github.io. Built from the
[Academic Pages](https://github.com/academicpages/academicpages.github.io) Jekyll template.

Upstream's general guidance for agents: @AGENTS.md

## Where things live

- **Content:** `_pages/` (about, cv, fun, projects, research), `_industry-experience/`,
  `_projects/`, `_research/`, `_fun/`. Media lives in `images/` and `images/project_images/`.
- **Industry Experience:** jobs live in `_data/experience.yml`, newest first;
  `_industry-experience/workex.md` only loops over them. Logos go in `images/*_Logo.png`, trimmed
  of white margins; each is scaled into the same fixed tile. Keep role descriptions general (no
  customer or product details).
- **Projects:** `_pages/projects.md` shows every project as the same card. Each `_projects/*.md`
  needs `kind`, `dates`, `teaser` and `poster` in its front matter. Its `links` (Paper, Slides,
  Code, Project Page...) show both on the card and as buttons on the project page. The teaser is a short muted 640x360 clip in `images/project_images/teasers/` (cover-crop
  to 16:9, crf 28, no audio, a few hundred KB) and the poster is its first frame as a JPEG. Keep the
  `excerpt` plain text.
- **Blog:** posts live in `_posts/` (the template's sample posts there are listed one by one in
  `exclude:`), and `/blog/` (`_pages/blog.md`) lists series. The VLA From Scratch series is the
  `blog/` drafts from `~/src/vla-from-scratch`, with `series: vla-from-scratch` and `part: N` in front
  matter, permalinks under `/blog/vla-from-scratch/`, and diagrams in `images/blog/vla/`.
  Each post is dated by the commit that finished its chapter. The public repo was squashed on
  2026-08-25, so those dates come from the pre-squash history (reflog commit `d6c5542` in the local
  clone; also on the T7 backup).
- **Project pages** use `_layouts/project.html` (set in `_config.yml` defaults). Its front matter adds
  `links` (label + url buttons), `tech_stack`, `summary` (list) and optional `team`; the body is plain
  `##` sections. Put every image or video in `{% include project-figure.html src="..." caption="Fig. N: ..." width="..." %}`:
  comma-separate `src` for side-by-side, `.mp4` autoplays muted like a GIF unless `controls="true"`.
  Convert GIFs to MP4 rather than committing them.
- **Site config and sidebar:** `_config.yml`. The `author:` block feeds the sidebar.
  `_data/authors.yml` is upstream's sample file and is unused.
- **Top menu:** `_data/navigation.yml`.
- The template's sample content (`_posts/`, `_publications/`, `_talks/`, `_teaching/`,
  `_portfolio/`, demo pages in `_pages/`, `files/slides*.pdf`) stays in the repo so upstream
  syncs stay clean, but is kept off the site: those collections have `output: false` and the rest
  is in `exclude:` in `_config.yml`. After a sync, check the live sitemap for new sample pages.

## Workflow

- **`master` is protected.** Every change goes through a branch and a pull request. Direct
  pushes, force-pushes and deleting `master` are blocked, even for admins. No approval is
  required.
- **Every PR runs a build check** (`.github/workflows/pr-build.yml`): a Jekyll build plus a scan
  for root-relative links and images that don't exist. It is a required check for merging.
- **Merging to `master` deploys.** The site builds and publishes through GitHub Actions
  (`.github/workflows/jekyll.yml`), not the legacy Pages branch build. The legacy build can't
  compile this Sass, and `assets/js/main.min.js` is not committed: the workflow builds it.
- Commit messages and PR descriptions carry no AI attribution lines.
- For stacked PRs: the build check doesn't run when GitHub retargets a PR to `master`. Merge `master`
  into the branch and push to trigger it.

## Building locally

```sh
bundle config set --local path vendor/bundle   # once; gems stay inside the repo
bundle install
npx uglify-js assets/js/plugins/jquery.greedy-navigation.js assets/js/_main.js assets/js/theme.js -c -m -o assets/js/main.min.js
bundle exec jekyll serve                        # http://localhost:4000
```

A `JEKYLL_ENV=production` build uses absolute `site.url` links (https://fanfeast.github.io),
so CSS and JS load from the live site. To preview a production build locally, add a config
override: `--config _config.yml,local.yml`, where `local.yml` contains
`url: http://localhost:4000`.

Before opening a PR that touches layout or styles, build the site and compare the main pages
(`/`, `/industry-experience/`, `/research/`, `/projects/`, `/cv/`, `/fun/`) with the live site.

## Syncing with upstream Academic Pages

```sh
git remote add upstream https://github.com/academicpages/academicpages.github.io.git  # once
git fetch upstream
git checkout -b sync-upstream && git merge upstream/master
```

- **Merge the PR with a merge commit, never squash or rebase.** Keeping upstream's history
  means the next sync only brings in new commits. The branch protection deliberately leaves
  "require linear history" off for this reason.
- Conflicts should only appear in our content files: `_config.yml`, `_pages/about.md`,
  `_data/navigation.yml`. Keep our content, and take upstream's structure in `_config.yml`.
- Theme code matches upstream except one local patch, in both `_includes/archive-single.html`
  and `_layouts/single.html`,
  which hides the "Published" date on undated collection items. Without it, Jekyll shows the
  build date on every project. Keep the patch unless upstream fixes this.
- Last synced 2026-12-06 (PR #2).
