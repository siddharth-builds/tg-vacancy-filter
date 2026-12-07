from __future__ import annotations

from typing import Any


MESSAGES: dict[str, dict[str, str]] = {
    "en": {
        "daily_limit": "You've reached the daily limit of {limit} AI requests. It resets at 00:00 UTC.",
        "cooldown": "Please wait {seconds} seconds before another AI request.",
        "setup_role": (
            "<b>Step 1/6 — Target Role & Core Skills</b>\n"
            "Choose a broad preset or type any profession, seniority, and key skills/tools.\n"
            "<i>Examples: Accountant, Nurse, Recruiter, Editor, Designer, Engineer.</i>"
        ),
        "setup_constraints": (
            "<b>Step 2/6 — Work Preferences & Dealbreakers</b>\n"
            "Choose a preset or type your location, schedule, contract, and experience limits. "
            "If none of the presets fit, just type your own conditions in free text "
            "(e.g., full-time, 2/2 or 3/3 shift schedule, no business trips, flexible mornings, from $1,500)."
        ),
        "setup_portfolio": (
            "<b>Step 3/6 — Portfolio, LinkedIn or Work Samples</b>\n"
            "Paste any URLs or text describing work samples to include in your outreach pitch."
        ),
        "setup_cv_summary": (
            "<b>Step 4/6 — CV / Experience Summary (Optional)</b>\n"
            "Paste up to 3,000 characters, upload a UTF-8 .txt or .md file, or skip.\n"
            "<i>Do not include government IDs, home addresses, or confidential NDA documents. "
            "Emails and phone numbers are automatically redacted before AI analysis.</i>"
        ),
        "setup_pitch_language": (
            "<b>Step 5/6 — Outreach Pitch Language</b>\n"
            "Choose a language or type another one (for example Spanish, German, or Hindi)."
        ),
        "setup_gender": (
            "<b>Step 6/6 — Gender for Generated Text</b>\n"
            "Choose the grammatical gender to use in first-person generated text."
        ),
        "choice_role_software": "Software / QA / Data",
        "choice_role_design": "Design / Video / Content",
        "choice_role_marketing": "Marketing / Sales / Support",
        "choice_remote": "Remote Only (No Office/Relocation)",
        "choice_contract": "International Contractor / Crypto / B2B",
        "choice_level": "Entry / Mid Level Only (Skip Senior 3+ yrs)",
        "choice_skip": "Skip (None)",
        "choice_skip_cv": "Skip CV (Optional)",
        "choice_match_language": "Match Post Language (Auto)",
        "choice_english": "English",
        "choice_russian": "Russian",
        "gender_male": "👨 Male",
        "gender_female": "👩 Female",
        "choose_language": "Choose your interface and output language:",
        "language_saved": "Language saved.",
        "start_setup": "📝 Set up / update profile",
        "welcome_back": (
            "Welcome back! Your custom job profile is active.\n\n"
            "• Forward or paste any job post to screen it.\n"
            "• Send /profile to view your saved criteria.\n"
            "• Send /setup to update your criteria."
        ),
        "welcome_new": (
            "Welcome! Before forwarding job posts, set up your personal career profile.\n\n"
            "Send /setup to configure your target role, skills, work preferences, and outreach language."
        ),
        "privacy_notice": (
            "\n\n<i>Do not upload government IDs, home addresses, or confidential NDA documents. "
            "Emails and phone numbers are automatically redacted before AI analysis.</i>"
        ),
        "back_start": "🏠 Main Menu",
        "restart_message": "You are back at the start. Choose an option below.",
        "profile_role": "✏️ Role & Skills",
        "profile_constraints": "✏️ Dealbreakers",
        "profile_portfolio": "✏️ Portfolio/Links",
        "profile_cv": "📄 Update CV",
        "profile_pitch_language": "✏️ Pitch Language",
        "profile_gender": "✏️ Gender",
        "full_setup": "🔄 Full Re-setup",
        "delete_data_button": "🗑️ Delete My Data",
        "confirm_delete": "✅ Confirm Delete",
        "cancel": "❌ Cancel",
        "delete_confirmation": (
            "<b>Delete your profile and CV data?</b>\n"
            "This permanently erases your saved profile and CV summary."
        ),
        "profile_title": "<b>Your Active Filter Criteria:</b>",
        "label_role": "<b>Role & Skills:</b>",
        "label_constraints": "<b>Dealbreakers:</b>",
        "label_portfolio": "<b>Portfolio/Links:</b>",
        "label_cv": "<b>CV Summary:</b>",
        "label_pitch_language": "<b>Pitch Language:</b>",
        "label_gender": "<b>Gender:</b>",
        "saved_chars": "Saved ({count} chars)",
        "not_provided": "Not provided",
        "profile_menu_help": "Choose a field to edit or start a full re-setup.",
        "no_profile": "No profile saved yet. Send /setup to create yours.",
        "setup_cancelled": "Setup cancelled.",
        "upload_cv": "Please upload a .txt or .md CV file.",
        "cv_too_large": "CV files must be 50 KB or smaller.",
        "file_unavailable": "I couldn't access the uploaded file. Please try again.",
        "setup_saved": "Your custom criteria are saved! Forward or paste a vacancy to screen it.",
        "setup_no_longer_available": "This setup prompt is no longer available.",
        "bot_unavailable": "The bot is unavailable. Please try again.",
        "invalid_setup_choice": "Invalid setup choice.",
        "foreign_setup_button": "This setup button belongs to another user.",
        "profile_menu_unavailable": "This profile menu is no longer available.",
        "invalid_profile_action": "Invalid profile action.",
        "foreign_profile_menu": "This profile menu belongs to another user.",
        "unknown_profile_field": "Unknown profile field.",
        "deletion_unavailable": "This deletion confirmation is no longer available.",
        "invalid_deletion_action": "Invalid deletion action.",
        "foreign_deletion": "This deletion confirmation belongs to another user.",
        "deleting_data": "Deleting your saved data...",
        "data_deleted": "Your saved profile and CV data have been permanently erased.",
        "deletion_cancelled": "Deletion cancelled.",
        "deletion_unchanged": "Deletion cancelled. Your profile and CV data are unchanged.",
        "analysis_send_full": "Send or forward the full job description text.",
        "analysis_link_only": (
            "I can't read a vacancy from a link alone. Copy and paste the vacancy text, "
            "or forward the full post for accurate analysis."
        ),
        "analysis_setup_first": "Please run /setup first so I know your skills and dealbreakers.",
        "analyzing": "Analyzing against your profile...",
        "analysis_service_busy": (
            "⚠️ The AI service is temporarily experiencing high demand. "
            "Please resend the job posting in 10–15 seconds."
        ),
        "analysis_failed": "⚠️ I couldn't analyze this job posting. Please try again later.",
        "result_apply": "🟢 APPLY",
        "result_maybe": "🟡 MAYBE",
        "result_skip": "🔴 SKIP",
        "result_industry": "<b>Industry & Level:</b>",
        "result_fit": "<b>Fit Score:</b>",
        "result_score_justification": "\n<b>Score Rationale:</b>\n",
        "result_matched": "\n<b>Matched:</b>\n",
        "result_missing": "\n<b>Missing / Gaps:</b>\n",
        "result_summary": "\n<b>Role Summary:</b>\n",
        "result_format": "\n<b>Format & Pay:</b>",
        "result_contact": "<b>Contact:</b>",
        "result_blockers": "\n<b>Blockers:</b>\n",
        "none_identified": "None identified",
        "none_detected": "None detected",
        "draft_pitch": "\n<b>Draft Message (tap to copy):</b>\n<pre>{pitch}</pre>",
        "contact_button": "📩 Contact {handle}",
        "english_pitch": "🇬🇧 Draft in English",
        "russian_pitch": "🇷🇺 Draft in Russian",
        "shorter_pitch": "✂️ Shorten Message",
        "vacancy_unavailable": "This vacancy result is no longer available.",
        "invalid_pitch_action": "Invalid pitch action.",
        "foreign_vacancy": "This vacancy result belongs to another user.",
        "vacancy_expired": "The vacancy context expired. Please send the post again.",
        "vacancy_invalid": "The vacancy context is invalid. Please send the post again.",
        "unknown_pitch_action": "Unknown pitch action.",
        "generating_pitch": "Generating updated pitch...",
        "pitch_failed": "⚠️ I couldn't update the application message. Please try again later.",
        "language_ru": "🇷🇺 Русский",
        "language_en": "🇬🇧 English",
        "gender_label_male": "Male",
        "gender_label_female": "Female",
    },
    "ru": {
        "daily_limit": "Вы достигли дневного лимита в {limit} запросов к ИИ. Лимит обновится в 00:00 UTC.",
        "cooldown": "Подождите {seconds} сек. перед следующим запросом к ИИ.",
        "setup_role": (
            "<b>Шаг 1/6 — Желаемая должность и навыки</b>\n"
            "Выберите категорию или укажите профессию, уровень и ключевые навыки/инструменты.\n"
            "<i>Например: бухгалтер, медсестра, рекрутер, редактор, дизайнер, инженер.</i>"
        ),
        "setup_constraints": (
            "<b>Шаг 2/6 — Условия работы и ограничения</b>\n"
            "Выберите вариант или укажите местоположение, график, тип договора и ограничения по опыту. "
            "Если ни один вариант не подходит — просто напишите свои условия текстом "
            "(например: полный день, график 2/2 или 3/3, без командировок, гибкое утро, от 80 000 ₽)."
        ),
        "setup_portfolio": (
            "<b>Шаг 3/6 — Портфолио, LinkedIn или примеры работ</b>\n"
            "Отправьте ссылки или текст с описанием работ для сопроводительного сообщения."
        ),
        "setup_cv_summary": (
            "<b>Шаг 4/6 — Резюме / Опыт (необязательно)</b>\n"
            "Вставьте до 3 000 символов, загрузите UTF-8 файл .txt или .md либо пропустите шаг.\n"
            "<i>Не отправляйте государственные идентификаторы, домашний адрес или конфиденциальные документы. "
            "Email и номера телефонов автоматически скрываются перед анализом ИИ.</i>"
        ),
        "setup_pitch_language": (
            "<b>Шаг 5/6 — Язык сопроводительного сообщения</b>\n"
            "Выберите язык или введите другой (например, английский, немецкий или хинди)."
        ),
        "setup_gender": (
            "<b>Шаг 6/6 — Род для генерируемого текста</b>\n"
            "Выберите грамматический род для текста от первого лица."
        ),
        "choice_role_software": "Разработка / QA / Данные",
        "choice_role_design": "Дизайн / Видео / Контент",
        "choice_role_marketing": "Маркетинг / Продажи / Поддержка",
        "choice_remote": "Только удалённо (без офиса/переезда)",
        "choice_contract": "Международный контракт / Крипто / B2B",
        "choice_level": "Начальный / Средний уровень (без Senior 3+ лет)",
        "choice_skip": "Пропустить (нет)",
        "choice_skip_cv": "Пропустить резюме (необязательно)",
        "choice_match_language": "Как в вакансии (автоматически)",
        "choice_english": "Английский",
        "choice_russian": "Русский",
        "gender_male": "👨 Мужской",
        "gender_female": "👩 Женский",
        "choose_language": "Выберите язык интерфейса и ответов:",
        "language_saved": "Язык сохранён.",
        "start_setup": "📝 Настроить / обновить профиль",
        "welcome_back": (
            "С возвращением! Ваш профиль вакансий активен.\n\n"
            "• Перешлите или отправьте текст вакансии для анализа.\n"
            "• Отправьте /profile, чтобы посмотреть критерии.\n"
            "• Отправьте /setup, чтобы обновить критерии."
        ),
        "welcome_new": (
            "Добро пожаловать! Перед отправкой вакансий настройте карьерный профиль.\n\n"
            "Отправьте /setup, чтобы указать должность, навыки, условия работы и язык сопроводительного сообщения."
        ),
        "privacy_notice": (
            "\n\n<i>Не отправляйте государственные идентификаторы, домашний адрес или конфиденциальные документы. "
            "Email и номера телефонов автоматически скрываются перед анализом ИИ.</i>"
        ),
        "back_start": "🏠 В начало",
        "restart_message": "Вы вернулись в начало. Выберите действие ниже.",
        "profile_role": "✏️ Должность и навыки",
        "profile_constraints": "✏️ Ограничения",
        "profile_portfolio": "✏️ Портфолио/ссылки",
        "profile_cv": "📄 Обновить резюме",
        "profile_pitch_language": "✏️ Язык сообщения",
        "profile_gender": "✏️ Род",
        "full_setup": "🔄 Настроить заново",
        "delete_data_button": "🗑️ Удалить мои данные",
        "confirm_delete": "✅ Подтвердить удаление",
        "cancel": "❌ Отмена",
        "delete_confirmation": (
            "<b>Удалить профиль и данные резюме?</b>\n"
            "Сохранённый профиль и краткое содержание резюме будут удалены без возможности восстановления."
        ),
        "profile_title": "<b>Ваши текущие критерии:</b>",
        "label_role": "<b>Должность и навыки:</b>",
        "label_constraints": "<b>Ограничения:</b>",
        "label_portfolio": "<b>Портфолио/ссылки:</b>",
        "label_cv": "<b>Резюме:</b>",
        "label_pitch_language": "<b>Язык сообщения:</b>",
        "label_gender": "<b>Род:</b>",
        "saved_chars": "Сохранено ({count} симв.)",
        "not_provided": "Не указано",
        "profile_menu_help": "Выберите поле для изменения или настройте профиль заново.",
        "no_profile": "Профиль ещё не сохранён. Отправьте /setup для настройки.",
        "setup_cancelled": "Настройка отменена.",
        "upload_cv": "Загрузите файл резюме .txt или .md.",
        "cv_too_large": "Размер файла резюме не должен превышать 50 КБ.",
        "file_unavailable": "Не удалось получить загруженный файл. Попробуйте ещё раз.",
        "setup_saved": "Критерии сохранены! Перешлите или отправьте текст вакансии для анализа.",
        "setup_no_longer_available": "Этот запрос настройки больше недоступен.",
        "bot_unavailable": "Бот недоступен. Попробуйте ещё раз.",
        "invalid_setup_choice": "Некорректный вариант настройки.",
        "foreign_setup_button": "Эта кнопка настройки предназначена другому пользователю.",
        "profile_menu_unavailable": "Это меню профиля больше недоступно.",
        "invalid_profile_action": "Некорректное действие с профилем.",
        "foreign_profile_menu": "Это меню профиля предназначено другому пользователю.",
        "unknown_profile_field": "Неизвестное поле профиля.",
        "deletion_unavailable": "Это подтверждение удаления больше недоступно.",
        "invalid_deletion_action": "Некорректное действие удаления.",
        "foreign_deletion": "Это подтверждение удаления предназначено другому пользователю.",
        "deleting_data": "Удаляю сохранённые данные...",
        "data_deleted": "Сохранённый профиль и данные резюме удалены без возможности восстановления.",
        "deletion_cancelled": "Удаление отменено.",
        "deletion_unchanged": "Удаление отменено. Профиль и данные резюме не изменены.",
        "analysis_send_full": "Отправьте или перешлите полный текст вакансии.",
        "analysis_link_only": (
            "Я не могу прочитать вакансию только по ссылке. Скопируйте и вставьте текст вакансии "
            "или перешлите полный пост для точного анализа."
        ),
        "analysis_setup_first": "Сначала отправьте /setup, чтобы указать навыки и ограничения.",
        "analyzing": "Сравниваю вакансию с вашим профилем...",
        "analysis_service_busy": (
            "⚠️ Сервис AI временно перегружен. Пожалуйста, попробуйте отправить вакансию "
            "ещё раз через 10–15 секунд."
        ),
        "analysis_failed": "⚠️ Не удалось проанализировать вакансию. Попробуйте позже.",
        "result_apply": "🟢 ПОДХОДИТ",
        "result_maybe": "🟡 ВОЗМОЖНО",
        "result_skip": "🔴 НЕ ПОДХОДИТ",
        "result_industry": "<b>Сфера и уровень:</b>",
        "result_fit": "<b>Соответствие:</b>",
        "result_score_justification": "\n<b>Обоснование оценки:</b>\n",
        "result_matched": "\n<b>Совпадения:</b>\n",
        "result_missing": "\n<b>Недостаёт:</b>\n",
        "result_summary": "\n<b>Обязанности:</b>\n",
        "result_format": "\n<b>Условия и оплата:</b>",
        "result_contact": "<b>Контакт:</b>",
        "result_blockers": "\n<b>Препятствия:</b>\n",
        "none_identified": "Не выявлено",
        "none_detected": "Не обнаружено",
        "draft_pitch": "\n<b>Черновик сообщения (нажмите, чтобы скопировать):</b>\n<pre>{pitch}</pre>",
        "contact_button": "📩 Связаться с {handle}",
        "english_pitch": "🇬🇧 Сообщение на английском",
        "russian_pitch": "🇷🇺 Сообщение на русском",
        "shorter_pitch": "✂️ Сократить сообщение",
        "vacancy_unavailable": "Этот результат анализа больше недоступен.",
        "invalid_pitch_action": "Некорректное действие с сообщением.",
        "foreign_vacancy": "Этот результат анализа предназначен другому пользователю.",
        "vacancy_expired": "Контекст вакансии устарел. Отправьте вакансию ещё раз.",
        "vacancy_invalid": "Контекст вакансии некорректен. Отправьте вакансию ещё раз.",
        "unknown_pitch_action": "Неизвестное действие с сообщением.",
        "generating_pitch": "Создаю обновлённый вариант сообщения...",
        "pitch_failed": "⚠️ Не удалось обновить сопроводительное сообщение. Попробуйте позже.",
        "language_ru": "🇷🇺 Русский",
        "language_en": "🇬🇧 English",
        "gender_label_male": "Мужской",
        "gender_label_female": "Женский",
    },
}


def tr(language: str, key: str, **values: Any) -> str:
    messages = MESSAGES.get(language, MESSAGES["ru"])
    return messages[key].format(**values)
