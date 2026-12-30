# Still Thinking

Zhenyi Zhou's personal website about biology, AI, and beyond.

Live site: https://biogavin.github.io/

## Project structure

| Path | Purpose |
| --- | --- |
| `_posts/` | Articles, dated Markdown files with YAML frontmatter |
| `_pages/` | Static website pages |
| `_data/` | Navigation and other Jekyll data |
| `_layouts/`, `_includes/` | Page templates and reusable blocks |
| `_sass/`, `assets/` | Styles, images, JavaScript, and other website assets |
| `categories/`, `tags/` | Article category and tag index pages |
| `design-system/` | Personal visual language, tokens, approved mockup and reference preview |
| `_config.yml`, `index.html` | Jekyll configuration and homepage entry |
| `Gemfile`, `Dockerfile`, `docker-compose.yml` | Local build and preview environment |
| `AGENTS.md` | Repository-specific guidance for agents |

`.jekyll-cache/`, `_site/`, `.bundle/`, `vendor/bundle/` and local dependency locks are local generated/build files (see `.gitignore`); keep them out of version control. Theme-development examples and upstream packaging files have been moved out of the working repository into a separate recoverable local archive; the existing Git history also retains their tracked versions.

## Local preview

**Design system** (no Jekyll build required): open [`design-system/index.html`](design-system/index.html) in a browser. The approved homepage image is a reference, not the live homepage.

**Website** (existing build workflow): use Docker Compose with Docker running from the repo root:

```sh
docker compose up --build jekyll
```

Open http://localhost:4000. For a build-only check:

```sh
docker compose run --rm test
```

The Docker build expects a local `Gemfile.lock`; if it is absent, generate a compatible lock before rebuilding. Alternatively, the Mac now has Homebrew Ruby 3.4 installed. Use the following commands (without replacing the system Ruby):

```sh
export PATH="$(brew --prefix ruby@3.4)/bin:$PATH"
bundle check || bundle install
bundle exec jekyll serve --host 127.0.0.1 --port 4000
```

The homepage, Writing, Resources, About and all existing article permalinks use the editorial design. Prior posts remain Markdown under `_posts/`; new posts automatically appear in Writing and the recent homepage list.

## Design and content

Read [`design-system/DESIGN.md`](design-system/DESIGN.md) and [`design-system/tokens.json`](design-system/tokens.json) before changing any visual styling. Keep the approved visual reference and design implementation in sync. Existing articles remain as originally authored.

## License and credits

The site is based on [Minimal Mistakes Jekyll theme](https://github.com/mmistakes/minimal-mistakes) by Michael Rose. Retain the upstream [MIT license](LICENSE) and copyright notices in the theme files. Site content and personal artwork are maintained separately from the upstream theme.
