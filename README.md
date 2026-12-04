# Telegram Vacancy Filter Bot

A Telegram bot that screens forwarded or pasted job posts against each user's profile and work constraints. It uses Google Gemini to identify potential blockers, estimate technology-stack fit, and draft an outreach message in the user's preferred language.

## What it does

Set up a profile with `/setup`, then send the bot the text or caption of a vacancy (at least 30 characters). It returns:

- **APPLY**, **MAYBE**, or **SKIP** recommendation
- A stack-match score out of 100
- Contract, payment, and remote-work details found in the post
- Potential blockers and the recruiter’s Telegram handle, if listed
- A concise outreach draft in your configured language for APPLY and MAYBE results

Profiles are stored separately by Telegram user ID in the local `profiles.db` SQLite database. Use `/profile` to review your saved criteria and `/setup` to update them.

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
   ```

   Keep `.env` private; it is excluded from Git by `.gitignore`.

## Run

```bash
python bot.py
```

When the terminal reports that the bot is running, open it in Telegram and send `/start`. The bot uses long polling, so keep the process running while you want it to respond.

## Use

1. Start a chat with your bot and send `/start`.
2. Send `/setup` and answer the four prompts for your target role/stack, constraints, portfolio, and outreach language.
3. Forward a vacancy or paste its full text. Posts shorter than 30 characters are rejected.
4. Read the result and verify the source posting’s details before contacting the recruiter or making a decision.

The bot analyzes message text and captions. It does not extract text from images or other attachments.

## Configuration and limitations

- The candidate profile, hard constraints, stack-match criteria, and outreach language are configured individually with `/setup`.
- The Gemini model is configured in `analyze_vacancy()`.
- Results are AI-generated and may be incomplete or incorrect. Treat the verdict, extracted terms, and generated message as assistance—not legal, employment, or financial advice—and check the original posting yourself.
- Vacancy text is sent to the configured Gemini API for analysis. Do not send sensitive personal information.

## License

No license is currently specified. Contact the repository owner before redistributing or reusing this project.
