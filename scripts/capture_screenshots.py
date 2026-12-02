from pathlib import Path
from playwright.sync_api import sync_playwright

OUTPUT = Path("docs/screenshots")
OUTPUT.mkdir(parents=True, exist_ok=True)
BASE = "http://127.0.0.1:5000"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    page.goto(f"{BASE}/login", wait_until="networkidle", timeout=120000)
    page.screenshot(path=str(OUTPUT / "01-phoenix-v6-login.png"), full_page=True)

    page.get_by_role("button", name="Teacher").click()
    page.locator("#username").fill("teacher@phoenix.local")
    page.locator("#password").fill("teacher123")
    page.locator('form button[type="submit"]').click()
    page.wait_for_load_state("networkidle", timeout=30000)
    page.screenshot(path=str(OUTPUT / "02-phoenix-v6-teacher-dashboard.png"), full_page=True)
    browser.close()

print("Captured Project Phoenix V6 login and teacher dashboard screens.")
