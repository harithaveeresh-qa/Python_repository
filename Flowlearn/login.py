from playwright.sync_api import sync_playwright
import re

with  sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://www.demoblaze.com/index.html")
    page.locator('//a[text()="Log in"]').click()
    page.locator("//input[@id='loginusername']").fill("Harithaveeresh")
    page.locator("//input[@id='loginpassword']").fill("harithapass")
    page.get_by_role('button', name=re.compile('Log in', re.IGNORECASE)).click()
   
    #Add a phone to the cart
    page.get_by_text("Phones",exact=True).click()
    page.get_by_role("link", name="Nokia lumia 1520").click()
    phone_selected = page.locator("//h2").text_content().strip()
    page.get_by_text("Add to cart").click()
    print(page.title())
    page.get_by_text("Cart",exact=True).click()

    #phone_in_cart =page.locator("//tr/td[2]").nth(0).text_content().strip()
    #assert phone_selected == phone_in_cart,"Phone successfully added to the cart"
    #page.get_by_text("Delete",exact=True).click()

    #Add a laptop to the cart
    page.get_by_role("link", name="Home ").click()
    page.get_by_text("Laptops",exact=True).click()
    page.locator("#tbodyid a[href*='idp_']").nth(4).click()

    laptop_selected = page.locator("//h2").text_content().strip()
    page.get_by_text("Add to cart").click()
    print(page.title())
    page.get_by_text("Cart",exact=True).click()
    #laptop_in_cart =page.locator("//tr/td[2]").nth(0).text_content().strip()
    #assert laptop_selected == laptop_in_cart,"Laptop successfully added to the cart"
    #page.get_by_text("Delete",exact=True).click()