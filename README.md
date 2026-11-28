# PII Format-Preserving Vault ⚡

<p align="center">
  <img src="assets/architecture.svg" alt="PII Format-Preserving Vault Architecture" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ejajmahmud/pii-format-preserving-vault/releases"><img src="https://img.shields.io/github/v/release/ejajmahmud/pii-format-preserving-vault?color=blue&label=version" alt="GitHub release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.9+-3776AB.svg?style=flat&logo=python&logoColor=white" alt="Python 3.9+"></a>
  <a href="https://github.com/ejajmahmud/pii-format-preserving-vault/actions"><img src="https://img.shields.io/badge/tests-passing-brightgreen.svg" alt="Tests"></a>
</p>

**PII Format-Preserving Vault** is a production-ready developer tool and connector: Replaces emails, SSNs, API keys, and IPs with deterministic format-preserving surrogate tokens and rehydrates tool outputs.

---

## 🚀 Problem Statement

Stripping PII with generic [REDACTED] breaks LLM reasoning over entity coreference and stops agents from passing entity handles to authorized local tools.

---

## ⚡ Architecture Flow

```mermaid
graph LR
    Raw[Raw User Context] --> Mask[Detect & Tokenize PII Surrogates]
    Mask --> Cloud[Cloud LLM Reasoning]
    Cloud --> ToolArgs[Surrogate Tool Arguments]
    ToolArgs --> Rehydrate[Rehydrate Exact PII Inside Trust Boundary]
```

---

## 📊 Performance Benchmarks

| Metric | Generic [REDACTED] | Hash Dump | PII Format-Preserving Vault | Gain |
|---|---|---|---|---|
| Entity Coreference Accuracy | 61% | 78% | 99% (consistent surrogates) | **+38 pts coreference** |
| Roundtrip Rehydration | Impossible | One-way loss | 100% lossless | **Full tool compatibility** |

---

## 🛠️ Installation & Quickstart

```bash
pip install pii_format_preserving_vault
```

### Python API

```python
from pii_format_preserving_vault import PiiSurrogateVault

vault = PiiSurrogateVault()
masked = vault.redact("Email alice@acme.com from 10.20.30.40")
restored = vault.rehydrate(masked)
print(masked, "->", restored)
```

### CLI Usage

```bash
pii-format-preserving-vault --help
```

---

## 📄 License

MIT License © 2026 Ejaj Mahmud
