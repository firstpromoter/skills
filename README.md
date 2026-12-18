# FirstPromoter skills

Official [Agent Skills](https://agentskills.io) for [FirstPromoter](https://firstpromoter.com), the AI-driven partnerships software behind affiliate, referral and creator programs, built for recurring revenue.

| Skill | What it does |
|---|---|
| [`firstpromoter-integrate`](skills/firstpromoter-integrate/SKILL.md) | Adds FirstPromoter click, signup and sales tracking to your website or app, connects billing, and tests a referral end to end. |
| [`firstpromoter-manage-program`](skills/firstpromoter-manage-program/SKILL.md) | Answers affiliate support, commission, payout and reporting questions from live data, and lists pending applications. |
| [`firstpromoter-fraud-review`](skills/firstpromoter-fraud-review/SKILL.md) | Checks referrals and commissions for self-referrals, duplicates, refunds, leaked codes and spikes, and reports the evidence. |

The program skills use the [FirstPromoter MCP server](https://docs.firstpromoter.com/mcp/overview) (`https://mcp.firstpromoter.com`, OAuth with your FirstPromoter login). This plugin connects it for you. Skills are read-only by default and ask before any change.

## What the MCP server can change

The FirstPromoter MCP server can read and change your affiliate program. The skills only make a change after you confirm the exact list of changes.

- **Change access:** accept, reject or block an affiliate on a campaign, unblock them, restore an archived affiliate, move them between campaigns, set their parent affiliate, and edit their profile, referral link, coupon and payout (PayPal) email.
- **Delete:** permanently delete a product. Archive a promo code or hide a reward (kept for reporting, no longer usable).
- **Create and edit:** campaigns, affiliates, rewards (commission and discount rules), promo codes, products and prices, and email templates.
- **Publish:** changes to campaigns, rewards, promo codes and affiliate links take effect for affiliates and customers right away.
- **Send:** nothing. New or edited emails stay drafts with their trigger off until an admin turns them on in the dashboard. Broadcasts and send-now are dashboard-only.
- **Pay:** nothing. It can't pay affiliates or create payouts; it only reads them. It can mark a non-cash commission (points, badges, free months) as fulfilled or not.

Full tool list: https://docs.firstpromoter.com/mcp/tools

## Try it

What teams use these skills for most:

| You want to... | Ask your agent |
|---|---|
| Set up tracking | "Integrate FirstPromoter tracking into this app." |
| Fix tracking | "We get referrals but no sales in FirstPromoter. Find out why." |
| Answer an affiliate | "Is jane@example.com one of our affiliates, and which referrals are hers?" |
| Check a payout | "Why is this affiliate's payout still pending?" |
| Report | "Who were our top 10 affiliates last month, and what share of revenue did they bring?" |
| Keep a dashboard fresh | "Every Monday, summarize new referrals, customers and pending commissions." |
| Pending applications | "Show me pending affiliate applications with their website and country." |
| Fraud signals | "Check pending commissions for self-referrals and refunds." |

## Docs

- Developer docs: https://docs.firstpromoter.com ([llms.txt](https://docs.firstpromoter.com/llms.txt))
- MCP tools: https://docs.firstpromoter.com/mcp/tools
- Help center: https://help.firstpromoter.com

## Support

Questions and ideas: [GitHub Discussions](https://github.com/firstpromoter/skills/discussions). Bugs and skill requests: [issues](https://github.com/firstpromoter/skills/issues/new/choose). For account problems, contact support@firstpromoter.com.

## License

[MIT](LICENSE.md) · [Privacy](https://firstpromoter.com/privacy)
