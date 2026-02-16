from playwright.sync_api import sync_playwright


def test_purchase():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("1️⃣ Переходим на сайт")
        page.goto("https://www.saucedemo.com/")

        print("2️⃣ Заполняем логин")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        print("3️⃣ Товар в корзину")
        page.click("#add-to-cart-sauce-labs-bolt-t-shirt")
        page.click("#shopping_cart_container")

        print("4️⃣ Checkout")
        page.click("#checkout")
        page.fill("#first-name", "Anna")
        page.fill("#last-name", "Mock")
        page.fill("#postal-code", "Moscow")
        page.click("#continue")
        page.click("#finish")

        print("5️⃣ Проверяем успех")
        success_text = page.locator("h2").inner_text()
        assert "Thank you for your order!" in success_text
        print("✅ ПОКУПКА УСПЕШНА!")

        browser.close()
test_purchase()
print("🏁 СКРИПТ ЗАВЕРШЕН")