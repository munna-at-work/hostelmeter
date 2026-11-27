"""
HostelMeter automated tests (T1-T7).
Run:  pip install playwright && playwright install chromium
      python tests/test_hostelmeter.py
Writes results to tests/test-results.md and screenshots to docs/screenshots/.
"""
import os, sys, datetime
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "file://" + os.path.join(ROOT, "index.html")
SHOTS = os.path.join(ROOT, "docs", "screenshots")
os.makedirs(SHOTS, exist_ok=True)
CHROME = os.environ.get("CHROME_PATH")  # optional: use an installed Chrome

results = []

def record(tid, name, inp, expected, actual, passed):
    results.append((tid, name, inp, expected, actual, "PASS" if passed else "FAIL"))
    print(f"{tid} {name}: {'PASS' if passed else 'FAIL'} - {actual}")

def fresh(page):
    page.goto(URL)
    page.click("#f-reset")          # restore the simulated sample data
    page.evaluate("document.getElementById('f-msg').textContent=''")

def add(page, block, kwh, litres):
    page.select_option("#f-block", block)
    page.fill("#f-kwh", str(kwh))
    page.fill("#f-litres", str(litres))
    page.click("#f-save")
    return page.inner_text("#f-msg")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME) if CHROME else p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})

    # Baseline screenshots
    fresh(page)
    page.screenshot(path=os.path.join(SHOTS, "01_dashboard_electricity.png"), full_page=True)
    page.evaluate("window.scrollTo(0,0)")
    page.screenshot(path=os.path.join(SHOTS, "01_dashboard_electricity.png"), full_page=True)
    page.click("#btn-water")
    page.screenshot(path=os.path.join(SHOTS, "02_dashboard_water.png"), full_page=True)
    page.click("#btn-elec")

    # T1 Valid reading
    fresh(page)
    before = page.evaluate("HostelMeter.getReadings().length")
    msg = add(page, "Block A", 120, 9000)
    after = page.evaluate("HostelMeter.getReadings().length")
    bar = page.locator('rect.bar[data-block="Block A"]').count()
    record("T1", "Valid reading", "Block A, 120 kWh, 9000 L", "Saved; chart updates",
           f"{msg} | readings {before}->{after}, Block A bars: {bar}",
           msg.startswith("Saved") and after == before + 1)
    page.screenshot(path=os.path.join(SHOTS, "03_valid_reading_saved.png"), full_page=True)

    # T2 Negative value
    fresh(page)
    before = page.evaluate("HostelMeter.getReadings().length")
    msg = add(page, "Block A", -50, 9000)
    after = page.evaluate("HostelMeter.getReadings().length")
    record("T2", "Negative value", "-50 kWh", "Rejected with error message", f"'{msg}', readings unchanged: {before == after}",
           "cannot be negative" in msg and before == after)
    page.locator("#entry").screenshot(path=os.path.join(SHOTS, "04_negative_rejected.png"))

    # T3 Empty / text input
    fresh(page)
    before = page.evaluate("HostelMeter.getReadings().length")
    msg1 = add(page, "Block A", "abc", 9000)
    msg2 = add(page, "Block A", "", 9000)
    after = page.evaluate("HostelMeter.getReadings().length")
    record("T3", "Empty / text input", '"abc" and empty', "Rejected with error message", f"'{msg1}' / '{msg2}'",
           "must be a number" in msg1 and "is required" in msg2 and before == after)
    add(page, "Block A", "abc", 9000)
    page.locator("#entry").screenshot(path=os.path.join(SHOTS, "05_text_rejected.png"))

    # T4 Spike detection
    fresh(page)
    flags_before = int(page.inner_text("#flag-count"))
    msg = add(page, "Block D", 190, 7100)   # Block D normally ~97 kWh
    flags_after = int(page.inner_text("#flag-count"))
    listed = "Block D" in page.inner_text("#flags")
    record("T4", "Spike detection", "Block D, 190 kWh (avg ~97)", "Flagged and listed",
           f"flags {flags_before}->{flags_after}, listed: {listed}, msg flagged: {'flagged' in msg}",
           flags_after == flags_before + 1 and listed)
    page.screenshot(path=os.path.join(SHOTS, "06_spike_flagged.png"), full_page=True)

    # T5 Normal reading
    fresh(page)
    flags_before = int(page.inner_text("#flag-count"))
    msg = add(page, "Block D", 98, 7150)
    flags_after = int(page.inner_text("#flag-count"))
    record("T5", "Normal reading", "Block D, 98 kWh", "Not flagged", f"flags {flags_before}->{flags_after}",
           flags_after == flags_before and "flagged" not in msg)

    # T6 Savings calculator
    fresh(page)
    fn = page.evaluate("HostelMeter.co2(100)")
    page.select_option("#c-block", "Block A")
    page.fill("#c-pct", "20")
    page.dispatch_event("#c-pct", "input")
    kwh_ui = page.inner_text("#c-kwh"); co2_ui = page.inner_text("#c-co2")
    total_a = page.evaluate("HostelMeter.getReadings().filter(r=>r.block==='Block A').reduce((s,r)=>s+r.kwh,0)")
    exp = round(total_a * 0.2 * 0.727, 1)
    record("T6", "Savings calculator", "100 kWh saved; and Block A at 20%", "72.7 kg CO2 for 100 kWh",
           f"co2(100) = {fn} kg; UI: {kwh_ui} -> {co2_ui} (expected {exp} kg)",
           fn == 72.7 and co2_ui.replace(",", "").startswith(str(exp)))
    page.locator(".card.o").nth(1).screenshot(path=os.path.join(SHOTS, "07_savings_calculator.png"))

    # T7 Mobile view
    m = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    fresh(m)
    sw = m.evaluate("document.documentElement.scrollWidth"); iw = m.evaluate("window.innerWidth")
    record("T7", "Mobile view", "390 px wide phone screen", "Readable, no sideways scrolling", f"page width {sw}px, screen {iw}px",
           sw <= iw)
    m.evaluate("window.scrollTo(0,0)")
    m.screenshot(path=os.path.join(SHOTS, "08_mobile_view.png"), full_page=False)

    browser.close()

passed = sum(1 for r in results if r[5] == "PASS")
with open(os.path.join(ROOT, "tests", "test-results.md"), "w") as f:
    f.write(f"# HostelMeter test results\n\nRun on {datetime.date.today().isoformat()} with Playwright (headless Chrome). "
            f"**{passed}/{len(results)} passed.**\n\n| # | Test | Input | Expected | Actual | Result |\n|---|---|---|---|---|---|\n")
    for r in results:
        f.write("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |\n")
print(f"\n{passed}/{len(results)} passed")
sys.exit(0 if passed == len(results) else 1)
