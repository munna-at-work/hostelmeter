# HostelMeter

**Daily energy and water feedback for hostel blocks.**
A low-cost, block-level web dashboard that helps residents and wardens see daily electricity and water use, spot unusual spikes (possible leaks or waste) early, and estimate the savings and CO₂ avoided.

Built for **2026CSAE102 Technology and Sustainability** (Mini-Project: Sustainable Technology Startup Challenge), Bennett University.

🔗 **Live demo:** https://munna-at-work.github.io/hostelmeter/

> ⚠️ The demo uses **simulated sample data**, not real meter measurements. Real meter readings will replace it in the pilot.

![Dashboard](docs/screenshots/01_dashboard_electricity.png)

## Problem
Hostel residents and wardens usually see energy and water use only as a monthly total, if at all. Leaks, idle appliances and waste can run for weeks before anyone notices.

## Features
- **Grouped bar chart:** 4 blocks × last 7 days, switchable between electricity (kWh) and water (litres)
- **Automatic flags:** a reading is flagged when it is above the block mean + 1.5 standard deviations **and** at least 15% above the block average
- **Daily reading form:** add a block's reading, with checks for empty, non-numeric and negative values
- **What-if savings calculator:** a % cut gives kWh, litres and CO₂ saved per week (CO₂ = kWh × 0.727 kg/kWh, CEA India grid factor)
- **Summary cards:** weekly totals, CO₂ and number of flags
- Readings saved in the browser (localStorage), **CSV export**, and reset to the sample data
- Works on any phone (responsive, no install)

## SDG mapping
| SDG | Contribution |
|---|---|
| 7 Affordable and clean energy | Cuts wasted electricity through daily feedback |
| 6 Clean water and sanitation | Flags leaks and overuse of water |
| 12 Responsible consumption | Makes resource use visible and comparable |
| 13 Climate action | Lower electricity use avoids CO₂ |

## Tech stack
- **Phase 1 (built):** HTML, CSS and JavaScript in a single file with no libraries, hosted on GitHub Pages
- **Phase 2 (planned):** ESP32 boards reading pulse-output energy meters and water flow sensors, sending data to a cloud database

## How to run
1. Download or clone this repository.
2. Open `index.html` in any browser. That's it.

## Tests
7 automated tests (Playwright) cover valid input, negative input, text or empty input, spike detection, normal readings, the savings calculator and the mobile layout.

```bash
pip install playwright
playwright install chromium
python tests/test_hostelmeter.py
```
Latest results: [`tests/test-results.md`](tests/test-results.md). **7/7 passed.**

## Screenshots
| Water view | Spike flagged | Mobile |
|---|---|---|
| ![](docs/screenshots/02_dashboard_water.png) | ![](docs/screenshots/06_spike_flagged.png) | ![](docs/screenshots/08_mobile_view.png) |

All screenshots are in [`docs/screenshots`](docs/screenshots).

## Project files
| Path | Description |
|---|---|
| `index.html` | Complete web app |
| `data/sample-readings.csv` | Simulated sample data used in the demo |
| `tests/test_hostelmeter.py` | Automated tests |
| `tests/test-results.md` | Test results |
| `docs/screenshots/` | App screenshots |
| `docs/HostelMeter_Presentation.pdf` | Project presentation |
| `docs/HostelMeter_Technical_Synopsis.pdf` | Technical synopsis |

## Team
| Member | Roll number | Role |
|---|---|---|
| Atharv Gupta | S26CSEU3575 | Design and technology: architecture, dashboard build |
| Munna Kumar | S26CSEU3563 | Discover and validate: research, evidence, SDG mapping |
| Shreyansh Gupta Batchu | S26CSEU3580 | Business and impact: BMC, indicators, testing |
| Ishaan Mani Tripathi | S26CSEU3555 | Communication: report, video, presentation |

## References
1. Petersen et al. (2007). Dormitory residents reduce electricity consumption when exposed to real-time visual feedback and incentives. *IJSHE* 8(1).
2. Delmas & Lessem (2014). *Journal of Environmental Economics and Management*.
3. Central Electricity Authority, India: CO₂ Baseline Database for the Indian Power Sector, v20.0.
