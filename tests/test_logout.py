from playwright.sync_api import Page

def test_logout(page: Page):
    # Open application
    page.goto("https://example.com/login")

    # Login
    page.fill("#username", "admin")
    page.fill("#password", "admin123")
    page.click("button[type='submit']")

    # Click logout button
    page.click("#logout")

    # Verify user redirected to login page
    assert "login" in page.url