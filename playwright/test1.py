import re
import time

from playwright.sync_api import sync_playwright, expect


def test_testrun2():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(storage_state="auth.json")

        page = context.new_page()
        page.goto("https://www.amazon.in/")

        # ---------- Search iPhone ----------
        search_box = page.get_by_role("searchbox", name="Search Amazon.in")
        search_box.fill("iphone")
        page.get_by_role("button", name="iphone 17 pro", exact=True).click()

        with page.expect_popup() as page1_info:
            page.get_by_role("link", name="Sponsored Ad - iPhone 17 Pro").first.click()

        page1 = page1_info.value
        page1.wait_for_load_state()

        # ✅ Assertion: Validate correct product page
        expect(page1).to_have_title(re.compile("iPhone", re.IGNORECASE))
        page1.get_by_role("button", name="Add to cart").click()

        # ✅ Assertion: Validate added to cart confirmation
        expect(page1.locator("#nav-cart-count")).to_have_text("1")
        page1.close()

        # ---------- Search Pixel ----------
        search_box = page.get_by_role("searchbox", name="Search Amazon.in")
        search_box.fill("pixel 9a")
        page.get_by_role("button", name="pixel 9a", exact=True).click()

        with page.expect_popup() as page2_info:
            page.get_by_role("link", name="Pixel 9A").first.click()

        page2 = page2_info.value
        page2.wait_for_load_state()

        # ✅ Assertion: Validate correct product page
        expect(page2).to_have_title(re.compile("Pixel", re.IGNORECASE))


        page2.get_by_role("button", name="Add to cart").click()

        # ✅ Assertion: Validate added to cart confirmation
        expect(page2.locator("#nav-cart-count")).to_have_text("2")

        page2.close()

        # ---------- Go to Cart ----------
        page.get_by_role("link", name="item in cart").click()

        # ✅ Assertion: Cart has exactly 2 items
        expect(page.locator("#nav-cart-count")).to_have_text("2")

        # Target ONLY active cart section
        cart_section = page.locator("#sc-active-cart")

        # Wait for cart to load properly
        expect(cart_section).to_be_visible()

        # Get product titles inside cart
        product_titles = cart_section.locator("span.a-truncate-cut")

        # Debug (optional)
        print(product_titles.all_inner_texts())

        # Assertions
        expect(product_titles.filter(has_text="iPhone")).to_have_count(1)
        expect(product_titles.filter(has_text="Pixel")).to_have_count(1)

        # Optional: Proceed to buy validation
        expect(page.get_by_role("button", name="Proceed to Buy")).to_be_visible()

        time.sleep(5)

        context.close()
        browser.close()