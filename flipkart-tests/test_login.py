# import pytest
# import asyncio
# from playwright.async_api import async_playwright
# from playwright.async_api import expect, Page

# async def test_login(page:Page):
#     # async with async_playwright() as p:
#     await page.goto("https://www.flipkart.com/")
#     # page.locator("//div[contains(@class, '_7dzyg2u')]").click()
#     print("clicked")
#     await page.get_by_text("Login", exact=True).wait_for(state="visible")
#     print("clicked 1")

#     page.wait_for_timeout(3000)

    
import pytest
from playwright.async_api import async_playwright, expect

userName="standard_user"
password = "secret_sauce"

@pytest.mark.asyncio
async def test_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://www.saucedemo.com/")
        await page.locator("input[placeholder='Username']").fill(userName)
        await page.locator("input[placeholder='Password']").fill(password)
        await page.locator("input[type='submit']").click()
        await page.wait_for_timeout(1000)
        await expect(page.locator("[data-test='title']")).to_have_text("Products")
        await page.wait_for_timeout(3000)

@pytest.mark.asyncio
async def test_add_to_cart():
    print("hello 123")
