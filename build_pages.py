#!/usr/bin/env python3
"""Generate the eight Zenlab plugin landing pages for woozenlab.com."""
import html
import os

SITE = "/storage/Users/currentUser/Desktop/独立开发/woozenlab-site"
BASE = "https://www.woozenlab.com"

NAV = """      <nav class="nav">
        <a href="index.html">Home</a>
        <a href="index.html#plugins">All plugins</a>
        <a href="best-seller-badge.html">Best Seller Badge</a>
        <a href="checkout-boost.html">Checkout Boost</a>
        <a href="affiliates.html">Affiliates</a>
      </nav>"""

FOOTER_LINKS = """      <div class="links">
        <a href="index.html">Home</a>
        <a href="index.html#plugins">All plugins</a>
        <a href="best-seller-badge.html">Best Seller Badge</a>
        <a href="checkout-boost.html">Checkout Boost</a>
        <a href="affiliates.html">Affiliates</a>
        <a href="privacy.html">Privacy Policy</a>
        <a href="terms.html">Terms of Service</a>
      </div>"""

PRO_BULLETS = {
    "fsb": ["Per-category and per-product thresholds", "Urgency bar with countdown and promo end date", "Free-shipping funnel report"],
    "bps": ["Scheduled changes that revert themselves", "Change log with one-click rollback", "Cost-plus pricing and CSV import"],
    "rsa": ["A wait list for every variation", "Double opt-in so the emails are real", "Demand panel with suggested reorder"],
    "ds": ["Capacity limits per time slot", "Slot surcharge and same-day cut-off", "Driver manifest with CSV and .ics"],
    "cf": ["Up to 50 fields instead of 5", "Show fields by cart total, role or shipping method", "File uploads and conditional fields"],
    "gc": ["Scheduled delivery on a chosen date", "Redemption ledger and balance dashboard", "Branded HTML card email", "Expiry reminders"],
    "dp": ["Deposit percentage per category", "Two to four instalments with balance orders", "Collected vs outstanding report"],
    "rq": ["Tier pricing applied automatically", "One-click convert to a real order", "Online accept link with a token", "PDF quotes with your logo"],
}

# short -> (Freemius product id, pro plan id) for direct checkout links.
CHECKOUT = {
    "fsb": (49584, 87613),
    "bps": (49585, 87614),
    "rsa": (49586, 87615),
    "ds":  (49587, 87616),
    "cf":  (49588, 87617),
    "gc":  (49589, 87618),
    "dp":  (49590, 87619),
    "rq":  (49591, 87620),
}

PRICING_BLOCK = """
    <section class="section" id="pricing">
      <div class="container">
        <span class="eyebrow">Pricing</span>
        <h2 class="section-title">Free on WordPress.org, Pro when you outgrow it</h2>
        <p class="section-sub">Try Pro free for 14 days. Keep it only if it earns you more. 30-day money-back guarantee, cancel any time.</p>
        <div class="cards cards-3">
          <article class="card price-card">
            <h3>Free</h3>
            <p class="price-big">$0</p>
            <p class="price-line">WordPress.org download · unlimited sites</p>
            <ul class="feature-list">
{FREE_BULLETS}
            </ul>
            <div class="btn-row"><a class="btn btn-primary" href="https://wordpress.org/plugins/{WPORG}/" target="_blank" rel="noopener">Download free</a></div>
          </article>

          <article class="card price-card">
            <h3>Pro · 1 site</h3>
            <p class="price-big">{P1}<span>/year</span></p>
            <p class="price-line">1 site · 14-day free trial · 30-day money-back</p>
            <ul class="feature-list">
{PRO_BULLETS}
            </ul>
            <div class="btn-row" style="gap:10px">
              <a class="btn btn-primary" href="{TRIAL}" data-cta="trial-{SHORT}">Start free trial</a>
              <a class="btn btn-ghost" href="{BUY}" data-cta="buy-{SHORT}">Buy now</a>
            </div>
          </article>

          <article class="card price-card">
            <h3>Pro · 5 sites</h3>
            <p class="price-big">{P2}<span>/year</span></p>
            <p class="price-line">5 sites · agencies and multi-store owners</p>
            <ul class="feature-list">
{PRO_BULLETS}
              <li>Use on up to 5 of your own stores</li>
            </ul>
            <div class="btn-row"><a class="btn btn-primary" href="{BUY5}" data-cta="buy5-{SHORT}">Get the 5-site licence</a></div>
          </article>
        </div>
        <p class="microcopy">Checkout runs on Freemius: the trial, the 1-site and 5-site licences are billed securely
          through Freemius with a 30-day money-back guarantee. Questions? Email
          <a href="mailto:service@woozenlab.com">service@woozenlab.com</a>.</p>
      </div>
    </section>
"""

