from playwright.sync_api import Page

def test_login(page: Page):
    page.goto("https://example.com/login")
    page.fill("#username", "admin")
    page.fill("#password", "admin123")
    page.click("button[type='submit']")