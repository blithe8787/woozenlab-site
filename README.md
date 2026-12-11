# woozenlab.com — static website

Marketing site for the two woozenlab WooCommerce plugins:

- **Zero Setup Best Seller Badge** (`best-seller-badge.html`)
- **Easy Checkout Boost** (`checkout-boost.html`)

## Stack

Plain static HTML + CSS. No framework, no build step, no package install required.

- Pages: `index.html`, `best-seller-badge.html`, `checkout-boost.html`, `privacy.html`, `terms.html`
- Assets: `assets/css/style.css`, `assets/img/` (icons + screenshots)

## Deploy to Cloudflare Pages

This is a static site, so in the Pages project settings:

- **Build command:** leave empty
- **Build output directory:** `/` (repository root)
- **Framework preset:** None

### Git integration note

Cloudflare Pages natively connects only to **GitHub** and **GitLab**; it does **not**
connect to Aliyun Codeup (云效 Codeup). To deploy on every push to the Codeup repository,
use a CI/CD pipeline (e.g. 云效 Flow) that runs the Wrangler CLI:

```bash
npm install -g wrangler
wrangler pages deploy . --project-name=woozenlab --branch=main
```

A Cloudflare API Token (Pages: Edit permission) must be stored in the CI pipeline secrets.
Alternatively, mirror the repository to GitHub/GitLab and connect that repository directly to Pages.

## Placeholders to finalize before launch

- Legal entity name, address and contact email in `privacy.html` / `terms.html`
- Effective date on both legal pages
- Live purchase / download links (Freemius or WordPress listing) on product pages
- Final banner and screenshots once marketing assets are approved
