from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    context = browser.new_context()
    page.goto("https://demo.automationtesting.in/Register.html")
    #page.set_viewport_size({"width": 1920, "height": 1080})
    page.locator('//input[@placeholder="First Name"]').fill("Haritha")
    page.locator('//input[@placeholder="Last Name"]').fill("Veeresh")
    page.locator('//textarea[@ng-model="Adress"]').fill("Hyderbad")
    page.locator('//input[@type="email"]').fill("harithaveeresh@gmail.com")
    page.locator('//input[@type="tel"]').fill("9100955774")
    page.locator('//input[@value="FeMale"]').click()
    page.locator('//input[@value="Cricket"]').check()

    page.wait_for_timeout(2000)
    page.locator('//input[@value="Cricket"]').uncheck()
    page.wait_for_timeout(2000)
    
    page.select_option('//select[@placeholder="Year"]',value="1918")
    page.wait_for_timeout(2000)
    page.select_option('//select[@placeholder="Month"]',value="May")
    page.wait_for_timeout(2000)
    page.select_option('//select[@placeholder="Day"]',value="11")
    #page.locator('//select[@placeholder="Day"]').scroll_into_view_if_needed()
    page.set_input_files('//input[@id="imagesrc"]',"C://Users//HARITHA.B//Downloads//NotebookLM Mind Map.png")
    page.wait_for_timeout(5000)



