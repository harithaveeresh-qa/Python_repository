import time


from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://uncodemy.com/")
    cat=page.locator("//span[text()='CATEGORIES']")
    scat=page.locator('(//a[text()="Software Testing"])[1]')

 #Navigate to different courses under Software Testing
    st = page.locator('(//a[text()="Software Testing"])[2]')
    mt = page.get_by_role("link", name="Manual Testing")
    at = page.get_by_role("link", name="Automation Testing")
    istqb = page.get_by_role("link", name="ISTQB Training")
    m_S = page.get_by_role("link", name="Manual + Selenium")
    smlist = [st, mt, at, istqb, m_S]

    for course in smlist:
        cat.hover()
        time.sleep(1)
        scat.hover()
        time.sleep(1)
        course.click()
        time.sleep(2) 
        print(page.locator("//h1").text_content())
        page.go_back()
        time.sleep(2)