"""Live provider: Groq chat completions (AI_PROVIDER=groq).

Temperature 0, JSON output, a total time budget of AI_TIMEOUT_SECONDS per task, and one
retry when the reply is not valid JSON for the task's schema. Anything else becomes
AIUnavailable (502 ai_unavailable), and the API sends the run to manual review.
"""

import json
import time

import groq
from pydantic import BaseModel, ValidationError

from app.config import Settings
from app.prompts import Prompt, load_prompt
from app.providers.base import AIUnavailable
from app.schemas import (
    EXTRACTION_MODEL,
    FIELDS_BY_DOC_TYPE,
    DraftRequest,
    DraftResult,
    Meta,
    NameMatchRequest,
    NameMatchResult,
)

MAX_ATTEMPTS = 2  # first try + 1 retry on invalid JSON


class GroqProvider:
    def __init__(self, settings: Settings, client=None):
        if client is None and not settings.groq_api_key:
            raise AIUnavailable("GROQ_API_KEY is not set.")
        self.model = settings.groq_text_model
        self.timeout = settings.ai_timeout_seconds
        # max_retries=0: we control retries ourselves so the time budget holds.
        self.client = client or groq.Groq(api_key=settings.groq_api_key, max_retries=0)

    def _call(self, prompt: Prompt, user: str, schema: type[BaseModel]) -> tuple[BaseModel, Meta]:
        start = time.monotonic()
        in_tokens = out_tokens = 0
        for _ in range(MAX_ATTEMPTS):
            remaining = self.timeout - (time.monotonic() - start)
            if remaining <= 0:
                raise AIUnavailable("The AI model timed out.")
            try:
                resp = self.client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "system", "content": prompt.system}, {"role": "user", "content": user}],
                    temperature=0,
                    response_format={"type": "json_object"},
                    timeout=remaining,
                )
            except groq.APITimeoutError as exc:
                raise AIUnavailable("The AI model timed out.") from exc
            except groq.APIError as exc:
                raise AIUnavailable(f"The AI model call failed ({type(exc).__name__}).") from exc

            if resp.usage:
                in_tokens += resp.usage.prompt_tokens or 0
                out_tokens += resp.usage.completion_tokens or 0
            try:
                result = schema.model_validate(json.loads(resp.choices[0].message.content or ""))
            except (json.JSONDecodeError, ValidationError):
                continue  # retry once with the same prompt
            meta = Meta(model=self.model, prompt_version=prompt.version,
                        latency_ms=int((time.monotonic() - start) * 1000),
                        input_tokens=in_tokens, output_tokens=out_tokens)
            return result, meta
        raise AIUnavailable("The AI model returned invalid output twice.")

    def extract(self, text: str, doc_type: str):
        prompt = load_prompt("extract")
        user = prompt.render_user(expected_doc_type=doc_type,
                                  field_list=", ".join(FIELDS_BY_DOC_TYPE[doc_type]), document_text=text)
        return self._call(prompt, user, EXTRACTION_MODEL[doc_type])

    def judge(self, req: NameMatchRequest) -> tuple[NameMatchResult, Meta]:
        prompt = load_prompt("judge_name")
        user = prompt.render_user(entity_type=req.entity_type, name_a=req.name_a, name_b=req.name_b)
        return self._call(prompt, user, NameMatchResult)

    def draft(self, req: DraftRequest) -> tuple[DraftResult, Meta]:
        prompt = load_prompt("draft_message")
        lines = "\n".join(f"- [{item.id}] {item.text}" for item in req.action_items)
        user = prompt.render_user(status=req.status, merchant_first_name=req.merchant_first_name,
                                  action_items_as_lines=lines)
        return self._call(prompt, user, DraftResult)
