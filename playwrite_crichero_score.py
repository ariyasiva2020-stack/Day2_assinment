
from playwright.sync_api import sync_playwright
from datetime import datetime
from urllib.parse import urljoin

print("Starting Cricbuzz Live Score Automation...")
print(f"Started at: {datetime.now()}")

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    try:
        # Open Cricbuzz Live Scores page
        page.goto(
            "https://www.cricbuzz.com/cricket-match/live-scores",
            wait_until="domcontentloaded",
            timeout=60000
        )

        print("\nCricbuzz website opened!")

        # Allow page content to appear
        page.wait_for_timeout(5000)

        # Capture Live Scores page
        page.screenshot(
            path="cricbuzz_live_matches.png",
            full_page=True
        )

        print("Live matches screenshot saved!")

        # Find match links
        match_links = page.locator(
            'a[href*="/live-cricket-scores/"]'
        )

        count = match_links.count()

        print(f"\nTotal match links found: {count}")

        print("\n========== LIVE MATCH DETAILS ==========")

        seen = set()

        for i in range(count):

            link = match_links.nth(i)

            match_name = link.inner_text().strip()
            match_url = link.get_attribute("href")

            if match_name and match_url:

                full_url = urljoin(page.url, match_url)

                if full_url not in seen:

                    seen.add(full_url)

                    print(f"\nMatch {len(seen)}:")
                    print("Details:", match_name)
                    print("URL:", full_url)

        if not seen:
            print("No match links found.")
            print("Page title:", page.title())

    except Exception as e:

        print("Error occurred:", e)

    finally:

        browser.close()
        print("\nBrowser closed.")