PAGES = [
    {
        "file": "free-shipping-boost.html",
        "wporg": "zenlab-free-shipping-boost",
        "short": "fsb",
        "name": "Free Shipping Boost",
        "eyebrow": "Free Shipping Boost",
        "title": "Free Shipping Boost for WooCommerce — woozenlab",
        "h1": "Show shoppers how close they are to free shipping",
        "lede": "A progress bar in the cart, the mini cart and at checkout tells customers exactly how much more they need to spend to unlock free shipping. One threshold, three placements, no theme edits.",
        "price": ("$39", "$79"),
        "summary": "A free-shipping progress bar for the cart, mini cart and checkout, driven by one threshold you set.",
        "features": [
            ("One threshold, three placements", "The same progress bar renders above the cart, inside the mini cart and at the top of checkout, so the nudge follows the shopper through the funnel."),
            ("Set it in one screen", "Choose the free-shipping threshold, the bar colour and the two messages (progress and unlocked) under WooCommerce → Free Shipping Boost."),
            ("Works with your shipping setup", "The threshold is independent from your shipping zones, so you can advertise \"free shipping over $75\" even when free shipping is only enabled in some zones."),
            ("Shortcode for anywhere else", "Drop <code>[zenlab_free_shipping_bar]</code> in a widget, block or page to reuse the bar outside the three default placements."),
        ],
        "steps": [
            ("1. Install", "Plugins → Add New → Upload Plugin, choose the zip, click Install, then Activate."),
            ("2. Set the threshold", "WooCommerce → Free Shipping Boost. Enter the amount and adjust the two messages."),
            ("3. Reload the cart", "The bar appears on the next page load in the cart, mini cart and checkout."),
        ],
        "shots": [
            ("fsb-pro-01", "Pro: urgency bar with live countdown on the cart page", "Cart with the free shipping bar, unlocked message and a live countdown"),
            ("fsb-pro-02", "Pro: free-shipping funnel report", "Report with cart views, short carts and category thresholds"),
        ],
        "faqs": [
            ("Does it change my shipping methods?", "No. The plugin only renders a message; your shipping zones, methods and rates stay exactly as they are."),
            ("What happens when the cart is already above the threshold?", "The bar switches to the unlocked message and fills to 100%, so the shopper sees the reward they already earned."),
            ("Does it work with the block cart and checkout?", "The bar is added through the standard WooCommerce hooks, which the block cart and checkout still fire. If your theme replaces those templates entirely, use the shortcode."),
            ("Is the plugin translatable?", "Yes. Every string is translatable and a .pot template ships in <code>/languages</code>."),
        ],
    },
    {
        "file": "bulk-price-stock-editor.html",
        "wporg": "zenlab-bulk-price-stock-editor",
        "short": "bps",
        "name": "Bulk Price &amp; Stock Editor",
        "eyebrow": "Bulk Price &amp; Stock Editor",
        "title": "Bulk Price &amp; Stock Editor for WooCommerce — woozenlab",
        "h1": "Edit prices and stock for hundreds of products in one pass",
        "lede": "Filter products by category or search, tick the ones you want, preview the change, then apply. Set a price, adjust by a percentage, rewrite stock, or flip stock status — without touching each product page.",
        "price": ("$49", "$99"),
        "summary": "Filter, preview and apply price or stock changes to many products at once, with a CSV export.",
        "features": [
            ("Filter before you touch anything", "Narrow the list by category or by search term, with 20 products per page, so a sale only hits the products you meant."),
            ("Four bulk operations", "Set a fixed price, adjust prices by a percentage, set stock quantity, or set stock status to in stock, out of stock or on backorder."),
            ("Preview before apply", "Every operation first returns a preview table with the old and new values. Nothing is written until you confirm."),
            ("CSV export", "Export the filtered list with prices and stock to CSV for a spreadsheet review or a supplier conversation."),
        ],
        "steps": [
            ("1. Install", "Plugins → Add New → Upload Plugin, choose the zip, click Install, then Activate."),
            ("2. Filter and tick", "WooCommerce → Bulk Editor. Pick a category or search, then tick the products you want to change."),
            ("3. Preview, then apply", "Choose an operation, run the preview, check the numbers, and confirm."),
        ],
        "shots": [
            ("bps-pro-01", "Pro: schedules, cost markup and CSV import", "Tools screen with scheduled price changes, cost markup and CSV import"),
            ("bps-pro-02", "Pro card in the free plugin", "Upgrade card in the free plugin listing Pro modules"),
        ],
        "faqs": [
            ("Can I undo a bulk change?", "The preview is the safety net: nothing is written until you confirm it. Once applied, changes are final, so export the CSV first if you want a record of the old values."),
            ("Does the percentage adjust work on sale prices?", "It adjusts the regular price. Sale prices are left alone so your existing discounts keep their own logic."),
            ("Will it time out on a large catalogue?", "The editor works on the products you tick on the current page, so each request stays small. Filter and repeat for bigger batches."),
            ("Does it work with variable products?", "The editor lists simple products. Variable products and their variations are skipped so a bulk price change never breaks a variation matrix."),
        ],
    },
    {
        "file": "restock-alerts.html",
        "wporg": "zenlab-restock-alerts",
        "short": "rsa",
        "name": "Restock Alerts",
        "eyebrow": "Restock Alerts",
        "title": "Restock Alerts for WooCommerce — woozenlab",
        "h1": "Turn sold-out pages into a waiting list",
        "lede": "When a product is out of stock, shoppers can leave their email instead of bouncing. The moment you restock, the plugin emails everyone on the list with a link back to the product.",
        "price": ("$39", "$79"),
        "summary": "An email waiting list on out-of-stock products, with automatic notification when you restock.",
        "features": [
            ("The form appears only when it matters", "The subscribe box renders on out-of-stock products, right under the product summary, and disappears as soon as the product is back in stock."),
            ("Requests live in their own table", "Every subscriber is stored with product ID, email, timestamp and a token, so you can see demand before you order more stock."),
            ("Automatic notification on restock", "When stock changes from zero to available, the plugin emails the waiting list once and stamps each row as notified."),
            ("One-click unsubscribe", "Each email carries a tokenised unsubscribe link, so the list stays clean without you managing it by hand."),
        ],
        "steps": [
            ("1. Install", "Plugins → Add New → Upload Plugin, choose the zip, click Install, then Activate."),
            ("2. Set the copy", "WooCommerce → Restock Alerts. Edit the form headline, button label and the email subject."),
            ("3. Restock a product", "Update the stock quantity. The waiting list is emailed automatically."),
        ],
        "shots": [
            ("rsa-pro-01", "Pro: a wait list for every variation", "Wait list rows for out-of-stock variations"),
            ("rsa-pro-02", "Pro: demand panel with reorder suggestions", "Demand panel counting confirmed waiters and suggesting reorder quantity"),
        ],
        "faqs": [
            ("Does it email people twice?", "No. Each row is stamped with a notified timestamp the first time the notification goes out, and only rows without a stamp are emailed."),
            ("Can I see how many people are waiting?", "Yes, the dashboard list shows every subscriber per product, which is a useful signal for how much stock to reorder."),
            ("Does it need a cron job?", "No. The notification fires from the stock change itself, so it goes out during the same request that restocks the product."),
            ("Is double opt-in supported?", "Not in the free build. The Pro build adds double opt-in, per-variation lists and a CSV export."),
        ],
    },
    {
        "file": "delivery-slots.html",
        "wporg": "zenlab-delivery-slots",
        "short": "ds",
        "name": "Delivery Slots",
        "eyebrow": "Delivery Slots",
        "title": "Delivery Date &amp; Time Slots for WooCommerce — woozenlab",
        "h1": "Let customers pick the delivery date at checkout",
        "lede": "Add a date picker and optional time slots to checkout, with a lead time, a booking window, blocked weekdays and blackout dates. The choice is saved on the order and shown in the admin and in both emails.",
        "price": ("$49", "$99"),
        "summary": "A delivery date and time-slot picker at checkout, validated against your lead time and blocked dates.",
        "features": [
            ("A date picker that respects your rules", "The earliest selectable date is today plus your lead time, and the calendar stops at the end of your booking window."),
            ("Time slots you define", "List the slots you actually run — 09:00 - 13:00, 13:00 - 17:00 — and they appear as a radio group under the date."),
            ("Blocked weekdays and blackout dates", "Skip Sundays, or block specific dates like public holidays, with one date per line."),
            ("Saved on the order, everywhere", "The date and slot are stored as order meta and shown on the order screen, the confirmation email and the admin email."),
        ],
        "steps": [
            ("1. Install", "Plugins → Add New → Upload Plugin, choose the zip, click Install, then Activate."),
            ("2. Set lead time and slots", "WooCommerce → Delivery Slots. Set the lead time, booking window, slots and blocked dates."),
            ("3. Check out once", "The picker appears in the checkout block. Pick a date and watch it land on the order."),
        ],
        "shots": [
            ("ds-pro-01", "Pro: capacity and surcharge per slot", "Admin screen setting capacity, surcharge and cut-off for every time slot"),
            ("ds-pro-02", "Pro: driver manifest with CSV and calendar export", "Driver manifest grouped by slot with CSV and ICS export"),
        ],
        "faqs": [
            ("Is the field required?", "You choose. When it is required, checkout refuses to continue without a valid date and shows a message explaining why."),
            ("What happens if a customer picks a blocked date?", "Validation rejects it with a message naming the rule, so the customer picks another date instead of you chasing them afterwards."),
            ("Does it limit how many orders fit in a slot?", "Not in the free build. Capacity limits per slot and per day are part of the Pro build."),
            ("Is the delivery date visible to the customer?", "Yes, it is added to the order confirmation email and to the order screen in My Account."),
        ],
    },
    {
        "file": "checkout-fields.html",
        "wporg": "zenlab-checkout-fields",
        "short": "cf",
        "name": "Checkout Fields",
        "eyebrow": "Checkout Fields",
        "title": "Custom Checkout Fields for WooCommerce — woozenlab",
        "h1": "Add the checkout fields your store actually needs",
        "lede": "VAT number, delivery window, gift message, ID number — add up to five custom fields to checkout without a snippet plugin. Show them only for the countries you choose, and hide the core fields you never use.",
        "price": ("$39", "$79"),
        "summary": "Up to five custom checkout fields with country targeting, plus hiding of core fields you do not need.",
        "features": [
            ("Five field types", "Text, textarea, select, checkbox and date, each with its own label, placeholder, options and required flag."),
            ("Country targeting", "Restrict a field to a comma-separated list of ISO country codes, so a VAT field shows for EU buyers and stays out of the way for everyone else."),
            ("Hide core fields", "Tick off company, address line 2, postcode, phone or order notes when your checkout does not need them."),
            ("Stored as order meta", "Every answer is saved on the order, shown on the order screen and included in the order emails."),
        ],
        "steps": [
            ("1. Install", "Plugins → Add New → Upload Plugin, choose the zip, click Install, then Activate."),
            ("2. Add a field", "WooCommerce → Checkout Fields. Give it a key, a label, a type and, if you want, a country list."),
            ("3. Place a test order", "The field appears in the additional information section and lands on the order."),
        ],
        "shots": [
            ("cf-pro-01", "Pro: conditional and file-upload fields", "Checkout fields that appear only after another field is filled, plus a file upload"),
            ("cf-pro-02", "Pro: per-field rules with CSV export", "Rules screen with per-field conditions and CSV export"),
        ],
        "faqs": [
            ("Do the fields survive a theme change?", "Yes. They are registered through the WooCommerce checkout hooks, not written into a theme template."),
            ("Can I reorder them?", "Yes, each field has a sort number and the list is ordered by it."),
            ("Are the values validated?", "Required fields are enforced, and the date type uses a native date input. Free-text values are sanitised before they are saved."),
            ("Can I show a field only for one country?", "Yes, enter the ISO codes, for example <code>DE, FR, NL</code>, and the field only renders for those billing countries."),
        ],
    },
    {
        "file": "gift-cards.html",
        "wporg": "zenlab-gift-cards",
        "short": "gc",
        "name": "Gift Cards",
        "eyebrow": "Gift Cards",
        "title": "Gift Cards for WooCommerce — woozenlab",
        "h1": "Sell gift cards without another plugin",
        "lede": "Issue gift cards from the dashboard with a code, a PIN, an amount and an expiry date, then let customers redeem the balance in the cart. Every redemption is tracked against the card until it hits zero.",
        "price": ("$79", "$149"),
        "summary": "Issue gift cards in the dashboard, redeem them in the cart, and track the remaining balance.",
        "features": [
            ("Issue cards in bulk-ish", "Create from one to twenty cards at once with an amount, an expiry, an optional recipient email and a note."),
            ("Redeem in the cart", "Customers paste the code and PIN above the cart. The balance is applied as a negative fee, and the remaining amount is recalculated instantly."),
            ("Balance tracking", "The card table keeps amount, balance, currency and status, so you can see which cards are live, spent or expired."),
            ("Balance lookup shortcode", "A <code>[zenlab_gift_card_balance]</code> shortcode gives customers a place to check a balance without contacting you."),
            ("Branded HTML card email", "Pro delivers the card as a branded HTML card with the amount, code, message, expiry and a redeem button, instead of a plain-text note."),
        ],
        "steps": [
            ("1. Install", "Plugins → Add New → Upload Plugin, choose the zip, click Install, then Activate."),
            ("2. Issue a card", "WooCommerce → Gift Cards. Set the amount, quantity and expiry, then optionally email the card."),
            ("3. Redeem it", "Paste the code and PIN above the cart and watch the total drop."),
        ],
        "shots": [
            ("gc-pro-01", "Pro: gift card balance dashboard", "Dashboard with issued cards, balances and redemptions"),
            ("gc-pro-02", "Pro: redemption ledger", "Ledger of every redemption with order reference"),
        ],
        "faqs": [
            ("Can a card be used twice?", "A card keeps working until its balance reaches zero. Each order draws down the balance, and the status flips to used when it is empty."),
            ("What happens with partial balances?", "If the card covers less than the cart total, the remaining amount is charged normally and the rest stays on the card."),
            ("Do expired cards stop working?", "Yes. The expiry date is checked at redemption and the customer sees a clear message."),
            ("Why a PIN as well as a code?", "The PIN is a second factor, so a screenshot of a code alone is not enough to spend someone else's card."),
        ],
    },
    {
        "file": "deposits.html",
        "wporg": "zenlab-deposits",
        "short": "dp",
        "name": "Deposits &amp; Partial Payments",
        "eyebrow": "Deposits &amp; Partial Payments",
        "title": "Deposits &amp; Partial Payments for WooCommerce — woozenlab",
        "h1": "Take a deposit now, collect the balance later",
        "lede": "Charge a percentage or a fixed amount at checkout and keep the rest as a balance due. The order records what was paid and what is left, and one link lets the customer pay the balance when you are ready to ship.",
        "price": ("$99", "$199"),
        "summary": "Charge a deposit at checkout, track the balance on the order, and collect it later with one link.",
        "features": [
            ("Percentage or fixed amount", "Set a store-wide deposit as a percentage of the price or a fixed amount per item, then override it per product for the expensive pieces."),
            ("The cart always shows the deal", "A short notice above the cart explains the split, and a link lets the shopper switch back to paying in full."),
            ("Balance tracked on the order", "Deposit, total and balance are stored as order meta, shown on the order screen and included in both emails."),
            ("One-click balance payment", "The order screen generates a payment link. Opening it creates a payable balance order with the same customer details, so the second payment runs through your normal gateway."),
        ],
        "steps": [
            ("1. Install", "Plugins → Add New → Upload Plugin, choose the zip, click Install, then Activate."),
            ("2. Set the deposit", "WooCommerce → Deposits. Pick percentage or fixed, set the value and the cart message."),
            ("3. Collect the balance", "Open the order, copy the balance link and send it when the order is ready."),
        ],
        "shots": [
            ("dp-pro-01", "Pro: collected vs outstanding report", "Deposit report with collected, outstanding and recovery rate"),
            ("dp-pro-02", "Pro: order with deposit paid and balance due", "Order screen showing the deposit paid, the balance and the payment link"),
        ],
        "faqs": [
            ("Does the customer pay twice in one checkout?", "No. Checkout charges the deposit only. The balance is a separate payment the customer makes later through the link."),
            ("Can different products have different deposits?", "Yes. Set the store default, then override the amount per product under Product data → General → Deposit amount."),
            ("What if the customer wants to pay in full?", "The cart notice includes a link that switches the whole cart back to full payment, and the prices update immediately."),
            ("How is this different from a pre-order plugin?", "A deposit plugin splits the money; a pre-order plugin changes when the product ships. Many stores use both."),
        ],
    },
    {
        "file": "request-quote.html",
        "wporg": "zenlab-request-quote",
        "short": "rq",
        "name": "Request a Quote",
        "eyebrow": "Request a Quote",
        "title": "Request a Quote for WooCommerce — woozenlab",
        "h1": "Turn products into quote requests for B2B buyers",
        "lede": "Hide the price and the add-to-cart button on the products you quote on, and show a request form instead. Every request lands in a quote inbox with a status, so nothing gets lost in a shared mailbox.",
        "price": ("$79", "$149"),
        "summary": "Quote-only products with a request form, and a dashboard inbox to work through the requests.",
        "features": [
            ("Quote-only products", "Mark individual products, or switch the whole store into quote mode, and the add-to-cart button is removed by WooCommerce itself rather than hidden with CSS."),
            ("Price on request", "The price is replaced with \"Price on request\", which is exactly what wholesale buyers expect to see."),
            ("A form that asks the right questions", "Name, work email, company, quantity and a free-text note, all editable in the settings."),
            ("A quote inbox with statuses", "Requests are stored in their own list with new, quoted, accepted, won and lost statuses, plus delete, so you can work the pipeline instead of scrolling email."),
            ("Accept the quote online", "Pro sends a secured link with a one-time token. The buyer opens it and accepts the quote in the browser, no email reply required, and the status flips to accepted."),
        ],
        "steps": [
            ("1. Install", "Plugins → Add New → Upload Plugin, choose the zip, click Install, then Activate."),
            ("2. Mark the products", "WooCommerce → Quotes for the global switch, or Product data → General → Quote only per product."),
            ("3. Work the inbox", "Requests arrive in WooCommerce → Quotes with an email notification to the address you set."),
        ],
        "shots": [
            ("rq-pro-01", "Pro: quote tools, statuses and follow-ups", "Tools screen with quote statuses, PDF export and follow-ups"),
            ("rq-pro-02", "Pro: tier pricing applied to a quote", "Quote screen with quantity tiers and the unit price for each tier"),
        ],
        "faqs": [
            ("Do I need B2B plugins as well?", "No. Quote-only mode, the form and the inbox are all in this plugin. B2B suites add customer-group pricing, which is a different job."),
            ("Can customers still buy other products?", "Yes. Quote-only applies to the products (or the store) you choose, and the rest of the catalogue stays purchasable."),
            ("Where do the requests go?", "Into a dedicated table and a dashboard list, plus an email to the address you configure, with Reply-To set to the requester."),
            ("Can I convert a quote into an order?", "Not in the free build. Converting a quote to a draft order, PDF proposals and reminders are in the Pro build."),
        ],
    },
]


