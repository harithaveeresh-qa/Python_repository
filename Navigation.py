from playwright.sync_api import sync_playwright
with sync_playwright() as p: 
    
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page=context.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.locator("//input[@name='username']").fill("Admin")
    page.locator("//input[@name='password']").fill("admin123")
    page.locator("//button[@type='submit']").click()
    print(page.title())
    assert "orangehrmlive" in page.url , "URL contains orangehrmlive string"
    


 