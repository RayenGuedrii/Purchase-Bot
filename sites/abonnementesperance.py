from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError


PRODUCT_URL = "https://abonnementesperance.com/evenement/abonnement-tribune"


def open_product(page: Page):
    print("[SITE] Opening Abonnement Tribune...")
    page.goto(
        PRODUCT_URL,
        wait_until="domcontentloaded",
        timeout=60000
    )


def is_sold_out(page: Page) -> bool:
    """
    Check whether the Tribune subscription is sold out.
    """

    text = page.locator("body").inner_text().lower()

    sold_out_words = [
        "sold out",
        "épuisé",
        "indisponible",
        "la vente est clôturée"
    ]

    for word in sold_out_words:
        if word in text:
            return True

    return False


def is_available(page: Page) -> bool:
    """
    Product is considered available when the page
    no longer indicates that it is sold out.
    """

    return not is_sold_out(page)


def get_quantity_inputs(page: Page):
    """
    Find possible quantity inputs on the product page.
    """

    selectors = [
        "input[type='number']",
        "input[name*='quantity']",
        "input[name*='qty']"
    ]

    for selector in selectors:
        inputs = page.locator(selector)

        if inputs.count() > 0:
            return inputs

    return None


def select_quantity(page: Page, quantity: int):
    """
    Try to select the requested quantity.
    """

    inputs = get_quantity_inputs(page)

    if inputs is None:
        print("[SITE] No quantity input detected.")
        return False

    try:
        input_element = inputs.first

        input_element.fill(str(quantity))

        print(f"[SITE] Quantity selected: {quantity}")

        return True

    except Exception as error:
        print(f"[SITE] Could not select quantity: {error}")

        return False


def add_to_cart(page: Page) -> bool:
    """
    Find and click the add-to-cart button.
    """

    selectors = [
        "button:has-text('Ajouter au panier')",
        "button:has-text('Add to cart')",
        "input[value*='Ajouter au panier']",
        "input[value*='Add to cart']"
    ]

    for selector in selectors:

        try:

            button = page.locator(selector).first

            if button.count() > 0 and button.is_visible():

                button.click()

                print("[SITE] Product added to cart.")

                return True

        except Exception:
            continue

    print("[SITE] Add-to-cart button not found.")

    return False


def go_to_checkout(page: Page) -> bool:
    """
    Open the checkout page.
    """

    selectors = [
        "a:has-text('Check out')",
        "a:has-text('Checkout')",
        "button:has-text('Checkout')",
        "a:has-text('Valider ma commande')",
        "button:has-text('Valider ma commande')"
    ]

    for selector in selectors:

        try:

            element = page.locator(selector).first

            if element.count() > 0 and element.is_visible():

                element.click()

                page.wait_for_load_state(
                    "domcontentloaded",
                    timeout=30000
                )

                print("[SITE] Checkout opened.")

                return True

        except Exception:
            continue

    print("[SITE] Checkout button not found.")

    return False


def detect_payment_page(page: Page) -> bool:
    """
    Detect the payment/checkout stage.
    """

    url = page.url.lower()

    payment_keywords = [
        "payment",
        "paiement",
        "checkout",
        "commande"
    ]

    for keyword in payment_keywords:

        if keyword in url:
            return True

    text = page.locator("body").inner_text().lower()

    payment_words = [
        "carte bancaire",
        "numéro de carte",
        "card number",
        "payment method",
        "mode de paiement"
    ]

    for word in payment_words:

        if word in text:
            return True

    return False


def wait_for_manual_payment(page: Page):
    """
    Stop automation and let the user complete
    card / OTP / 3-D Secure manually.
    """

    print()
    print("=" * 60)
    print("💳 PAYMENT PAGE DETECTED")
    print("=" * 60)
    print()
    print("Complete the payment manually in the browser.")
    print("Do NOT close the browser.")
    print()
    print("The bot will not enter or store card information.")
    print("=" * 60)

    input("\nPress ENTER after completing the payment... ")

    print("[SITE] Checking order result...")

    page.wait_for_timeout(3000)

    text = page.locator("body").inner_text().lower()

    success_words = [
        "commande confirmée",
        "order confirmed",
        "paiement réussi",
        "payment successful",
        "merci pour votre commande",
        "thank you"
    ]

    for word in success_words:

        if word in text:

            print()
            print("✅ ORDER SUCCESSFULLY COMPLETED")
            print()

            return True

    print()
    print("⚠️ Payment result could not be detected automatically.")
    print("Please verify your order manually.")
    print()

    return False