def esc(text):
    return html.escape(text, quote=False)


def build(page):
    f = page["file"]
    url = f"{BASE}/{f}"
    name_plain = page["name"].replace("&amp;", "and")
    hero = f"assets/img/{page['short']}-01.webp"
    faq_json = ",\n".join(
        '      { "@type": "Question", "name": "%s", "acceptedAnswer": { "@type": "Answer", "text": "%s" } }'
        % (q.replace('"', "'"), a.replace("<code>", "").replace("</code>", "").replace('"', "'"))
        for q, a in page["faqs"]
    )
    features = "\n".join(
        '          <article class="card">\n            <h3>%s</h3>\n            <p class="tagline">%s</p>\n          </article>' % (h, p)
        for h, p in page["features"]
    )
    steps = "\n".join(
        "          <li><strong>%s</strong>%s</li>" % (h, p) for h, p in page["steps"]
    )
    shots = "\n".join(
        '          <figure class="shot"><img src="assets/img/%s.webp" alt="%s" loading="lazy" /><figcaption>%s</figcaption></figure>'
        % (img, alt, cap)
        for img, alt, cap in page["shots"]
    )
    faqs = "\n".join(
        "          <details>\n            <summary>%s</summary>\n            <p>%s</p>\n          </details>" % (q, a)
        for q, a in page["faqs"]
    )
    free_bullets = "\n".join(
        "              <li>%s</li>" % h for h, _ in page["features"][:3]
    )
    pro_bullets = "\n".join(
        "              <li>%s</li>" % b for b in PRO_BULLETS[page["short"]]
    )
    subj = name_plain.replace(" ", "%20")
    pid, plan = CHECKOUT[page["short"]]
    pricing_html = (
        PRICING_BLOCK.replace("{FREE_BULLETS}", free_bullets)
        .replace("{PRO_BULLETS}", pro_bullets)
        .replace("{WPORG}", page["wporg"])
        .replace("{SHORT}", page["short"])
        .replace("{P1}", page["price"][0])
        .replace("{P2}", page["price"][1])
        .replace("{TRIAL}", f"https://checkout.freemius.com/plugin/{pid}/plan/{plan}/?trial=true")
        .replace("{BUY}", f"https://checkout.freemius.com/plugin/{pid}/")
        .replace("{BUY5}", f"https://checkout.freemius.com/plugin/{pid}/")
    )

    mail = (
        "mailto:service@woozenlab.com?subject="
        + html.escape(name_plain + " launch list", quote=True).replace(" ", "%20")
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{page['title']}</title>
  <meta name="description" content="{page['summary']}" />
  <link rel="canonical" href="{url}" />
  <link rel="icon" href="assets/img/icon-zsb.png" type="image/png" />
  <link rel="stylesheet" href="assets/css/style.css" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="woozenlab" />
  <meta property="og:title" content="{page['h1']}" />
  <meta property="og:description" content="{page['summary']}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{BASE}/{hero}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{page['h1']}" />
  <meta name="twitter:description" content="{page['summary']}" />
  <meta name="twitter:image" content="{BASE}/{hero}" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
{faq_json}
    ]
  }}
  </script>
