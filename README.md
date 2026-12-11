# woozenlab.com — static website

Marketing site for the two woozenlab WooCommerce plugins:

- **Zero Setup Best Seller Badge** (`best-seller-badge.html`)
- **Easy Checkout Boost** (`checkout-boost.html`)

## Project info

| Item | Value |
| --- | --- |
| Codeup repository | `git@codeup.aliyun.com:69cc7ff8fa2a62bc85953a11/woozenlab-site.git` |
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

## Auto-deploy from Codeup

Cloudflare Pages natively connects only to **GitHub** and **GitLab**; it does **not**
connect to Aliyun Codeup (云效 Codeup). To publish on every push to this Codeup repo,
use a 云效 Flow pipeline that runs Wrangler:

```bash
npm install -g wrangler
wrangler pages deploy . --project-name=woozenlab --branch=main
```

Required secret in the pipeline:

- `CLOUDFLARE_API_TOKEN` — Cloudflare API token with **Account → Cloudflare Pages → Edit** permission
- `CLOUDFLARE_ACCOUNT_ID` — `2bc8058d80449268a1e74a9ce5d8b56a`

Alternatively, mirror the repository to GitHub/GitLab and connect that repository
directly to Pages (Git-integrated auto-deploy with preview URLs).

## Placeholders to finalize before launch

- Legal entity name, address and contact email in `privacy.html` / `terms.html`
- Effective date on both legal pages
- Live purchase / download links (Freemius or WordPress listing) on product pages
- Final banner and screenshots once marketing assets are approved
