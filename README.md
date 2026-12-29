# Aayebo Textbook Library

A growing collection of interactive digital textbooks in applied mathematics, statistics, and computational science, developed by **Abraham Ayebo, PhD**, Associate Professor at the University of Minnesota Rochester.

**Explore the library:** [aayebo.pages.dev](https://aayebo.pages.dev)

## Textbook Collection

- Applied Precalculus Using R and Python
- Applied Single-Variable Calculus Using R and Python
- Applied Multivariable Calculus Using R and Python
- Applied Differential Equations Using R and Python
- Applied Linear Algebra Using R and Python

Each textbook integrates mathematical theory, worked examples, computational investigations, interactive visualizations, and real-world applications, with an emphasis on health and medical sciences.

## About This Repository

This repository hosts the central textbook library website. Individual textbooks are maintained in separate repositories and published through Cloudflare Pages.

The collection is actively maintained and will continue to expand with new textbooks and educational resources.

## Centralized deployment (one token)

Keep the existing Cloudflare Pages Git integration for project `aayebo`, production branch `main`, output directory `public`. No Cloudflare API credentials are needed. Keep existing book projects until the consolidated site is verified.

1. Create a fine-grained GitHub token with Contents: Read-only for the textbook repositories (including private ones). Only select repositories whose rendered content you intend to publish publicly.
2. In aayebo-homepage, go to Settings > Secrets and variables > Actions and add the repository secret `BOOKS_TOKEN`. Never commit the token.
3. Upload these files, including `.github/workflows/library.yml`, to the existing homepage repository. Keep the existing Cloudflare build settings if they already publish `public`.
4. Under Actions > Assemble textbook library, run the workflow. The built-in GITHUB_TOKEN writes the generated files back to main; branch rules must permit this. Cloudflare's existing Git integration should deploy the resulting commit. Verify the deployment in Cloudflare; if automatic deployment does not occur, use the dashboard to retry or investigate Git integration settings.

The workflow runs daily and on catalog/script changes, and can be run manually. It collects already-rendered HTML, not source-only books. The catalog is `public/books.json`; add an entry with a unique slug, repository name, title, subject, description, status and other fields following existing examples. Set `output_dir` to the actual rendered directory if automatic detection is wrong. Set `collect: false` to opt out. Grant the token access to new private repos as needed. Existing copies and fallback origins survive failed collection. New books remain unavailable until successfully collected.

Review the rendered directory before enabling collection, especially for private repos: all copied files become public. The script excludes common source and secret file patterns, but cannot guarantee sensitive content is absent. Root-level rendered sites may contain other files; prefer an explicit dedicated output directory. The script does not rewrite root-relative URLs or run Quarto, LaTeX, or R Shiny servers. Check navigation and downloads; excluded source files may need explicit inclusion if intended as public downloads. Cloudflare file-count limits and Git repository size limits also apply. A live Shiny app needs a separate runtime. The workflow has not been tested against your actual repositories or Cloudflare account.
