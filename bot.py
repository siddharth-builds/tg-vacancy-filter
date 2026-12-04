import asyncio
import html
import os
import socket
import sqlite3
import ssl
<<<<<<< HEAD
from contextlib import closing
=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
from typing import Literal

import certifi
from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import Message
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)
dp = Dispatcher(storage=MemoryStorage())

DB_PATH = "profiles.db"


def init_db() -> None:
<<<<<<< HEAD
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS user_profiles (
                    user_id INTEGER PRIMARY KEY,
                    role_and_stack TEXT NOT NULL,
                    constraints TEXT NOT NULL,
                    portfolio TEXT NOT NULL,
                    pitch_language TEXT NOT NULL
                )
                """
            )


def save_profile(user_id: int, role_and_stack: str, constraints: str, portfolio: str, pitch_language: str) -> None:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            conn.execute(
                """
                INSERT INTO user_profiles (user_id, role_and_stack, constraints, portfolio, pitch_language)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(user_id) DO UPDATE SET
                    role_and_stack = excluded.role_and_stack,
                    constraints = excluded.constraints,
                    portfolio = excluded.portfolio,
                    pitch_language = excluded.pitch_language
                """,
                (user_id, role_and_stack, constraints, portfolio, pitch_language),
            )


def get_profile(user_id: int) -> dict | None:
    with closing(sqlite3.connect(DB_PATH)) as conn:
=======
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_profiles (
                user_id INTEGER PRIMARY KEY,
                role_and_stack TEXT NOT NULL,
                constraints TEXT NOT NULL,
                portfolio TEXT NOT NULL,
                pitch_language TEXT NOT NULL
            )
            """
        )


