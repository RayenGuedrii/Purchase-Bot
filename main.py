import json
import time

from playwright.sync_api import sync_playwright

from sites import teskerti


def main():

    with open("config.json", "r", encoding="utf-8") as file:
        config = json.load(file)

    url = config["product_url"]
    quantity = config["quantity"]
    interval = config["poll_interval_seconds"]

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        context = browser.new_context()

        page = context.new_page()

        print("======================================")
        print("       PURCHASE BOT - TESKERTI")
        print("======================================")

        teskerti.open_product(page, url)

        while True:

            print("\nChecking availability...")

            if teskerti.is_available(page):

                print("🟢 PRODUCT AVAILABLE!")

                if teskerti.select_quantity(
                    page,
                    quantity
                ):

                    print("Quantity selected.")

                    if teskerti.add_to_cart(page):

                        print()
                        print("🛒 PRODUCT ADDED TO CART")
                        print()
                        print("Browser will remain open.")
                        print("Continue checkout manually for this test.")

                        break

                else:
                    print("Could not select quantity.")

            else:

                print("🔴 Product unavailable.")

                time.sleep(interval)

                page.reload(
                    wait_until="domcontentloaded"
                )

        input("\nPress ENTER to close the browser...")

        browser.close()


if __name__ == "__main__":
    main()