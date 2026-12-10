# Stripe & Shopify 2026 Form 1099-K & Payout Fee Reconciliation Kit (MIT)

Deterministic **sample Stripe & Shopify Payout CSVs**, **2026 Federal & US State Form 1099-K threshold cheatsheet**, and a **zero-dependency Python 3 CLI** (`scripts/quick_1099k_threshold_check.py`) for SaaS founders, Shopify merchants, ecommerce bookkeepers, and AI finance agents (Cursor, Claude Desktop, n8n).

> Need full automated **Stripe Balance Transactions & Shopify Payout CSV** reconciliation (up to 2,500 rows), overlap deduplication, **hidden payment fee / `$15` dispute / sunk refund fee audits**, and **CWE-1236-safe QuickBooks Online / Xero / Wave / 1099-K Bridge CSV exports**?
> Connect to the hosted Pay-Per-Event Apify Cloud Actor & Streamable HTTP MCP Server:
>
> - **Apify Store**: https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp
> - **Streamable HTTP MCP Endpoint**: `https://jintao--stripe-shopify-1099k-reconciler-mcp.apify.actor/mcp`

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

## License & Disclaimer

MIT License. Informational bookkeeping and IRS Form 1099-K reconciliation reference only; not formal CPA, legal, or tax advice.
