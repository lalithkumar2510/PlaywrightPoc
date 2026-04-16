import re
from playwright.sync_api import Playwright, sync_playwright, expect


def test_run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.amazon.in/")
    page.get_by_role("link", name="Sign in", exact=True).click()
    page.get_by_role("textbox", name="Enter mobile number or email").click()
    page.get_by_role("textbox", name="Enter mobile number or email").fill("6383647238")
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("link", name="Resend OTP").click()
    page.get_by_role("textbox", name="Enter OTP").click()
    page.get_by_role("textbox", name="Enter OTP").fill("728433")
    page.get_by_role("button", name="Verify OTP Button").click()
    page.get_by_role("searchbox", name="Search Amazon.in").click()
    page.get_by_role("searchbox", name="Search Amazon.in").fill("iphone")
    page.get_by_role("button", name="iphone 17 pro", exact=True).click()
    with page.expect_popup() as page1_info:
        page.get_by_role("link", name="Sponsored Ad - iPhone 17 Pro 256 GB: 15.93 cm (6.3″) Display with Promotion up").click()
    page1 = page1_info.value
    page1.get_by_role("button", name="Add to cart").click()
    page1.get_by_role("link", name="Exit this panel and return to").click()
    page1.close()
    page.get_by_role("searchbox", name="Search Amazon.in").click()
    page.get_by_role("searchbox", name="Search Amazon.in").fill("sam")
    page.get_by_role("button", name="samsung s24 ultra 5g mobile").click()
    with page.expect_popup() as page2_info:
        page.get_by_role("link", name="Galaxy S25 Ultra 5G AI Smartphone (Titanium Silverblue, 12GB RAM, 256GB Storage), 200MP Camera, S Pen Included, Long Battery Life", exact=True).click()
    page2 = page2_info.value
    page2.goto("https://www.amazon.in/Samsung-Smartphone-Silverblue-Snapdragon-ProVisual/dp/B0DSKNKCYX/ref=sr_1_1?crid=2VJDPNGY1L3PW&dib=eyJ2IjoiMSJ9.UOUXSnGPrLMqiYfNJzi3oAeYg-kHSqS6Q_NxqHXHUR5sujv1BXajg4AdLSM6HBOYz0onX0tYNbvbl3XioS0UwKEe22fjkS-kE5LKD3nWEOm2mrbqyzJAdDib7SLvvM4KHLJXuotGo_J5HTFmMEcrsI1PRT0OgXCntQIXNlrJ1WPqoNwCi-KVoueP69pGfjf70WPak1KN5pNpBhh0DT3hEFPiQzDRFFhEodYe4Ew0eGY.FhvP-H4LhQhFq0zWjWxvvEzunRY3-uwAc6V2LHXXQmU&dib_tag=se&keywords=samsung%2Bs24%2Bultra%2B5g%2Bmobile&qid=1776327492&sprefix=sam%2Caps%2C640&sr=8-1&th=1")
    page2.locator("#ppd").click()
    page2.locator("#hctp-attach-popover-light-box").click()
    page2.get_by_label("Exit this panel and return to").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    test_run((playwright))
