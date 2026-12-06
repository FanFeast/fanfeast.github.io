# fanfeast.github.io

Personal website for Mukul Ganwal, served at https://fanfeast.github.io. Built from the
[Academic Pages](https://github.com/academicpages/academicpages.github.io) Jekyll template.

Upstream's general guidance for agents: @AGENTS.md

## Where things live

- **Content:** `_pages/` (about, cv, fun, projects, research), `_industry-experience/`,
  `_projects/`, `_research/`, `_fun/`. Media lives in `images/` and `images/project_images/`.
- **Site config and sidebar:** `_config.yml`. The `author:` block feeds the sidebar.
  `_data/authors.yml` is upstream's sample file and is unused.
- **Top menu:** `_data/navigation.yml`.
- The template's sample content (`_posts/`, `_publications/`, `_talks/`, `_teaching/`,
  `_portfolio/`) is still here but not linked from the menu. It is left in place so upstream
  syncs stay clean.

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
