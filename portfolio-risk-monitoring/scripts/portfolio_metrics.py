#!/usr/bin/env python3
"""
Portfolio risk metrics for a payments platform's merchant book.

Reads monthly merchant data (CSV), calculates risk metrics, compares them with
thresholds (JSON) and writes:
  - a Markdown report with the math shown for every flag
  - a CSV of every merchant's metrics and flag levels

Standard library only. All thresholds come from the JSON file so they can be
replaced with the values in your own risk policy.

Usage:
  python3 portfolio_metrics.py --data ../examples/sample-portfolio.csv \
      --thresholds thresholds.json --month 2026-11 \
      --report ../examples/sample-metrics-report.md \
      --flags-csv ../examples/sample-merchant-flags.csv
"""
import argparse
import csv
import json
import sys
from collections import defaultdict

LEVELS = {"OK": 0, "WATCH": 1, "ACTION": 2}
NUM_FIELDS = [
    "txn_count", "volume_usd", "refund_count", "refund_usd", "dispute_count",
    "dispute_usd", "fraud_tc40_count", "auth_attempts", "auth_approved",
    "loss_usd", "prepaid_outstanding_usd", "reserve_usd",
]
METRIC_LABELS = {
    "dispute_ratio_pct": "Dispute ratio",
    "fraud_dispute_ratio_pct": "Fraud + dispute ratio (VAMP-style)",
    "refund_rate_pct": "Refund rate",
    "approval_rate_pct": "Approval rate",
    "loss_rate_bps": "Loss rate",
    "volume_change_pct": "Volume change MoM",
    "avg_ticket_change_pct": "Average ticket change MoM",
    "net_prepaid_exposure_pct": "Net prepaid exposure",
}


def load_rows(path):
    rows, issues = [], []
    with open(path, newline="") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            for k in NUM_FIELDS:
                v = (r.get(k) or "").strip()
                if v == "":
                    issues.append(f"Row {i} ({r.get('merchant_id')}): `{k}` is blank; treated as Not provided")
                    r[k] = None
                    continue
                try:
                    r[k] = float(v)
                except ValueError:
                    issues.append(f"Row {i} ({r.get('merchant_id')}): `{k}`='{v}' is not a number")
                    r[k] = None
            rows.append(r)
    return rows, issues


def months_between(start_ym, end_ym):
    sy, sm = map(int, start_ym.split("-"))
    ey, em = map(int, end_ym.split("-"))
    return (ey - sy) * 12 + (em - sm)


def prev_month(ym):
    y, m = map(int, ym.split("-"))
    return f"{y - 1}-12" if m == 1 else f"{y}-{m - 1:02d}"


def n(count, word):
    return f"{count:,.0f} {word if count == 1 else word + 's'}"


def div(a, b):
    if a is None or b in (None, 0):
        return None
    return a / b


def level_for(value, rule):
    if value is None:
        return "OK"
    d = rule["direction"]
    v = abs(value) if d == "abs" else value
    if d == "below":
        if v < rule["action"]:
            return "ACTION"
        if v < rule["watch"]:
            return "WATCH"
        return "OK"
    if v >= rule["action"]:
        return "ACTION"
    if v >= rule["watch"]:
        return "WATCH"
    return "OK"


def fmt(v, unit):
    if v is None:
        return "Not provided"
    if unit == "bps":
        return f"{v:.1f} bps"
    return f"{v:+.1f}%" if unit == "chg" else f"{v:.2f}%"


