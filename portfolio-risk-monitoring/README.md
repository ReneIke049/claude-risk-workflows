# Portfolio Risk Monitoring

## The problem
A payments platform's risk team has to know, every month, where risk is building across hundreds or thousands of merchants: rising disputes, card-testing attacks, fast-growing new merchants selling prepaid packages, long-time merchants in trouble. Spreadsheets catch threshold breaches but don't explain them. Leadership needs to know what changed, why it matters and what to do, and every number has to hold up when someone asks how it was calculated.

For self-care businesses there is a specific exposure: prepaid packages and memberships. If a medspa sells $200,000 of packages and closes, clients charge back services they never received, and the platform covers the loss.

## The approach
The work is split between code and AI, each doing what it is reliable at:

| Step | Done by | Why |
|---|---|---|
| Calculate metrics, compare with thresholds, check data quality | **Python script** (`scripts/portfolio_metrics.py`) | Repeatable, testable math. Same inputs give the same flags every time. |
| Identify the risk pattern behind each flag and recommend actions | **Claude** (SKILL.md) | Judgment: is this card testing, a bust-out signal or business distress? |
| Approve any reserve, limit or hold | **A person** | Decisions that affect merchants stay with people |

**Metrics:** dispute ratio, fraud + dispute ratio (VAMP-style), refund rate, approval rate, loss rate, volume and average-ticket change, and net prepaid exposure (prepaid outstanding minus reserve).

**Built-in rules:** a minimum event count before a ratio flags (no false alarms from one dispute at a small merchant), and stricter treatment of growth and exposure for merchants under 6 months on the platform.

**Thresholds** live in `scripts/thresholds.json`, so a risk policy's values can replace the sample ones without touching the code.

## Controls
- Every number traces back to a formula shown in the report.
- Data quality checks run before any analysis; bad rows are reported, not guessed.
- Patterns are presented as signals to review, not conclusions.
- Recommendations are proportionate and never applied automatically.
- Sample and network thresholds are labeled as such until a policy replaces them.

## How to run
```
cd scripts
python3 portfolio_metrics.py --data ../examples/sample-portfolio.csv \
    --thresholds thresholds.json --month 2026-11 \
    --report ../examples/sample-metrics-report.md \
    --flags-csv ../examples/sample-merchant-flags.csv
```
Python 3.8+, standard library only.

## Time saved
In the author's own use, a monthly portfolio review like this takes roughly 30 minutes or more by hand for a small book; with the workflow, review takes roughly 5. That is an illustrative estimate, not a measured benchmark.

## Example
| File | What it is |
|---|---|
| [sample-portfolio.csv](examples/sample-portfolio.csv) | 12 fictional merchants, two months |
| [sample-metrics-report.md](examples/sample-metrics-report.md) | Script output: flags with the math shown |
| [sample-merchant-flags.csv](examples/sample-merchant-flags.csv) | Script output: every merchant's metrics and levels |
| [sample-output.md](examples/sample-output.md) | Claude's risk posture summary for leadership (sample thresholds) |
| [sample-metrics-report-policy.md](examples/sample-metrics-report-policy.md) | Script output using the sample policy's thresholds (`thresholds-policy.json`) |
| [sample-output-policy.md](examples/sample-output-policy.md) | **Example 2: run against the sample policy.** Portfolio limit breach, required notices, approvers and due dates for each merchant, and a policy alignment table |

## Sample policy
[policy/sample-monitoring-policy.md](policy/sample-monitoring-policy.md) is a fictional PayFac's monitoring policy. It covers Visa VAMP and Mastercard ECP obligations, internal thresholds set below network levels, portfolio limits, the required response at each level, approval authority for reserves and holds, and rules for prepaid exposure, bust-out signals, card testing and business distress. Its thresholds sit in `scripts/thresholds-policy.json`, so the same script runs against either set. Under the policy, two merchants move up a level compared with the sample defaults. That shows the policy, not the code, deciding the outcome.

The example finds four ACTION merchants, each showing a different pattern: a new medspa growing fast with unreserved prepaid packages, an established medspa with rising disputes, a nail salon hit by card testing and a long-time spa showing signs of distress.

All names, businesses and figures are fictional.
