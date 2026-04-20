import re
import time

from playwright.sync_api import sync_playwright, expect


def test_add_to_cart_success():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(storage_state="auth.json")

        page = context.new_page()
        page.goto("https://www.amazon.in/")


        search_box = page.get_by_role("searchbox", name="Search Amazon.in")
        search_box.fill("iphone")
        page.get_by_role("button", name="iphone 17 pro", exact=True).click()

        with page.expect_popup() as page1_info:
            page.get_by_role("link", name="Sponsored Ad - iPhone 17 Pro").first.click()

        page1 = page1_info.value
        page1.wait_for_load_state()

        expect(page1).to_have_title(re.compile("iPhone", re.IGNORECASE))
        page1.get_by_role("button", name="Add to cart").click()

        # Validate added to cart confirmation
        expect(page1.locator("#nav-cart-count")).to_have_text("1")
        page1.close()

        search_box = page.get_by_role("searchbox", name="Search Amazon.in")
        search_box.fill("pixel 9a")
        page.get_by_role("button", name="pixel 9a", exact=True).click()

        with page.expect_popup() as page2_info:
            page.get_by_role("link", name="Pixel 9A").first.click()

        page2 = page2_info.value
        page2.wait_for_load_state()

        expect(page2).to_have_title(re.compile("Pixel", re.IGNORECASE))


        page2.get_by_role("button", name="Add to cart").click()

        expect(page2.locator("#nav-cart-count")).to_have_text("2")

        page2.close()

        page.get_by_role("link", name="item in cart").click()
        expect(page.locator("#nav-cart-count")).to_have_text("2")

        cart_section = page.locator("#sc-active-cart")
        expect(cart_section).to_be_visible()
        product_titles = cart_section.locator("span.a-truncate-cut")

        expect(product_titles.filter(has_text="iPhone")).to_have_count(1)
        expect(product_titles.filter(has_text="Pixel")).to_have_count(1)
        expect(page.get_by_role("button", name="Proceed to Buy")).to_be_visible()

        proceed_btn = page.get_by_role("button", name="Proceed to Buy")

        expect(proceed_btn).to_be_visible()
        proceed_btn.click()

        # Validate navigation
        expect(page).to_have_url(re.compile("checkout", re.IGNORECASE))

        time.sleep(5)

        context.close()
        browser.close()

def test_session_expired():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()

        page = context.new_page()
        page.goto("https://www.amazon.in/")

        expect(page).to_have_url(re.compile("amazon.in"))
        expect(page.locator("#nav-link-accountList-nav-line-1")).to_contain_text("Hello, sign in")
        expect(page.locator("#nav-link-accountList")).to_be_visible()
        time.sleep(5)
        browser.close()