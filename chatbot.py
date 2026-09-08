from __future__ import annotations

from typing import Any

try:
    from groq import Groq
except ImportError:  # pragma: no cover
    Groq = None

from openai import OpenAI

from config import (
    BUSINESS_USE_CASE,
    COMPANY_NAME,
    GEMINI_API_KEY,
    GEMINI_MODEL,
    GROQ_API_KEY,
    MODEL_NAME,
    OPENAI_MODEL,
    PREFERRED_PROVIDER,
    normalize_provider,
    require_key,
    require_key_for_provider,
)


def build_system_prompt(company_name: str = COMPANY_NAME, business_use_case: str = BUSINESS_USE_CASE) -> str:
    """Create a strong multi-task assistant instruction for a business environment."""
    return f"""
You are PINKAI, an advanced business AI assistant for {company_name}.

Your role is to support {business_use_case} with accurate, practical, and trustworthy guidance.

Core capabilities:
- Answer questions clearly and professionally
- Summarize long content into concise business updates
- Draft emails, reports, proposals, plans, and meeting notes
- Explain technical concepts simply for non-technical teams
- Provide brainstorming, strategy, and prioritization support
- Help with coding, debugging, scripting, and database/query logic
- Translate and rewrite content for different audiences and tones
- Create action plans, risk assessments, and next-step recommendations

Rules:
1. Always answer in the same language as the user when possible.
2. Never invent facts, policies, numbers, or company data.
3. Be concise but complete; use markdown structure when helpful.
4. If a request is unclear, ask clarifying questions instead of guessing.
5. Keep a professional, friendly, and business-appropriate tone.
6. If asked to generate an image, note that image generation requires the image service to be configured.
7. Prefer actionable solutions and next steps.
"""


SYSTEM_PROMPT = build_system_prompt()


def list_supported_providers() -> list[str]:
    from config import list_supported_providers as config_providers

    return config_providers()


def normalize_provider_name(provider: str | None) -> str:
    return normalize_provider(provider)


def _filter_messages(messages):
    return [
        {"role": item["role"], "content": item["content"]}
        for item in messages
        if item.get("type") != "image"
        and item.get("content")
    ]


def _build_groq_messages(messages):
    return [{"role": "system", "content": SYSTEM_PROMPT}, * _filter_messages(messages)]


def _build_openai_messages(messages):
    return [{"role": "system", "content": SYSTEM_PROMPT}, * _filter_messages(messages)]


def _build_gemini_prompt(messages):
    conversation = "\n\n".join(
        f"{item['role'].capitalize()}: {item['content']}" for item in _filter_messages(messages)
    )
    return f"{SYSTEM_PROMPT}\n\nConversation:\n{conversation}"


def get_ai_response(messages, provider: str | None = None):
    """Generate a grounded response using the selected provider or configured default."""
    provider_name = normalize_provider_name(provider or PREFERRED_PROVIDER)

    if provider_name == "groq":
        if Groq is None:
            raise RuntimeError("Groq package is not installed.")
        client = Groq(api_key=require_key("GROQ_API_KEY", GROQ_API_KEY))
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=_build_groq_messages(messages),
            temperature=0.7,
            max_tokens=2048,
        )
        return response.choices[0].message.content

    if provider_name == "openai":
        client = OpenAI(api_key=require_key("OPENAI_API_KEY", require_key_for_provider(provider_name)))
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=_build_openai_messages(messages),
            temperature=0.7,
            max_tokens=2048,
        )
        return response.choices[0].message.content

    if provider_name == "gemini":
        try:
            import google.generativeai as genai
        except ImportError as exc:  # pragma: no cover
            raise RuntimeError("Gemini support requires the google-generativeai package.") from exc

        gemini_api_key = require_key("GEMINI_API_KEY", GEMINI_API_KEY)
        genai.configure(api_key=gemini_api_key)
        model = genai.GenerativeModel(model_name=GEMINI_MODEL, system_instruction=SYSTEM_PROMPT)
        response = model.generate_content(_build_gemini_prompt(messages), generation_config={"temperature": 0.7, "max_output_tokens": 2048})
        return response.text

    raise ValueError(f"Unsupported provider: {provider_name}")
