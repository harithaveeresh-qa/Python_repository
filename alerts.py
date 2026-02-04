from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://demo.automationtesting.in/Alerts.html")
    page.wait_for_timeout(2000)
    #context.clear_cookies()
    def handle_alert(dialog):
        print(dialog.message)
        dialog.accept()

    page.on("dialog", handle_alert)

    page.click('//button[@onclick="alertbox()"]')

    # ---- CONFIRM ALERT ----
    page.get_by_role("link", name="Alert with OK & Cancel").click()

    page.on("dialog", lambda dialog: dialog.accept())

    page.get_by_text("click the button to display a confirm box").click()