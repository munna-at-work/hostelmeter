# HostelMeter

**Daily energy and water feedback for hostel blocks.**
A low-cost, block-level web dashboard that helps residents and wardens see daily electricity and water use, spot unusual spikes (possible leaks or waste) early, and estimate savings and CO₂ avoided.

Built for **2026CSAE102 Technology and Sustainability** (Mini-Project: Sustainable Technology Startup Challenge), Bennett University.

🔗 **Live demo:** https://munna-at-work.github.io/hostelmeter/

> ⚠️ The demo uses **simulated sample data**, not real meter measurements.

![Dashboard](01_dashboard_electricity.png)

## Problem
Hostel residents and wardens usually see energy and water use only as a monthly total, if at all. Leaks, idle appliances and waste can run for weeks before anyone notices.

## Features
- **Grouped bar chart:** 4 blocks × last 7 days, switchable between electricity (kWh) and water (litres)
- **Automatic flags:** a reading is flagged when it is above the block mean + 1.5 standard deviations **and** at least 15% above the block average
- **Daily reading form:** with checks for empty, non-numeric and negative values
- **What-if savings calculator:** a % cut gives kWh, litres and CO₂ saved per week (CO₂ = kWh × 0.727 kg/kWh, CEA India grid factor)
- Summary cards, CSV export, readings saved in the browser, works on any phone

## SDG mapping
| SDG | Contribution |
|---|---|
| 7 Affordable and clean energy | Cuts wasted electricity through daily feedback |
| 6 Clean water and sanitation | Flags leaks and overuse of water |
| 12 Responsible consumption | Makes resource use visible and comparable |
| 13 Climate action | Lower electricity use avoids CO₂ |

## Tech stack
- **Phase 1 (built):** HTML, CSS and JavaScript in a single file, hosted on GitHub Pages
- **Phase 2 (planned):** ESP32 + pulse-output energy meters and water flow sensors → cloud database

## How to run
Open `index.html` in any browser, or use the live demo link above.

## Tests
7 automated Playwright tests: valid input, negative input, text or empty input, spike detection, normal reading, savings calculator and mobile layout. **7/7 passed.** See [test-results.md](test-results.md).

## Screenshots
| Water view | Spike flagged | Mobile |
|---|---|---|
| ![](02_dashboard_water.png) | ![](06_spike_flagged.png) | ![](08_mobile_view.png) |

## Project files
| File | Description |
|---|---|
| `index.html` | Complete web app |
| `sample-readings.csv` | Simulated sample data |
| `test_hostelmeter.py` / `test-results.md` | Automated tests and results |
| `HostelMeter_Presentation.pdf` | Project presentation |
| `HostelMeter_Technical_Synopsis.pdf` | Technical synopsis |
| `01`–`08_*.png` | App screenshots |

## Team
| Member | Roll number | Role |
|---|---|---|
| Atharv Gupta | S26CSEU3575 | Design and technology |
| Munna Kumar | S26CSEU3563 | Discover and validate |
| Shreyansh Gupta Batchu | S26CSEU3580 | Business and impact |
| Ishaan Mani Tripathi | S26CSEU3555 | Communication |

## References
1. Petersen et al. (2007). Dormitory residents reduce electricity consumption when exposed to real-time visual feedback and incentives. *IJSHE* 8(1).
2. Delmas & Lessem (2014). *Journal of Environmental Economics and Management*.
3. Central Electricity Authority, India: CO₂ Baseline Database for the Indian Power Sector, v20.0.
