# HostelMeter test results

Run on 2026-11-27 with Playwright (headless Chrome). **7/7 passed.**

| # | Test | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| T1 | Valid reading | Block A, 120 kWh, 9000 L | Saved; chart updates | Saved: Block A, 2026-11-27 — 120 kWh, 9000 L. / readings 28->29, Block A bars: 7 | PASS |
| T2 | Negative value | -50 kWh | Rejected with error message | 'Electricity reading cannot be negative.', readings unchanged: True | PASS |
| T3 | Empty / text input | "abc" and empty | Rejected with error message | 'Electricity reading must be a number.' / 'Electricity reading is required.' | PASS |
| T4 | Spike detection | Block D, 190 kWh (avg ~97) | Flagged and listed | flags 2->3, listed: True, msg flagged: True | PASS |
| T5 | Normal reading | Block D, 98 kWh | Not flagged | flags 2->2 | PASS |
| T6 | Savings calculator | 100 kWh saved; and Block A at 20% | 72.7 kg CO2 for 100 kWh | co2(100) = 72.7 kg; UI: 167.2 kWh -> 121.6 kg (expected 121.6 kg) | PASS |
| T7 | Mobile view | 390 px wide phone screen | Readable, no sideways scrolling | page width 390px, screen 390px | PASS |
