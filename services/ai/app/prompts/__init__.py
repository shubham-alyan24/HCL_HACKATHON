"""Load the versioned prompt files (extract.md, judge_name.md, draft_message.md).

Each file has a `version: N` first line, a ```text block under "## System prompt" and a
```text block under "## User message template".
"""

import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

PROMPT_DIR = Path(__file__).parent


@dataclass(frozen=True)
class Prompt:
    name: str
    version: int
    system: str
    user_template: str

    def render_user(self, **values: str) -> str:
        # Untrusted text must not be able to close the <document> wrapper early.
        safe = {k: v.replace("</document>", "</ document>") for k, v in values.items()}
        return self.user_template.format(**safe)


def _block_after(heading: str, text: str, name: str) -> str:
    m = re.search(rf"^## {re.escape(heading)}\s*\n+```text\n(.*?)\n```", text, re.S | re.M)
    if not m:
        raise ValueError(f"{name}: missing '{heading}' text block")
    return m.group(1)


@lru_cache
def load_prompt(name: str) -> Prompt:
    text = (PROMPT_DIR / f"{name}.md").read_text(encoding="utf-8")
    m = re.match(r"version:\s*(\d+)", text)
    if not m:
        raise ValueError(f"{name}: first line must be 'version: N'")
    return Prompt(
        name=name,
        version=int(m.group(1)),
        system=_block_after("System prompt", text, name),
        user_template=_block_after("User message template", text, name),
    )
