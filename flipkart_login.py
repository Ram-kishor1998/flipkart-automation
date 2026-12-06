import pytest

from playwright.sync_api import expect, Page

def test_login(page:Page):
    page.goto("https://www.flipkart.com/")
    page.locator(".jwCbxy").fill("8307480004")
    page.get_by_role("button", name="CONTINUE").click()

    page.wait_for_timeout(3000)
