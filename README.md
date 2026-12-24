# woozenlab.com — static website

Marketing site for the two woozenlab WooCommerce plugins:

- **Zenlab Sales Ranking Badges** (`best-seller-badge.html`) · WP.org: `zenlab-sales-ranking-badges`
- **Easy Checkout Boost** (`checkout-boost.html`)

## Project info

| Item | Value |
| --- | --- |
| GitHub repository | `git@github.com:blithe8787/woozenlab-site.git` |
| Codeup mirror | `git@codeup.aliyun.com:69cc7ff8fa2a62bc85953a11/woozenlab-site.git` |
| Production branch | `main` |
| Cloudflare Pages project | `woozenlab` |
| Pages URL | `https://woozenlab.pages.dev` |
| Custom domains | `woozenlab.com`, `www.woozenlab.com` |
| CF account | `2bc8058d80449268a1e74a9ce5d8b56a` |

## Stack

Plain static HTML + CSS. No framework, no build step, no package install required.

- Pages: `index.html`, `best-seller-badge.html`, `checkout-boost.html`, `privacy.html`, `terms.html`
- Assets: `assets/css/style.css`, `assets/img/` (icons + screenshots)

## Cloudflare Pages build settings

- **Build command:** leave empty
- **Build output directory:** `/` (repository root)
- **Framework preset:** None

## Auto-deploy from GitHub

Pushing to `main` triggers the GitHub Actions workflow in
`.github/workflows/deploy.yml`, which uses `cloudflare/wrangler-action` to publish
this static folder to the `woozenlab` Pages project.

Repository secrets required in GitHub:

- `CF_API_TOKEN` — Cloudflare API token with **Account → Cloudflare Pages → Edit** permission
- `CF_ACCOUNT_ID` — `2bc8058d80449268a1e74a9ce5d8b56a`

The same folder can also be deployed locally with Wrangler:

```bash
wrangler pages deploy . --project-name=woozenlab --branch=main
```

> Codeup (云效) cannot be connected directly to Pages; it is kept only as a mirror.

## Placeholders to finalize before launch

- Legal entity name, address and contact email in `privacy.html` / `terms.html`
- Effective date on both legal pages
- Live purchase / download links (Freemius or WordPress listing) on product pages
- Final banner and screenshots once marketing assets are approved
