# Stripe & Shopify 2026 Form 1099-K & Payout Fee Reconciliation Kit (MIT)

> **Diagnostic-First Positioning (Free Threshold Check -> Paid Full Remediation & Automation):** Use this MIT kit and the pre-filled 8-row Apify demo to surface 1099-K gaps and hidden dispute/FX fee leakage immediately. Unlock complete multi-entity remediation, offline 2027 API/billing sunset tooling (**$29**), or **48h async Stripe/Shopify -> QuickBooks/n8n reconciliation setup ($149, zero calls)** via [itch.io ($29 Pack)](https://jintaoauto.itch.io/api-sunset-2027-migration-pack?utm_source=github&utm_medium=readme&utm_campaign=diagnostic_paywall) or [Contra ($149 Async)](https://contra.com/w/w_wa_m1lqs6cs?utm_source=github&utm_medium=readme&utm_campaign=diagnostic_paywall).


[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-jintao818-stripe-shopify-1099k-2026-kit-11f1a9b8/badge.svg)](https://www.tensorblock.co/mcp/servers/github-jintao818-stripe-shopify-1099k-2026-kit-11f1a9b8)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![MCP Server](https://img.shields.io/badge/MCP-Streamable%20HTTP-blue.svg)](https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp)
[![Apify Store](https://img.shields.io/badge/Apify%20Store-Try%20Pre--Filled%20Demo-00A88F.svg)](https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp)
[![Pricing](https://img.shields.io/badge/Pricing-%240.01%E2%80%93%240.015%2Fcall%20PPE-orange.svg)](https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp)

Deterministic **sample Stripe & Shopify Payout CSVs**, **2026 Federal & US State Form 1099-K threshold cheatsheet**, and a **zero-dependency Python 3 CLI** (`scripts/quick_1099k_threshold_check.py`) for SaaS founders, Shopify merchants, ecommerce bookkeepers, and AI finance agents (Cursor, Claude Desktop, n8n).

> **1-Click Pre-Filled Cloud Tryout (Zero Setup):** Open **[Stripe & Shopify 2026 1099-K Reconciler MCP on Apify Store](https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp)** and click **Start** — a pre-filled Stripe Balance CSV reconciles gross 1099-K volume vs. `$430.10` bank payout, deduplicates overlap rows, and flags hidden international/FX & `$15` dispute fees in ~3 seconds.
>
> - **Apify Store**: https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp
> - **Streamable HTTP MCP Endpoint**: `https://jintao--stripe-shopify-1099k-reconciler-mcp.apify.actor/mcp`


## Zero-Config 1-Click Cloud Demo (Field #1 Pre-Filled CSV)

| Path | Setup | What Runs Immediately | Cost | Direct Link |
| :--- | :---: | :--- | :---: | :--- |
| **1-Click Pre-Filled Demo (Apify Store)** | **0 sec** | **Field #1** ships pre-filled with an 8-row Stripe CSV — hit **Start** for instant 1099-K Box 1a vs. bank payout reconciliation + `$15` dispute/FX leakage report | **~$0.035/run** (covered ~140x by Apify's free `$5/mo` credit) | [Run Pre-Filled 1099-K Demo](https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp?utm_source=github&utm_medium=readme&utm_campaign=zero_config_sync) |
| **Full Production Batch / Standby MCP** | **Paste CSV or `/mcp`** | Up to 2,500 rows/run, QuickBooks/Xero/Wave CWE-1236-safe CSV export, Claude/Cursor/n8n Standby MCP | **$0.01–$0.015/call** (Pay-Per-Event) | [Connect Standby MCP](https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp?utm_source=github&utm_medium=readme&utm_campaign=zero_config_sync) |
| **2027 API Sunset & Stack Audit Pack** | **Zero upload** | Offline 201-rule 2027 API & billing deprecation scanner + migration CLI | **$29 one-time** | [Get $29 Audit Pack on itch.io](https://jintaoauto.itch.io/api-sunset-2027-migration-pack?utm_source=github&utm_medium=readme&utm_campaign=zero_config_sync) |

## Free Local MIT Kit vs. Hosted Apify Cloud MCP (Pricing Comparison)

| Capability | Free Local MIT Kit (This Repo) | Hosted Apify Cloud MCP (Pay-Per-Event) |
| :--- | :---: | :---: |
| **Sample Stripe & Shopify CSVs + 2026 State Threshold Table** | Included (MIT) | Built-in Pre-Filled Demo |
| **Federal & State 1099-K Trigger Screener CLI** | Included (`quick_1099k_threshold_check.py`) | Included in Full Reconciliation |
| **Multi-Month Stripe/Shopify Payout Reconciliation (Up to 2,500 Rows)** | — | **Automated (`$0.015/run`)** |
| **Hidden Fee / Intl FX / `$15` Dispute / Sunk Refund Fee Audit** | Basic Ratio | **Line-by-Line Leakage Report (`$0.01/call`)** |
| **CWE-1236-Safe QuickBooks / Xero / Wave / 1099-K Bridge CSVs** | — | **Automated (`$0.01/export`)** |
| **Monthly Subscription Fee** | `$0` | **`$0/mo` (Strict Pay-Per-Event; invalid inputs never charged)** |

---

## Why Form 1099-K Never Matches Your Bank Deposits

1. **Form 1099-K Box 1a Reports Unadjusted Gross Volume**: Payment Settlement Entities (Stripe, Shopify Payments) report **total gross card/payment charges** in Box 1a — **before** deducting refunds, chargebacks/disputes, card processing fees (`2.9% + $0.30`, international/FX/Amex surcharges), `$15` dispute fees, platform/app fees, shipping labels, or rolling reserves.
2. **Recording Bank Payouts as Gross Income Triggers IRS Mismatch Notices**: If you enter net bank deposits (`$430.10`) on IRS Schedule C Line 1 when your 1099-K Box 1a reports `$655.00`, IRS automated matching flags the `$224.90` gap. You must report gross charges on Line 1 and bridge every deduction (Refunds/Chargebacks on Line 2, Processing/Dispute/Platform Fees on Line 10, Shipping Labels on Line 27a).
3. **Non-Returned Processing Fees & Hidden Surcharges**: Stripe and Shopify Payments do **not** return the `2.9% + $0.30` processing fee when you refund a customer, and international/FX/Amex cards routinely push effective take rates past `4%–5%`.

---

## 2026 Federal & US State Form 1099-K Thresholds

| Jurisdiction | 2026 Gross Threshold | Minimum Transactions | Notes |
| :--- | :---: | :---: | :--- |
| **US Federal (IRS)** | **> $20,000** | **> 200** | Restored statutory IRC §6050W threshold (both required) |
| **MA, VT, MD, VA, DC** | **>= $600** | None | Lower state-level reporting regardless of Federal threshold |
| **New Jersey (NJ)** | **>= $1,000** | None | Lower state-level reporting |
| **Illinois (IL)** | **> $1,000** | **>= 4** | Both gross `>$1,000` and `>=4` separate transactions required |
| **Missouri (MO)** | **>= $1,200** | None | Lower state-level reporting |
| **Arkansas (AR)** | **>= $2,500** | None | Lower state-level reporting |
| **CA, NY, TX, FL & all other US states** | **> $20,000** | **> 200** | Follow 2026 Federal parity |

> **Reminder**: All taxable business income must be reported on your tax return even if you stay below both Federal and state Form 1099-K thresholds.

---

## Included in This Free MIT Starter Kit

- [`samples/sample_stripe_balance_transactions_2026.csv`](samples/sample_stripe_balance_transactions_2026.csv): Realistic sanitized Stripe Balance Transactions CSV including domestic charges, an international FX surcharge, a sub-$10 small-ticket charge, a partial refund, a chargeback dispute + `$15` dispute fee, a `stripe_fee` billing charge, a rolling reserve hold, a bank payout, and an intentional duplicate overlap row.
- [`samples/sample_shopify_payout_transactions_2026.csv`](samples/sample_shopify_payout_transactions_2026.csv): Realistic sanitized Shopify Payout Transactions CSV covering Visa/Amex charges, a refund, a dispute + `$15` fee, a shipping label, pass-through marketplace sales tax, and a net bank payout.
- [`scripts/quick_1099k_threshold_check.py`](scripts/quick_1099k_threshold_check.py): Zero-dependency Python 3 CLI that screens 2026 Federal + US state 1099-K trigger status and computes basic Stripe/Shopify fee drag from CLI flags or a local CSV file.

### Quick Start (Local Python 3, Zero Dependencies)

Check thresholds and fee drag from numbers:

```bash
python scripts/quick_1099k_threshold_check.py --gross 1850 --tx-count 12 --fees 78.40 --state IL
```

Or scan a local Stripe / Shopify CSV sample directly:

```bash
python scripts/quick_1099k_threshold_check.py --csv samples/sample_stripe_balance_transactions_2026.csv --state MA
```

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

---

## Full Automated Reconciliation via Hosted MCP (Cursor / Claude Desktop / n8n)

Connect directly to the hosted Apify Cloud MCP server (`$0.01–$0.015/call`, zero proxy overhead, invalid inputs never charged):

### Cursor (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "stripe-shopify-1099k-reconciler": {
      "url": "https://jintao--stripe-shopify-1099k-reconciler-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_TOKEN>"
      }
    }
  }
}
```

### Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "stripe-shopify-1099k-reconciler": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://jintao--stripe-shopify-1099k-reconciler-mcp.apify.actor/mcp",
        "--header",
        "Authorization: Bearer <YOUR_APIFY_TOKEN>"
      ]
    }
  }
}
```

### n8n AI Agent (`MCP Client Tool` Node)

- **Endpoint**: `https://jintao--stripe-shopify-1099k-reconciler-mcp.apify.actor/mcp`
- **Auth**: Header `Authorization: Bearer <YOUR_APIFY_TOKEN>`
- **Tools**: `reconcile_1099k_payout_csv`, `audit_payment_fee_leakage`, `export_1099k_bookkeeping_csv`

---

## Companion 2026–2027 Tax, Bookkeeping & Ops MCP Suite (All Pay-Per-Event Active)

- **Etsy CSV & IRS Schedule C Reconciler MCP**: [Apify Store](https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp) | [MIT Starter Kit](https://github.com/jintao818/etsy-schedule-c-2026-reconciler-kit)
- **US SaaS Sales Tax Nexus & 2027 CA SB 122 MCP**: [Apify Store](https://apify.com/jintao/us-saas-sales-tax-nexus-mcp) | [MIT Starter Kit](https://github.com/jintao818/us-saas-sales-tax-2027-ca-sb122-kit)
- **2027 AI API & SaaS Sunset Auditor MCP**: [Apify Store](https://apify.com/jintao/api-sunset-2027-auditor-mcp) | [MIT n8n Templates](https://github.com/jintao818/n8n-2027-api-sunset-auditor)

## License & Disclaimer

MIT License. Informational bookkeeping and IRS Form 1099-K reconciliation reference only; not formal CPA, legal, or tax advice.