def save_profile(user_id: int, role_and_stack: str, constraints: str, portfolio: str, pitch_language: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT INTO user_profiles (user_id, role_and_stack, constraints, portfolio, pitch_language)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                role_and_stack = excluded.role_and_stack,
                constraints = excluded.constraints,
                portfolio = excluded.portfolio,
                pitch_language = excluded.pitch_language
            """,
            (user_id, role_and_stack, constraints, portfolio, pitch_language),
        )


def get_profile(user_id: int) -> dict | None:
    with sqlite3.connect(DB_PATH) as conn:
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM user_profiles WHERE user_id = ?", (user_id,)).fetchone()
        return dict(row) if row else None


class SetupForm(StatesGroup):
    role_and_stack = State()
    constraints = State()
    portfolio = State()
    pitch_language = State()


class VacancyAnalysis(BaseModel):
    verdict: Literal["APPLY", "SKIP", "MAYBE"] = Field(
        description="APPLY if job fits user's stack and respects all user constraints; SKIP if any hard constraint is violated; MAYBE if key details are missing."
    )
    role_title: str = Field(description="Short role title.")
    blockers: list[str] = Field(
        description="Specific mismatches or constraint violations against the user's profile. Empty if none."
    )
    payment_and_format: str = Field(
        description="Contract type, salary/payment method, and remote/location status."
    )
    stack_match_score: int = Field(
        ge=0, le=100, description="0-100 match score against the user's specified target role and stack."
    )
    recruiter_handle: str = Field(
        description="Telegram @handle or contact mentioned in post, or 'Not listed'."
    )
    outreach_pitch: str = Field(
        description="Tailored, concise outreach message in the user's requested pitch language referencing their matching skills and portfolio links, or empty string if verdict is SKIP."
    )


def build_system_prompt(profile: dict) -> str:
    return f"""
You are a strict technical job-screening assistant evaluating a job post for a specific candidate.

Candidate Criteria:
- Target Role & Skills/Stack: {profile['role_and_stack']}
- Hard Constraints / Dealbreakers: {profile['constraints']}
- Portfolio & Links: {profile['portfolio']}
- Preferred Outreach Pitch Language: {profile['pitch_language']}

Rules:
1. Check every requirement in the job post against the candidate's Hard Constraints. If any dealbreaker is violated (e.g. wrong contract type, required relocation/office, minimum years of experience above candidate's limit, restricted country/timezone), set verdict to SKIP and list exact blockers.
2. Score stack_match_score (0-100) strictly against their Target Role & Skills.
3. If verdict is APPLY or MAYBE, write a concise, natural, polite outreach message in {profile['pitch_language']} (no fluff or flattery) highlighting matching skills and their portfolio links.
<<<<<<< HEAD
4. If verdict is SKIP, set outreach_pitch to an empty string.
=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
"""


async def analyze_vacancy(post_text: str, profile: dict) -> VacancyAnalysis:
    response = await client.aio.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Analyze this Telegram job post:\n\n{post_text}",
        config=types.GenerateContentConfig(
            system_instruction=build_system_prompt(profile),
            response_mime_type="application/json",
            response_schema=VacancyAnalysis,
            temperature=0.2,
        ),
    )
    return VacancyAnalysis.model_validate_json(response.text)


@dp.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
<<<<<<< HEAD
    if message.from_user is None:
        return
=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
    profile = get_profile(message.from_user.id)
    if profile:
        await message.answer(
            "Welcome back! Your custom job profile is active.\n\n"
            "• Forward or paste any job post to screen it.\n"
            "• Send /profile to view your saved criteria.\n"
            "• Send /setup to update your criteria."
        )
    else:
        await message.answer(
            "Welcome! Before forwarding job posts, let's set up your personal filter criteria (takes 30 seconds).\n\n"
            "Send /setup to configure your role, stack, and dealbreakers."
        )


@dp.message(Command("profile"))
async def cmd_profile(message: Message) -> None:
<<<<<<< HEAD
    if message.from_user is None:
        return
=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
    profile = get_profile(message.from_user.id)
    if not profile:
        await message.answer("No profile saved yet. Send /setup to create yours.")
        return

    await message.answer(
        f"<b>Your Active Filter Criteria:</b>\n\n"
        f"<b>Role & Stack:</b> {html.escape(profile['role_and_stack'])}\n"
        f"<b>Constraints:</b> {html.escape(profile['constraints'])}\n"
        f"<b>Portfolio:</b> {html.escape(profile['portfolio'])}\n"
        f"<b>Pitch Language:</b> {html.escape(profile['pitch_language'])}\n\n"
        f"Send /setup anytime to edit."
    )


@dp.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Setup cancelled.")


@dp.message(Command("setup"))
async def cmd_setup(message: Message, state: FSMContext) -> None:
    await state.set_state(SetupForm.role_and_stack)
    await message.answer(
        "<b>Step 1/4 — Target Role & Stack</b>\n"
        "What roles, experience level, and tools/skills are you looking for?\n\n"
        "<i>Example: Junior/Mid QA Automation & Python Backend (Playwright, TypeScript, Python, FastAPI, SQL, AI agents)</i>"
    )


@dp.message(SetupForm.role_and_stack, F.text)
async def process_role_stack(message: Message, state: FSMContext) -> None:
<<<<<<< HEAD
    if not message.text:
        return
=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
    await state.update_data(role_and_stack=message.text.strip())
    await state.set_state(SetupForm.constraints)
    await message.answer(
        "<b>Step 2/4 — Hard Constraints & Dealbreakers</b>\n"
        "List your location, contract, timezone, or experience limits so the bot skips bad matches.\n\n"
        "<i>Example: Located in India. Remote only, B2B/contractor or USDT crypto pay. Skip ТК РФ, Moscow office, US-only timezones, or 3+ yrs senior roles.</i>"
    )


@dp.message(SetupForm.constraints, F.text)
async def process_constraints(message: Message, state: FSMContext) -> None:
<<<<<<< HEAD
    if not message.text:
        return
=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
    await state.update_data(constraints=message.text.strip())
    await state.set_state(SetupForm.portfolio)
    await message.answer(
        "<b>Step 3/4 — Portfolio & Links</b>\n"
        "Paste the GitHub, website, or project links you want included in your outreach pitch (or type <code>None</code>)."
    )


@dp.message(SetupForm.portfolio, F.text)
async def process_portfolio(message: Message, state: FSMContext) -> None:
<<<<<<< HEAD
    if not message.text:
        return
=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
    await state.update_data(portfolio=message.text.strip())
    await state.set_state(SetupForm.pitch_language)
    await message.answer(
        "<b>Step 4/4 — Outreach Pitch Language</b>\n"
        "What language should your ready-to-copy reply be written in?\n\n"
        "<i>Example: Russian (concise, professional) or English</i>"
    )


@dp.message(SetupForm.pitch_language, F.text)
async def process_pitch_language(message: Message, state: FSMContext) -> None:
<<<<<<< HEAD
    if message.from_user is None:
        return
    if not message.text:
        return
=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
    data = await state.get_data()
    save_profile(
        user_id=message.from_user.id,
        role_and_stack=data["role_and_stack"],
        constraints=data["constraints"],
        portfolio=data["portfolio"],
        pitch_language=message.text.strip(),
    )
    await state.clear()
    await message.answer(
        "Your custom criteria are saved! Forward or paste any job post now to test it."
    )


@dp.message(F.text | F.caption)
async def handle_vacancy(message: Message) -> None:
    profile = get_profile(message.from_user.id)
    if not profile:
        await message.answer("Please run /setup first so I know your skills and dealbreakers.")
        return

    raw_text = message.text or message.caption or ""
    if len(raw_text.strip()) < 30:
        await message.answer("Send or forward the full job description text.")
        return

<<<<<<< HEAD
    if message.from_user is None:
        return
    profile = get_profile(message.from_user.id)
    if not profile:
        await message.answer("Please run /setup first so I know your skills and dealbreakers.")
        return

=======
>>>>>>> ce46e36d92379de9bf38a13e5603311bcb1cbf82
    status_msg = await message.answer("Analyzing against your profile...")

    try:
        result = await analyze_vacancy(raw_text, profile)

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

        if result.verdict != "SKIP" and result.outreach_pitch:
            lines.append(
                f"\n<b>Draft Pitch (tap to copy):</b>\n<pre>{html.escape(result.outreach_pitch)}</pre>"
            )

        await status_msg.edit_text("\n".join(lines))

    except Exception as exc:
        await status_msg.edit_text(f"Error analyzing post: <code>{html.escape(str(exc))}</code>")


async def main() -> None:
    if not BOT_TOKEN or not GEMINI_API_KEY:
        raise RuntimeError("Set BOT_TOKEN and GEMINI_API_KEY in your .env file.")

    init_db()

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
    print("Multi-user Vacancy Filter Bot is running...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