</head>
<body>
  <header class="site-header">
    <div class="container">
      <a class="brand" href="index.html">
        <img src="assets/img/icon-zsb.png" alt="woozenlab logo" />
        woozenlab
      </a>
{NAV}
    </div>
  </header>

  <main>
    <section class="detail-head">
      <div class="container">
        <span class="eyebrow">{page['eyebrow']}</span>
        <h1>{page['h1']}</h1>
        <p>{page['lede']}</p>
        <div class="btn-row" style="justify-content:flex-start">
          <a class="btn btn-primary" href="https://wordpress.org/plugins/{page['wporg']}/" target="_blank" rel="noopener">Free on WordPress.org</a>
          <a class="btn btn-ghost" href="{mail}">Join the launch list</a>
          <a class="btn btn-ghost" href="#screenshots">See screenshots</a>
        </div>
        <p class="microcopy">Free build on WordPress.org · Pro {page['price'][0]}/year for 1 site or {page['price'][1]}/year for 5 sites · 30-day money-back guarantee</p>
        <figure class="hero-visual" style="margin:28px 0 0">
          <img src="{hero}" alt="{page['summary']}" loading="lazy" />
        </figure>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="container">
        <div class="notice">
          <strong>Pricing (USD):</strong> the free build covers everything on this page and is distributed
          through WordPress.org. Pro for 1 site is <strong>{page['price'][0]}/year</strong> and Pro for 5 sites is
          <strong>{page['price'][1]}/year</strong>. Licensing and checkout are handled by Freemius, and every
          plan comes with a 30-day money-back guarantee.
        </div>
      </div>
    </section>
{pricing_html}

    <section class="section" id="features">
      <div class="container">
        <h2 class="section-title">What it does</h2>
        <div class="cards">
{features}
        </div>
      </div>
    </section>

    <section class="section" id="how-it-works">
      <div class="container">
        <span class="eyebrow">Three steps</span>
        <h2 class="section-title">From install to live</h2>
        <ol class="dm-steps">
{steps}
        </ol>
      </div>
    </section>

    <section class="section" id="screenshots">
      <div class="container">
        <h2 class="section-title">Screenshots</h2>
        <div class="gallery gallery-wide">
{shots}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2 class="section-title">Frequently asked questions</h2>
        <div class="faq">
{faqs}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="notice">
          <strong>Built and supported by one person.</strong> {name_plain} is maintained by blithe,
          the developer who answers your email — usually within one business day. No upsell pop-ups,
          no bundled bloat, GPL-licensed code. Support: <a href="mailto:service@woozenlab.com">service@woozenlab.com</a>.
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container">
{FOOTER_LINKS}
      <div class="copyright">© 2026 woozenlab. All rights reserved. · <a href="mailto:service@woozenlab.com">service@woozenlab.com</a></div>
    </div>
  </footer>
</body>
</html>
"""


def main():
    for page in PAGES:
        path = os.path.join(SITE, page["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(build(page))
        print("wrote", page["file"])


if __name__ == "__main__":
    main()