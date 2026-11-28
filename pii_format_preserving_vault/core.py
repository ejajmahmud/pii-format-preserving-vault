"""Tokenizes PII into deterministic format-preserving surrogates and rehydrates locally."""
import re
from dataclasses import dataclass, field
from typing import Dict, List, Tuple


_PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("EMAIL", re.compile(r"\b[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}\b")),
    ("SSN", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("IPV4", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("KEY", re.compile(r"\b(?:sk-[a-zA-Z0-9]{12,}|ghp_[a-zA-Z0-9]{12,})\b")),
]


@dataclass
class RedactionResult:
    masked_text: str
    replacements: Dict[str, str] = field(default_factory=dict)


class PiiSurrogateVault:
    """Bidirectional surrogate vault preserving entity identity across LLM turns."""

    def __init__(self):
        self._raw_to_surrogate: Dict[str, str] = {}
        self._surrogate_to_raw: Dict[str, str] = {}
        self._counters: Dict[str, int] = {}

    def _get_surrogate(self, kind: str, raw_val: str) -> str:
        if raw_val in self._raw_to_surrogate:
            return self._raw_to_surrogate[raw_val]
        idx = self._counters.get(kind, 0) + 1
        self._counters[kind] = idx
        if kind == "EMAIL":
            surr = f"user_{idx}@redacted.local"
        elif kind == "SSN":
            surr = f"000-00-{idx:04d}"
        elif kind == "IPV4":
            surr = f"192.0.2.{min(254, idx)}"
        else:
            surr = f"TOKEN_{kind}_{idx}"
        self._raw_to_surrogate[raw_val] = surr
        self._surrogate_to_raw[surr] = raw_val
        return surr

    def redact(self, text: str) -> str:
        out = text
        for kind, pat in _PATTERNS:
            def _repl(m: re.Match, k: str = kind) -> str:
                return self._get_surrogate(k, m.group(0))
            out = pat.sub(_repl, out)
        return out

    def redact_with_report(self, text: str) -> RedactionResult:
        masked = self.redact(text)
        used = {surr: raw for surr, raw in self._surrogate_to_raw.items() if surr in masked}
        return RedactionResult(masked_text=masked, replacements=used)

    def rehydrate(self, text: str) -> str:
        out = text
        for surr in sorted(self._surrogate_to_raw.keys(), key=len, reverse=True):
            out = out.replace(surr, self._surrogate_to_raw[surr])
        return out
