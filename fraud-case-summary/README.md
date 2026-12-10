# Fraud Case Summary

**Problem:** Fraud investigations produce scattered evidence: alert data, login logs, transaction exports and call notes. Turning that into a timeline, a typology call, a loss figure and a SAR narrative is slow, and narratives vary in quality between investigators.

**Approach:** The skill has Claude build a sourced timeline, match activity to a named typology (ATO, synthetic ID, bust-out, card testing, mule, APP scam, check fraud), calculate loss with the arithmetic shown, recommend a disposition, and draft a SAR narrative in the who/what/when/where/why/how structure. It enforces SAR confidentiality and keeps evidence separate from inference.

**Time saved (illustrative estimate, not measured):** About 30 minutes down to about 5 per case write-up.

**Example:** [sample input](examples/sample-input.md) → [sample output](examples/sample-output.md) (fictional account takeover)