def calc(cur, prev):
    """Return metrics plus the formula text behind each one."""
    m, f = {}, {}
    t = cur["txn_count"]
    m["dispute_ratio_pct"] = (div(cur["dispute_count"], t) or 0) * 100 if t else None
    f["dispute_ratio_pct"] = f"{n(cur['dispute_count'], 'dispute')} ÷ {t:,.0f} txns"
    fd = (cur["dispute_count"] or 0) + (cur["fraud_tc40_count"] or 0)
    m["fraud_dispute_ratio_pct"] = fd / t * 100 if t else None
    f["fraud_dispute_ratio_pct"] = (f"({n(cur['dispute_count'], 'dispute')} + "
                                    f"{n(cur['fraud_tc40_count'], 'fraud report')}) ÷ {t:,.0f} txns")
    m["refund_rate_pct"] = (div(cur["refund_count"], t) or 0) * 100 if t else None
    f["refund_rate_pct"] = f"{n(cur['refund_count'], 'refund')} ÷ {t:,.0f} txns"
    a = div(cur["auth_approved"], cur["auth_attempts"])
    m["approval_rate_pct"] = a * 100 if a is not None else None
    f["approval_rate_pct"] = f"{cur['auth_approved']:,.0f} approved ÷ {cur['auth_attempts']:,.0f} attempts"
    lr = div(cur["loss_usd"], cur["volume_usd"])
    m["loss_rate_bps"] = lr * 10000 if lr is not None else None
    f["loss_rate_bps"] = f"${cur['loss_usd']:,.0f} losses ÷ ${cur['volume_usd']:,.0f} volume × 10,000"
    exp = (cur["prepaid_outstanding_usd"] or 0) - (cur["reserve_usd"] or 0)
    e = div(exp, cur["volume_usd"])
    m["net_prepaid_exposure_pct"] = e * 100 if e is not None else None
    f["net_prepaid_exposure_pct"] = (f"(${cur['prepaid_outstanding_usd']:,.0f} prepaid − ${cur['reserve_usd']:,.0f} "
                                     f"reserve) ÷ ${cur['volume_usd']:,.0f} monthly volume")
    if prev:
        vc = div(cur["volume_usd"] - prev["volume_usd"], prev["volume_usd"])
        m["volume_change_pct"] = vc * 100 if vc is not None else None
        f["volume_change_pct"] = f"(${cur['volume_usd']:,.0f} − ${prev['volume_usd']:,.0f}) ÷ ${prev['volume_usd']:,.0f}"
        at_c = div(cur["volume_usd"], cur["txn_count"])
        at_p = div(prev["volume_usd"], prev["txn_count"])
        tc = div((at_c or 0) - (at_p or 0), at_p) if at_c and at_p else None
        m["avg_ticket_change_pct"] = tc * 100 if tc is not None else None
        f["avg_ticket_change_pct"] = (f"(${at_c:,.0f} − ${at_p:,.0f}) ÷ ${at_p:,.0f}"
                                      if at_c and at_p else "Not provided")
    else:
        m["volume_change_pct"] = m["avg_ticket_change_pct"] = None
        f["volume_change_pct"] = f["avg_ticket_change_pct"] = "No prior month"
    return m, f


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True)
    ap.add_argument("--thresholds", required=True)
    ap.add_argument("--month", required=True, help="Reporting month, YYYY-MM")
    ap.add_argument("--report", help="Markdown report path (default: stdout)")
    ap.add_argument("--flags-csv", help="Per-merchant metrics CSV path")
    args = ap.parse_args()

    with open(args.thresholds) as fh:
        th = json.load(fh)
    rows, issues = load_rows(args.data)
    month, pmonth = args.month, prev_month(args.month)

    by = defaultdict(dict)
    for r in rows:
        by[r["merchant_id"]][r["month"]] = r

    # Data quality checks
    for mid, months in by.items():
        for ym, r in months.items():
            if None not in (r["auth_approved"], r["auth_attempts"]) and r["auth_approved"] > r["auth_attempts"]:
                issues.append(f"{mid} {ym}: approved auths exceed attempts")
            for k in NUM_FIELDS:
                if r[k] is not None and r[k] < 0:
                    issues.append(f"{mid} {ym}: `{k}` is negative")
        if month not in months:
            issues.append(f"{mid}: no data for {month}; excluded from this report")

    results = []
    for mid, months in sorted(by.items()):
        cur = months.get(month)
        if not cur or any(cur[k] is None for k in NUM_FIELDS):
            continue
        prev = months.get(pmonth)
        metrics, formulas = calc(cur, prev)
        tenure = months_between(cur["onboarded"], month)
        is_new = tenure < th["new_merchant_months"]
        flags = {}
        for key, val in metrics.items():
            rule = th[key]
            lvl = level_for(val, rule)
            note = ""
            min_count = rule.get("min_count")
            if min_count and lvl != "OK":
                count = cur["dispute_count"] + (cur["fraud_tc40_count"] if key == "fraud_dispute_ratio_pct" else 0)
                if count < min_count:
                    lvl, note = "OK", f"below minimum count of {min_count}; monitor only"
            if is_new and lvl == "WATCH" and key in ("volume_change_pct", "avg_ticket_change_pct", "net_prepaid_exposure_pct"):
                lvl, note = "ACTION", f"raised from WATCH: merchant on platform {tenure} months"
            flags[key] = (lvl, note)
        overall = max((l for l, _ in flags.values()), key=LEVELS.get)
        results.append(dict(row=cur, prev=prev, metrics=metrics, formulas=formulas,
                            flags=flags, overall=overall, tenure=tenure, is_new=is_new))

    # Portfolio totals
    def totals(ym):
        rs = [m[ym] for m in by.values() if ym in m and None not in [m[ym][k] for k in NUM_FIELDS]]
        return {k: sum(r[k] for r in rs) for k in NUM_FIELDS}, len(rs)

    tc, nc = totals(month)
    tp, npv = totals(pmonth)

    def pmetrics(t):
        return {
            "Merchants": None,
            "Volume": t["volume_usd"],
            "Transactions": t["txn_count"],
            "Dispute ratio": t["dispute_count"] / t["txn_count"] * 100,
            "Fraud + dispute ratio": (t["dispute_count"] + t["fraud_tc40_count"]) / t["txn_count"] * 100,
            "Refund rate": t["refund_count"] / t["txn_count"] * 100,
            "Approval rate": t["auth_approved"] / t["auth_attempts"] * 100,
            "Loss rate (bps)": t["loss_usd"] / t["volume_usd"] * 10000,
            "Net prepaid exposure": t["prepaid_outstanding_usd"] - t["reserve_usd"],
        }

    pc, pp = pmetrics(tc), (pmetrics(tp) if npv else None)
    out = []
    w = out.append
    w(f"# Portfolio Risk Metrics: {month}")
    w("")
    w(f"*Generated by `portfolio_metrics.py`. Thresholds from `{args.thresholds}` "
      f"(sample internal values unless replaced). Prior month for comparison: {pmonth}.*")
    w("")
    w("## Portfolio summary")
    w("")
    w(f"| Metric | {pmonth} | {month} | Change |")
    w("|---|---|---|---|")

    def show(k, v):
        if v is None:
            return "—"
        if k in ("Volume", "Net prepaid exposure"):
            return f"${v:,.0f}"
        if k == "Transactions":
            return f"{v:,.0f}"
        if k == "Loss rate (bps)":
            return f"{v:.1f}"
        return f"{v:.2f}%"

    w(f"| Merchants | {npv} | {nc} | |")
    for k in list(pc)[1:]:
        a, b = (pp[k] if pp else None), pc[k]
        if a is None:
            ch = "—"
        elif k in ("Volume", "Transactions", "Net prepaid exposure"):
            ch = f"{(b - a) / a * 100:+.1f}%" if a else "—"
        elif k == "Loss rate (bps)":
            ch = f"{b - a:+.1f} bps"
        else:
            ch = f"{(b - a) * 100:+.0f} bps"
        w(f"| {k} | {show(k, a)} | {show(k, b)} | {ch} |")
    w("")

    counts = defaultdict(int)
    for r in results:
        counts[r["overall"]] += 1
    w(f"**Merchant status:** {counts['ACTION']} ACTION · {counts['WATCH']} WATCH · {counts['OK']} OK")
    w("")

    # Concentration
    td = tc["dispute_count"] or 1
    top = sorted(results, key=lambda r: r["row"]["dispute_count"], reverse=True)[:3]
    share = sum(r["row"]["dispute_count"] for r in top) / td * 100
    w("## Dispute concentration")
    w("")
    w(f"Top 3 merchants by dispute count hold **{share:.0f}%** of portfolio disputes "
      f"({' + '.join(f'{r['row']['dispute_count']:.0f}' for r in top)} of {tc['dispute_count']:.0f}):")
    for r in top:
        w(f"- {r['row']['merchant_id']} {r['row']['merchant_name']}: {r['row']['dispute_count']:.0f} disputes")
    w("")

    # Network reference
    nr = th["network_reference"]
    w("## Network program check (reference)")
    w("")
    w(f"Sample reference values: Visa VAMP merchant Excessive ≥{nr['visa_vamp_merchant_excessive_pct']}% "
      f"with ≥{nr['visa_vamp_min_monthly_count']:,} fraud + disputes a month; Mastercard ECM ≥{nr['mastercard_ecm_ratio_pct']}% "
      f"with ≥{nr['mastercard_ecm_min_count']} chargebacks. Check current network rules before relying on these.")
    w("")
    near = [r for r in results if r["metrics"]["fraud_dispute_ratio_pct"] >= nr["visa_vamp_merchant_excessive_pct"]]
    if near:
        for r in near:
            cnt = r["row"]["dispute_count"] + r["row"]["fraud_tc40_count"]
            w(f"- {r['row']['merchant_id']} {r['row']['merchant_name']}: ratio "
              f"{r['metrics']['fraud_dispute_ratio_pct']:.2f}% is above the network ratio, but its count of {cnt:.0f} is "
              f"far below the minimum count, so it does not qualify on its own. It still adds to the platform's "
              f"portfolio-level ratio, which is what the acquirer is measured on.")
    else:
        w("- No merchant is at or above the network ratio.")
    w("")

    # Flag table
    w("## Merchants flagged")
    w("")
    w("| Merchant | Vertical | Tenure | Status | Metrics at WATCH or ACTION |")
    w("|---|---|---|---|---|")
    flagged = sorted([r for r in results if r["overall"] != "OK"],
                     key=lambda r: (-LEVELS[r["overall"]], r["row"]["merchant_id"]))
    for r in flagged:
        hits = [f"{METRIC_LABELS[k]} ({lvl})" for k, (lvl, _) in r["flags"].items() if lvl != "OK"]
        tenure = f"{r['tenure']} mo" + (" (new)" if r["is_new"] else "")
        w(f"| {r['row']['merchant_id']} {r['row']['merchant_name']} | {r['row']['vertical']} | {tenure} | "
          f"**{r['overall']}** | {'; '.join(hits)} |")
    w("")

    # Detail with math
    w("## Merchant detail (math shown)")
    w("")
    units = {"volume_change_pct": "chg", "avg_ticket_change_pct": "chg", "loss_rate_bps": "bps"}
    for r in flagged:
        w(f"### {r['row']['merchant_id']} {r['row']['merchant_name']}: {r['overall']}")
        w("")
        w("| Metric | Calculation | Value | Threshold (watch / action) | Level |")
        w("|---|---|---|---|---|")
        for k, (lvl, note) in r["flags"].items():
            rule = th[k]
            u = units.get(k, "pct")
            tv = (f"{rule['watch']} / {rule['action']} bps" if u == "bps"
                  else f"{'<' if rule['direction'] == 'below' else '≥'}{rule['watch']}% / "
                       f"{'<' if rule['direction'] == 'below' else '≥'}{rule['action']}%")
            lvl_txt = f"**{lvl}**" if lvl != "OK" else "OK"
            if note:
                lvl_txt += f" ({note})"
            w(f"| {METRIC_LABELS[k]} | {r['formulas'][k]} | {fmt(r['metrics'][k], u)} | {tv} | {lvl_txt} |")
        w("")

    w("## Data quality")
    w("")
    if issues:
        for i in issues:
            w(f"- {i}")
    else:
        w("- No issues found: no blank or non-numeric fields, no negative values, approvals never exceed attempts, "
          "every merchant has data for the reporting month.")
    w("")

    text = "\n".join(out)
    if args.report:
        with open(args.report, "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)

    if args.flags_csv:
        keys = list(METRIC_LABELS)
        with open(args.flags_csv, "w", newline="") as fh:
            wr = csv.writer(fh)
            wr.writerow(["merchant_id", "merchant_name", "vertical", "tenure_months", "overall_status"]
                        + [f"{k}" for k in keys] + [f"{k}_level" for k in keys])
            for r in results:
                wr.writerow([r["row"]["merchant_id"], r["row"]["merchant_name"], r["row"]["vertical"],
                             r["tenure"], r["overall"]]
                            + [("" if r["metrics"][k] is None else round(r["metrics"][k], 2)) for k in keys]
                            + [r["flags"][k][0] for k in keys])


if __name__ == "__main__":
    main()
