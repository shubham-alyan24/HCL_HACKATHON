from typing import Protocol

from app.schemas import DraftRequest, DraftResult, Meta, NameMatchRequest, NameMatchResult


class AIUnavailable(Exception):
    """The model call failed, timed out, or returned invalid output twice. Maps to 502 ai_unavailable."""


class Provider(Protocol):
    def extract(self, text: str, doc_type: str):  # -> (TaxCertificateExtraction | BankProofExtraction, Meta)
        ...

    def judge(self, req: NameMatchRequest) -> tuple[NameMatchResult, Meta]: ...

    def draft(self, req: DraftRequest) -> tuple[DraftResult, Meta]: ...
