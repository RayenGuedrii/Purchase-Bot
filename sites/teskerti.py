from playwright.sync_api import Page


def open_product(page: Page, url: str):
    print("[TESKERTI] Opening product page...")
    page.goto(
        url,
        wait_until="domcontentloaded",
        timeout=60000
    )


def is_available(page: Page) -> bool:
    text = page.locator("body").inner_text().lower()

    unavailable_words = [
        "sold out",
        "épuisé",
        "indisponible",
        "rupture de stock"
    ]

    for word in unavailable_words:
        if word in text:
            return False

    return True


def select_quantity(page: Page, quantity: int):
    print(f"[TESKERTI] Selecting quantity: {quantity}")

    inputs = page.locator("input[type='number']")

    if inputs.count() == 0:
        print("[TESKERTI] Quantity field not found.")
        return False

    try:
        inputs.first.fill(str(quantity))
        return True

    except Exception as error:
        print(f"[TESKERTI] Quantity error: {error}")
        return False


def add_to_cart(page: Page):
    selectors = [
        "button:has-text('Ajouter au panier')",
        "button:has-text('Add to cart')",
        "input[value*='Ajouter au panier']"
    ]

    for selector in selectors:

        try:
            button = page.locator(selector).first

            if button.is_visible():
                button.click()

                print("[TESKERTI] Added to cart.")
                return True

        except Exception:
            continue

    print("[TESKERTI] Add-to-cart button not found.")
    return False