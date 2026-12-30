---
name: firstpromoter-integrate
description: Integrate FirstPromoter affiliate and referral tracking into a website or app. Use when adding FirstPromoter to a codebase, setting up click, signup/referral or sales tracking, connecting a billing provider (Stripe, Chargebee, Paddle, Recurly, Braintree) or the Tracking API, or debugging why clicks, referrals or sales are not tracked (e.g. signups never show up as referrals, referral counts dropped after a deploy).
license: MIT
metadata:
  author: FirstPromoter
  version: "1.2.10" # x-release-please-version
---

# Integrate FirstPromoter

Set up FirstPromoter so every affiliate click, signup and sale in this project is tracked and credited to the right affiliate, then prove it works with an end-to-end test.

## Integration references

Use the FirstPromoter developer documentation for the current tracking snippet, provider setup and API fields. Start with **Integrate your website**. Use the guide for the project's framework, Google Tag Manager or server-only tracking as appropriate. For sales, choose the guide for the billing provider or the Tracking API reference for custom billing.

If the FirstPromoter MCP server is connected, use it to read the account's settings. Otherwise, ask the user for the settings shown in their FirstPromoter dashboard.

## Workflow

### 1. Inspect the project

Find out, from the code, before asking anything:

- **Framework and page layout.** Find the shared document head for public pages. Check whether navigation renders a new page or updates a single-page app.
- **The signup success point**: the callback, server action or thank-you page that runs *after* a user account or lead is created.
- **The billing provider**: look for `stripe`, `chargebee`, `paddle`, `recurly`, `braintree` SDKs, keys or webhooks.
- **Marketing site and app domains.** Track clicks on every public page and referrals when signup completes. If the landing page and signup are on different domains, use the cross-domain tracking method in the browser script reference.
- **Existing tracking.** Look for an existing FirstPromoter script or referral call. Keep a single copy. Ask before removing another affiliate tracker.
- **Content Security Policy.** Check the policy delivered to the browser. The script origin needs to be allowed by `script-src`, and the tracking request origin by `connect-src`. Use the exact origins from the website integration guide or the project’s configured proxy.
- **Cookie consent.** Load the tracking script under the category the site uses for marketing cookies. Tell the user that visitors who decline will not be tracked.

### 2. Get the Account ID

The Account ID is public. Read it with `get_integrations`, or ask the user to copy it from **Settings → Integrations** in FirstPromoter. Store it once in the project’s existing public configuration.

Keep the API key in the server’s secret store. Ask the user to configure it there. Never commit it, print it or expose it in browser code.

### 3. Click tracking

Add the asynchronous FirstPromoter tracking snippet to the document head on **every public page**. Affiliates can link to any page. Follow the guide for the project’s framework or Google Tag Manager.

### 4. Referral (signup) tracking

Record the referral **after signup succeeds**.

- Pass the user's real email, and pass `uid` as your own user ID (it exists at signup). For Stripe, either set the same value as `fp_uid` in the Stripe customer's metadata, or use the `cus_...` ID if the customer already exists at signup. Don't create billing customers just for tracking.
- Do not call it before the account exists, and do not redirect in the same tick: the browser can cancel the request. If the flow redirects immediately, put the call on the confirmation page.
- For server-only signup flows, record the signup through the Tracking API from the backend.

### 5. Sales tracking

- **Supported billing provider**: connecting it is a dashboard step, not code. Tell the user to connect it at **Settings → Integrations**. In code, make sure the customer created in the billing provider has the same email (or the `uid` you sent, e.g. as Stripe `fp_uid` metadata) as the referral. For Stripe Checkout, Payment Links or Pricing Table, follow the matching Stripe page in the docs. When a billing provider is connected, don't also send the same sales through the Tracking API, or they are counted twice.
- **Custom billing.** Send confirmed payments from the backend to the Tracking API sale endpoint. Authenticate with the Account ID and a server-side bearer token. Use the transaction ID for `event_id` so retries do not duplicate sales. Send `amount` in cents for currencies with two decimal places and whole units for zero-decimal currencies such as JPY. Identify the customer by `email` or `uid`. Use the refund endpoint for refunded payments and the cancellation endpoint for ended subscriptions. Send the same customer identifier so churned customers stop contributing to MRR.

### 6. Test end to end

Walk the user through, and verify with MCP where available:

1. Open an affiliate's referral link; confirm the click (MCP `get_integrations` shows when the last click was tracked).
2. Sign up as a test user through that link; confirm a new lead appears (MCP `list_referrals`, newest first).
3. Make a test purchase (Stripe test mode / test card); confirm the sale and commission appear (MCP `get_referral` shows the event log, `list_commissions`).
4. Check the browser console for a missing script, a blocked tracking request or an error from calling the tracker before it loads. Verify the Account ID, cookie consent and Content Security Policy. For requests blocked by an ad blocker, consult the FirstPromoter proxy setup guide.

Test safely:

- Use a test affiliate whose email differs from the test customer's, and don't test from the browser or network where you're logged in as that affiliate; otherwise the referral is flagged as a self-referral.
- There is no sandbox. Stripe test-mode payments need a test-mode connection, and switching between test and live mode requires reconnecting.
- Clean up by refunding the test payment and denying the test commission in the dashboard. Never use "Reset campaign" on a live campaign: it deletes all of its leads, customers, rewards and payouts.

## Diagnose an existing setup

When an existing integration stops tracking, find the failing step before editing code. Use `get_integrations` to check the billing provider's `connected` field, Stripe test or live mode, and the time of the last click and referral. Use `get_overview_report` for clicks, referrals, customers, sales and refunds over the last 30–90 days.

| Symptom | Likely cause | Fix |
|---|---|---|
| No clicks at all | Wrong Account ID, script not on every public page, blocked by the site's Content-Security-Policy or a consent tool, or blocked by ad blockers | Steps 1 and 3; offer the proxy setup |
| Clicks but no referrals | Missing referral call, tracker unavailable at signup, or a request cancelled by a redirect | Step 4 |
| Referrals but few or no customers or sales | Billing provider not connected, still in test mode, or the billing customer's email/`uid` doesn't match the referral | Step 5; match the billing customer by email or `uid` (Stripe `fp_uid` metadata) |
| Sales but never any refunds | Refunds are not being sent, so commissions on refunded orders are never reversed. Common with the Tracking API or custom billing; expected with Braintree, whose integration does not track refunds | Send refunds via the Tracking API refund endpoint. For Stripe, Chargebee, Paddle or Recurly, check the provider connection |
| Customers attributed to the wrong affiliate | Several referral calls per user, or a shared device | Check the referral's event log with `get_referral` |

Report what you found with the numbers you saw, then fix only the broken step.

## Finish

Summarize for the user: files changed, env vars they must set, dashboard steps still to do (billing connection), and the test results. Do not mark the integration done until a test referral and a test sale have been seen in FirstPromoter.
