# Telegram Vacancy Filter Bot

A universal, multi-user Telegram job and vacancy screener for any career or industry. It compares job posts with each user's role, skills, work preferences, portfolio, and optional CV using Google Gemini, then drafts tailored outreach in the user's preferred language.

The interface and generated analysis are available in Russian and English. Choose a language from `/start` or switch it later with `/lang`.

## What it does

Set up a profile with `/setup`, then send the bot the text or caption of a vacancy (at least 30 characters). The bot supports technology, design, video, marketing, sales, customer support, operations, finance, writing, healthcare, and other fields. It returns:

- One-tap inline presets plus free-text profile setup for any career
- Optional CV/experience summary from pasted text or UTF-8 `.txt` / `.md` files (up to 3,000 characters)
- **APPLY**, **MAYBE**, or **SKIP** recommendation
- Industry and level, plus a calibrated fit score out of 100 with a concrete evidence-based rationale
- Matched and missing requirements, and a short role summary
- Compensation, contract, schedule, and location/work-format details
- Potential dealbreakers and recruiter contact details, if listed
- A tailored outreach draft for APPLY and MAYBE results, with buttons to regenerate it in English or Russian or make it shorter

Profiles and language preferences are stored separately per pseudonymous user key in the local `profiles.db` SQLite database. Use `/profile` to review your saved criteria, update individual fields (including your CV and grammatical gender), or run the full setup again.

## Requirements

- Python 3.10 or later
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- A Google Gemini API key

## Setup

1. Clone the repository and enter its directory:

   ```bash
   git clone https://github.com/siddharth-builds/tg-vacancy-filter.git
   cd tg-vacancy-filter
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

   Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root:

   ```dotenv
   BOT_TOKEN=your_telegram_bot_token
   GEMINI_API_KEY=your_google_gemini_api_key
   GEMINI_FALLBACK_MODEL=gemini-2.5-flash-lite
   ```

   `GEMINI_FALLBACK_MODEL` is optional; it defaults to `gemini-2.5-flash-lite` and is used if the primary model remains unavailable after retries. Keep `.env` private; it is excluded from Git by `.gitignore`.

## Run

```bash
python bot.py
```

When the terminal reports that the bot is running, open it in Telegram and send `/start`. The bot uses long polling, so keep the process running while you want it to respond.

## Use

1. Start a chat with your bot and send `/start`.
2. Send `/setup` and complete the six steps for your target role and skills, work preferences, portfolio or work samples, optional CV summary, pitch language, and grammatical gender. Choose a preset button or type a custom answer at each step. The CV step also accepts UTF-8 `.txt` and `.md` files and stores up to 3,000 characters. Use **Back to Start** on any setup step to clear the active draft and return to the start menu.
3. Forward a vacancy or paste its full text. Posts shorter than 30 characters are rejected. The bot cannot read a vacancy from a link alone; for a link with little descriptive text, paste or forward the full vacancy.
4. Review the detailed breakdown. For APPLY and MAYBE results, use the contact button (when a Telegram handle is listed) or regenerate the draft pitch with the action buttons.

The bot analyzes message text and captions. It does not extract text from images or other attachments.

## Configuration and limitations

- The candidate profile, work preferences, relevant experience, grammatical gender, and outreach language are configured individually with `/setup`; no software-engineering background is assumed.
- The primary Gemini model is configured in `bot.py`; set `GEMINI_FALLBACK_MODEL` to override the fallback.
- Temporary Gemini 429/503 errors are retried with exponential backoff; persistent primary-model 503 errors use the configured fallback model.
- Results are AI-generated and may be incomplete or incorrect. Treat the verdict, extracted terms, and generated message as assistance—not legal, employment, or financial advice—and check the original posting yourself.
- Sanitized vacancy text and saved profile details (including any CV summary) are sent to the configured Gemini API for analysis and pitch generation.

## Privacy & PII Safety

- Profiles and language settings are keyed in SQLite by an HMAC-SHA256 pseudonym derived from the Telegram user ID and the bot token; the raw user ID is not stored.
- Before profile fields are saved or vacancy text is sent to Gemini, regex-based redaction masks email addresses, phone numbers, and supported government/tax ID patterns. Public `https://` links and `@handles` are preserved.
- Redaction is a best-effort safeguard, not a guarantee. Do not upload government IDs, home addresses, confidential NDA documents, or other sensitive information.
- Use `/delete_data` or the button in `/profile` to confirm deletion of your saved profile and CV data. The bot also clears that user's FSM state.

## License

No license is currently specified. Contact the repository owner before redistributing or reusing this project.
