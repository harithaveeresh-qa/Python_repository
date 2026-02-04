from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.globalsqa.com/demo-site/draganddrop/#google_vignette")
    page.wait_for_timeout(3000)
    source_img=['//img[@alt="The chalet at the Green mountain lake"]','//img[@alt="Planning the ascent"]']
    for i in source_img:
        target = page.frame_locator('(//iframe[@class="demo-frame"])[1]').locator('//div[@id="trash"]')
        page.frame_locator('(//iframe[@class="demo-frame"])[1]').locator(i).drag_to(target)
        page.wait_for_timeout(2000)
        #source = page.locator(i)
        #target = page.locator('//div[@id="trash"]')
        #source.drag_to(target)