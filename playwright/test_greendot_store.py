
from playwright.sync_api import Playwright, sync_playwright, expect


def test_run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Navigate and assert page loaded
    page.goto("https://deloittegreendotshop.foxboxrewards.com/")
    expect(page).to_have_url("https://deloittegreendotshop.foxboxrewards.com/")

    # Click first product and assert product page
    page.locator("div:nth-child(2) > .product-default > figure > a").first.click()
    expect(page.locator("text=Add to Cart")).to_be_visible()

    # Select size and add to cart
    page.get_by_role("link", name="M", exact=True).click()
    page.get_by_role("link", name="Add to Cart").click()

    # Assert item added (example: cart count or success message)
    expect(page.locator("text=added")).to_be_visible()

    # Add second product
    page.get_by_role("link", name="Home").click()
    expect(page).to_have_url("https://deloittegreendotshop.foxboxrewards.com/")

    page.locator("div:nth-child(3) > .product-default > figure > a").first.click()
    expect(page.locator("text=Add to Cart")).to_be_visible()
    page.get_by_role("link", name="Add to Cart").click()

    # Add third product
    page.get_by_role("link", name="Home").click()
    page.locator("div:nth-child(4) > .product-default > figure > a").first.click()
    expect(page.locator("text=Add to Cart")).to_be_visible()
    page.get_by_role("link", name="Add to Cart").click()

    # Place order
    page.get_by_role("button", name="Place Order").click()
    expect(page.locator("text=Add New Address")).to_be_visible()

    # Add address
    page.get_by_text("+ Add New Address").click()

    page.get_by_role("textbox", name="Name*").fill("lalith")
    page.get_by_role("textbox", name="Mobile No*").fill("9876543210")
    page.get_by_role("textbox", name="Pin Code*").fill("600060")
    page.get_by_role("textbox", name="Address (House No, Building,").fill("1/727,lk street")
    page.get_by_role("textbox", name="City*").fill("chennai")
    page.get_by_role("textbox", name="State*").fill("tamil nadu")
    page.get_by_role("radio", name="Home").check()

    page.get_by_role("button", name="Save Address").click()

    # Assert address saved (adjust based on actual UI)
    expect(page.locator("text=lalith")).to_be_visible()

    # Continue checkout
    page.get_by_role("img").nth(2).click()
    page.get_by_role("link", name="Continue").click()

    # Final assertion (example: payment page or order summary)
    expect(page).to_have_url(lambda url: "checkout" in url or "payment" in url)

    context.close()
    browser.close()


with sync_playwright() as playwright:
    test_run(playwright)
