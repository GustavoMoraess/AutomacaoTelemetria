from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    context = browser.new_context()

    page = context.new_page()

    page.goto(
        "https://its00174.itstransdata.com/ITSReports"
    )

    input(
        "Faça login e pressione ENTER..."
    )

    context.storage_state(
        path="transdata_login.json"
    )

    print("Sessão salva!")

    browser.close()