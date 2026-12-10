#!/usr/bin/env python3
"""Zero-dependency 2026 Form 1099-K Federal/State Threshold & Stripe/Shopify Fee Drag Checker.

Usage:
  python scripts/quick_1099k_threshold_check.py --gross 1850 --tx-count 12 --fees 78.40 --state IL
  python scripts/quick_1099k_threshold_check.py --csv samples/sample_stripe_balance_transactions_2026.csv --state MA
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
import sys
from typing import Any

FEDERAL_GROSS_THRESHOLD_USD = 20_000.0
FEDERAL_TX_THRESHOLD = 200
BASELINE_DOMESTIC_RATE = 0.029
BASELINE_DOMESTIC_FIXED_USD = 0.30

VALID_US_STATES = frozenset(
    {
        "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "DC", "FL",
        "GA", "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME",
        "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH",
        "NJ", "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI",
        "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI",
        "WY",
    }
)

STATE_LOWER_THRESHOLDS: dict[str, dict[str, Any]] = {
    "MA": {"gross_usd": 600.0, "transactions": None, "strict_gt": False},
    "VT": {"gross_usd": 600.0, "transactions": None, "strict_gt": False},
    "MD": {"gross_usd": 600.0, "transactions": None, "strict_gt": False},
    "VA": {"gross_usd": 600.0, "transactions": None, "strict_gt": False},
    "DC": {"gross_usd": 600.0, "transactions": None, "strict_gt": False},
    "NJ": {"gross_usd": 1_000.0, "transactions": None, "strict_gt": False},
    "IL": {"gross_usd": 1_000.0, "transactions": 4, "strict_gt": True},
    "MO": {"gross_usd": 1_200.0, "transactions": None, "strict_gt": False},
    "AR": {"gross_usd": 2_500.0, "transactions": None, "strict_gt": False},
}


def check_1099k_status(
    gross_usd: float,
    tx_count: int,
    *,
    fees_usd: float = 0.0,
    state: str | None = None,
) -> dict[str, Any]:
    """Check 2026 Federal + US state Form 1099-K threshold status and basic payment fee drag."""
    if not math.isfinite(gross_usd) or gross_usd < 0.0:
        raise ValueError("gross_usd must be a finite non-negative number.")
    if not isinstance(tx_count, int) or isinstance(tx_count, bool) or tx_count < 0:
        raise ValueError("tx_count must be a non-negative integer.")
    if not math.isfinite(fees_usd) or fees_usd < 0.0:
        raise ValueError("fees_usd must be a finite non-negative number.")

    state_code: str | None = None
    if state is not None and state.strip():
        state_code = state.strip().upper()
        if state_code not in VALID_US_STATES:
            raise ValueError(f"Unsupported US state/DC code: {state_code!r}")

    fed_triggered = gross_usd > FEDERAL_GROSS_THRESHOLD_USD and tx_count > FEDERAL_TX_THRESHOLD

    state_triggered: bool | None = None
    state_rule = "Not specified"
    if state_code is not None:
        if state_code in STATE_LOWER_THRESHOLDS:
            cfg = STATE_LOWER_THRESHOLDS[state_code]
            gross_hit = (
                gross_usd > cfg["gross_usd"] if cfg["strict_gt"] else gross_usd >= cfg["gross_usd"]
            )
            tx_hit = True if cfg["transactions"] is None else tx_count >= cfg["transactions"]
            state_triggered = gross_hit and tx_hit
            tx_label = f" + >={cfg['transactions']} tx" if cfg["transactions"] else " (no tx min)"
            op = ">" if cfg["strict_gt"] else ">="
            state_rule = f"{state_code}: {op} ${cfg['gross_usd']:,.0f}{tx_label}"
        else:
            state_triggered = fed_triggered
            state_rule = f"{state_code}: Federal parity (> $20,000 + > 200 tx)"

    effective_fee_rate_pct = round((fees_usd / gross_usd) * 100.0, 2) if gross_usd > 0.0 else 0.0
    baseline_fee_usd = (
        round(gross_usd * BASELINE_DOMESTIC_RATE + tx_count * BASELINE_DOMESTIC_FIXED_USD, 2)
        if gross_usd > 0.0
        else 0.0
    )
    excess_fee_drag_usd = round(max(0.0, fees_usd - baseline_fee_usd), 2)

    return {
        "gross_usd": round(gross_usd, 2),
        "tx_count": tx_count,
        "fees_usd": round(fees_usd, 2),
        "effective_fee_rate_pct": effective_fee_rate_pct,
        "domestic_baseline_fee_usd": baseline_fee_usd,
        "excess_fee_drag_usd": excess_fee_drag_usd,
        "federal_triggered": fed_triggered,
        "seller_state": state_code,
        "state_rule": state_rule,
        "state_triggered": state_triggered,
        "form_1099k_expected": fed_triggered or bool(state_triggered),
    }


def summarize_csv_file(csv_path: Path) -> dict[str, Any]:
    """Parse a Stripe Balance Transactions or Shopify Payout CSV for gross charges, fees, and duplicates."""
    raw_text = csv_path.read_text(encoding="utf-8-sig")
    reader = csv.DictReader(raw_text.splitlines())
    if not reader.fieldnames:
        raise ValueError("CSV file is missing a header row.")

    seen: set[tuple[str, ...]] = set()
    gross_usd = 0.0
    fees_usd = 0.0
    tx_count = 0
    duplicates_removed = 0

    for row in reader:
        norm = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k is not None}
        if not any(norm.values()):
            continue
        sig = tuple(sorted(norm.items()))
        if sig in seen:
            duplicates_removed += 1
            continue
        seen.add(sig)

        rtype = norm.get("type", "").strip().lower().replace(" ", "_").replace("-", "_")
        amt_str = norm.get("amount", "").replace("$", "").replace(",", "").strip()
        fee_str = norm.get("fee", "").replace("$", "").replace(",", "").strip()
        amount = float(amt_str) if amt_str and amt_str not in ("--", "-") else 0.0
        fee = abs(float(fee_str)) if fee_str and fee_str not in ("--", "-") else 0.0

        if not (math.isfinite(amount) and math.isfinite(fee)):
            raise ValueError("CSV contains non-finite numeric values.")

        if rtype in ("charge", "payment", "sale"):
            gross_usd += amount
            fees_usd += fee
            tx_count += 1
        elif rtype in ("dispute", "chargeback"):
            fees_usd += fee
        elif rtype in ("stripe_fee", "application_fee", "platform_fee", "app_fee"):
            fees_usd += abs(amount) if amount != 0.0 else fee

    return {
        "gross_usd": round(gross_usd, 2),
        "tx_count": tx_count,
        "fees_usd": round(fees_usd, 2),
        "duplicates_removed": duplicates_removed,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check 2026 Federal & US State Form 1099-K thresholds and Stripe/Shopify fee drag."
    )
    parser.add_argument("--csv", type=Path, help="Optional Stripe or Shopify payout CSV path.")
    parser.add_argument("--gross", type=float, default=None, help="Reportable gross charges in USD.")
    parser.add_argument("--tx-count", type=int, default=None, help="Number of reportable payment transactions.")
    parser.add_argument("--fees", type=float, default=0.0, help="Total processing/dispute/platform fees in USD.")
    parser.add_argument("--state", type=str, default=None, help="Optional 2-letter US state/DC code (e.g. MA, IL, NJ, CA).")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
    args = parser.parse_args(argv)

    dupes = 0
    if args.csv is not None:
        csv_summary = summarize_csv_file(args.csv)
        gross = csv_summary["gross_usd"]
        tx_count = csv_summary["tx_count"]
        fees = csv_summary["fees_usd"]
        dupes = csv_summary["duplicates_removed"]
    else:
        if args.gross is None or args.tx_count is None:
            parser.error("Provide either --csv <file> OR both --gross and --tx-count.")
        gross = args.gross
        tx_count = args.tx_count
        fees = args.fees

    res = check_1099k_status(gross, tx_count, fees_usd=fees, state=args.state)
    res["duplicates_removed"] = dupes

    if args.as_json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Reportable Gross (1099-K Box 1a): ${res['gross_usd']:,.2f} ({res['tx_count']} charges)")
        if dupes:
            print(f"Duplicates Removed:               {dupes}")
        print(f"Total Fees / Effective Rate:      ${res['fees_usd']:,.2f} ({res['effective_fee_rate_pct']:.2f}%)")
        print(f"Excess Fee Drag vs 2.9%+$0.30:    ${res['excess_fee_drag_usd']:,.2f}")
        print(f"2026 Federal Trigger (>$20k+200): {'YES' if res['federal_triggered'] else 'NO'}")
        if res["seller_state"]:
            print(f"State Rule ({res['state_rule']}): {'YES' if res['state_triggered'] else 'NO'}")
        print(f"Form 1099-K Expected:             {'YES' if res['form_1099k_expected'] else 'NO'}")
        print("Hosted full reconciler & QuickBooks/Xero export MCP: https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
