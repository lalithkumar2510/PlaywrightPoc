from playwright.sync_api import sync_playwright

def test_save_session():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://www.amazon.in/")
        page.get_by_role("link", name="Sign in").click()

        print("Login manually (OTP, captcha, etc)...")
        page.pause()


        context.storage_state(path="auth.json")

        print("Session saved!")

        browser.close()

