import asyncio
import html
import os
from typing import Literal

import socket
import ssl
import certifi
from aiogram.client.session.aiohttp import AiohttpSession

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)
dp = Dispatcher()


class VacancyAnalysis(BaseModel):
    verdict: Literal["APPLY", "SKIP", "MAYBE"] = Field(
        description="APPLY if remote international B2B/crypto friendly and stack aligns; SKIP if ТК РФ, Moscow office, or strict 3+ yrs senior; MAYBE if unclear."
    )
    role_title: str = Field(description="Short role title in English.")
    blockers: list[str] = Field(
        description="Hard blockers for an Indian remote contractor (e.g. 'ТК РФ contract', 'Moscow office required', '3+ years commercial exp'). Empty if none."
    )
    payment_and_format: str = Field(
        description="Contract type, payment method (B2B/USDT/ТК РФ), and remote status."
    )
    stack_match_score: int = Field(
        ge=0, le=100, description="0-100 match score against Python, FastAPI, Polars, Playwright, TypeScript, Gemini API, Make.com."
    )
    recruiter_handle: str = Field(
        description="Telegram @handle or contact mentioned in post, or 'Not listed'."
    )
    russian_pitch: str = Field(
        description="Tailored, concise Russian outreach message referencing matching stack and portfolio (GitHub: siddharth-builds, NanoScripts, ListKit), or empty string if verdict is SKIP."
    )


SYSTEM_PROMPT = """
You are a technical job-screening assistant for Siddharth (23, Ahilyanagar, India; BCA graduate, MCA AI/ML student).
Candidate profile:
- Stack: Python, TypeScript, JavaScript, Playwright (E2E/API, mocking, Docker), FastAPI, Polars, Gemini API (structured outputs), Make.com webhooks, SQL, Git.
- Projects: NanoScripts (https://nanoscripts-home.vercel.app/), ListKit (https://listkit-navy.vercel.app/), GitHub (https://github.com/siddharth-builds).
- Languages: Fluent English, basic reading/writing Russian (A2).
- Hard Legal Constraints: Located in India. CANNOT sign Russian Labor Code (ТК РФ) contracts, CANNOT work in a Moscow/RF office, CANNOT pass Russian bank/telecom security clearance. CAN work remotely via B2B/contractor agreements and receive USDT/crypto or international transfers.

Analyze the forwarded Telegram job posting strictly against these constraints. If verdict is APPLY or MAYBE, write a natural, polite Russian outreach message tailored to the post's exact requirements without flattery.
"""


async def analyze_vacancy(post_text: str) -> VacancyAnalysis:
    response = await client.aio.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Analyze this Telegram job post:\n\n{post_text}",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=VacancyAnalysis,
            temperature=0.2,
        ),
    )
    if response.text is None:
        raise RuntimeError("Gemini returned no text response")
    return VacancyAnalysis.model_validate_json(response.text)


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Forward or paste any Russian/English Telegram job post here. "
        "I will check for ТК РФ / location blockers, score your stack fit, and draft a Russian reply."
    )


@dp.message(F.text | F.caption)
async def handle_vacancy(message: Message) -> None:
    raw_text = message.text or message.caption or ""
    if len(raw_text.strip()) < 30:
        await message.answer("Send or forward the full job description text.")
        return

    status_msg = await message.answer("Analyzing post...")

    try:
        result = await analyze_vacancy(raw_text)

        badge = {"APPLY": "🟢 APPLY", "MAYBE": "🟡 MAYBE", "SKIP": "🔴 SKIP"}[result.verdict]
        blockers_text = (
            "\n".join(f"• {html.escape(b)}" for b in result.blockers)
            if result.blockers
            else "• None detected"
        )

        lines = [
            f"<b>{badge} — {html.escape(result.role_title)}</b>",
            f"<b>Stack Fit:</b> {result.stack_match_score}/100",
            f"<b>Format/Pay:</b> {html.escape(result.payment_and_format)}",
            f"<b>Contact:</b> {html.escape(result.recruiter_handle)}",
            f"\n<b>Blockers / Notes:</b>\n{blockers_text}",
        ]

        if result.verdict != "SKIP" and result.russian_pitch:
            lines.append(
                f"\n<b>Draft Pitch (tap to copy):</b>\n<pre>{html.escape(result.russian_pitch)}</pre>"
            )

        await status_msg.edit_text("\n".join(lines))

    except Exception as exc:
        await status_msg.edit_text(f"Error analyzing post: <code>{html.escape(str(exc))}</code>")


async def main() -> None:
    if not BOT_TOKEN or not GEMINI_API_KEY:
        raise RuntimeError("Set BOT_TOKEN and GEMINI_API_KEY in your .env file.")

    ssl_context = ssl.create_default_context(cafile=certifi.where())
    session = AiohttpSession()
    session._connector_init["family"] = socket.AF_INET
    session._connector_init["ssl"] = ssl_context
    session._connector_init["force_close"] = True

    bot = Bot(
        token=BOT_TOKEN,
        session=session,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    print("Bot is running! Message @personnel_vacancy_filter_bot on Telegram...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())