# Telebot

A small Telegram bot and an Amazon scraping utility.

## Project Overview

- **Telegram bot**: implemented in `main.py`. It accepts user text messages, searches YouTube for relevant videos using the YouTube Data API, and uses OpenAI to pick the best video title. The bot replies with the selected video link.
- **Amazon scraper**: located in `Amazon/scrapping.py`. Uses Selenium to scrape Amazon search results (looks for "Sponsored" items) and saves them to `sponsored_products.csv`.

## Files

- [main.py](main.py#L1-L200): Telegram bot core.
- [requirements.txt](requirements.txt#L1-L10): minimal requirements (may need additions listed below).
- [Amazon/scrapping.py](Amazon/scrapping.py#L1-L200): Amazon scraping script.
- [Telegran_name.txt](Telegran_name.txt#L1): bot username reference.

## Dependencies

Recommended Python packages (install with pip):

```bash
pip install -r requirements.txt
pip install google-api-python-client openai python-dotenv selenium pandas
```

Note: `requirements.txt` currently lists `python-telegram-bot==13.7` and `python-dotenv`. Add other packages above if not present.

## Configuration

Create a `.env` file in the project root with these variables:

```
TOKEN=<your-telegram-bot-token>
YOUTUBE_API_KEY=<your-youtube-data-api-key>
OPENAI_API_KEY=<your-openai-api-key>
```

Keep your keys secret and do not commit `.env` to source control.

## Running the Telegram bot

1. Ensure dependencies are installed and `.env` is configured.
2. Run:

```bash
python main.py
```

The bot uses polling (long-poll). It prints "✅ Bot is now running..." when started.

## Using the Amazon scraper

1. Update `CHROMEDRIVER_PATH` in `Amazon/scrapping.py` to point to your ChromeDriver executable.
2. Make sure ChromeDriver version matches your Chrome browser.
3. Run the script (from project root):

```bash
python Amazon/scrapping.py
```

The script saves `sponsored_products.csv` in the `Amazon/` folder.

## Notes & Recommendations

- The bot code uses the OpenAI client in a newer SDK style; verify your installed `openai` package supports `OpenAI(api_key=...)` and `client.chat.completions.create(...)` or adapt to your installed SDK.
- Consider pinning additional dependencies in `requirements.txt` for reproducibility.
- For production bots, use webhooks instead of polling and secure the environment variables properly.

## Next steps

- Add error handling and logging in `main.py` for API failures.
- Add a requirements update including `google-api-python-client`, `openai`, `selenium`, and `pandas`.
- Add a short CONTRIBUTING or NOTES file describing how to obtain API keys.

---

If you want, I can: update `requirements.txt`, add a `.env.example`, or create a small script to validate credentials. Which would you like next?
