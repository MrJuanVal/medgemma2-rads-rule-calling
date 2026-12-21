# medgemma2-rads-rule-calling

**Deterministic Multi-RADS JSON Schema Tool-Calling & Synthetic Benchmark for Open-Weight Medical LLMs (Google HAI-DEF / MedGemma)**

> **Regulatory & Safety Disclaimer (`Zero-PHI` · `Not a Medical Device`):**
> This open-source repository is an **educational and research software prototype — NOT a medical device** and not cleared for primary clinical diagnosis. All 15 benchmark cases in `synthetic_rads_15_rules.json` are **100% synthetic mathematical test vectors** containing zero Protected Health Information (Zero-PHI under HIPAA Safe Harbor and DR Law 172-13). Clinicians remain solely responsible for verifying all measurements and guideline criteria against official ACR publications.

## Why Deterministic Tool-Calling for Structured Radiology?

Open-weight clinical models (such as **Google Health AI Developer Foundations [HAI-DEF] / MedGemma** and local GGUF/LiteRT-LM runtimes) excel at extracting structured morphological entities from free-text findings, but freehand LLM token generation frequently drifts on:
1. **Arithmetic point summation** (e.g., ACR TI-RADS composition + echogenicity + shape + margin + echogenic foci).
2. **Size-stratified management thresholds** (e.g., TR4 FNA at `>= 15 mm` vs. follow-up at `>= 10 mm`; TR5 FNA at `>= 10 mm` vs. follow-up at `>= 5 mm`).
3. **Modality leakage** (applying CT Hounsfield attenuation terms to ultrasound or MRI findings).

This reference architecture separates **entity extraction** (LLM) from **guideline threshold execution** (deterministic Python JSON Schema tools).

## Repository Contents (Apache-2.0 Open-Core Demo)

- `rads_tool_calling_demo.py` — Zero-dependency Python 3 CLI & library exposing JSON Schema tool definitions (`TOOL_SCHEMAS`) and deterministic calculators (`evaluate_tirads_nodule`, `evaluate_birads_descriptor`, `evaluate_orads_cyst`, `evaluate_lirads_observation`) plus a benchmark runner across all 15 synthetic vectors.
- `synthetic_rads_15_rules.json` — 15 synthetic Zero-PHI test cases spanning ACR TI-RADS, BI-RADS, O-RADS US, and LI-RADS threshold boundaries.
- `tests/test_zero_leak_and_rules.py` — Automated `unittest` suite verifying 15/15 deterministic outputs and enforcing strict **Zero-PHI / Zero-Proprietary-Leak** guardrails.

## Quickstart

```bash
python3 rads_tool_calling_demo.py --self-test
python3 -m unittest discover -s tests -v
```

## Live Client-Side Demo & Full Offline Clinical Productivity Suites

- **Free Client-Side Web Builder (4 Multi-RADS Calculators, 100% In-Browser Zero-PHI):** [https://mrjuanval.github.io/birads-v2025-builder/en/](https://mrjuanval.github.io/birads-v2025-builder/en/)
- **Bohitío Pro Offline Clinical Suites** *(147 editable `.docx` BI-RADS v2025 + CEM combinations, Top-30 CT/MRI/US templates, 1,258-term bilingual RadLex lexicon & 1-click offline Espanso YAML macros)*: [https://mrjuanval.github.io/birads-v2025-builder/en/pack-multirads.html](https://mrjuanval.github.io/birads-v2025-builder/en/pack-multirads.html)

## Author

**Juan Enrique Valdez Rodríguez, MD** — Licensed Physician (*Summa Cum Laude*) & Diagnostic Radiology Resident (PGY-3) · RSNA, ESR & SIIM Member
- GitHub: [@MrJuanVal](https://github.com/MrJuanVal) · ORCID: [0009-0002-6897-2001](https://orcid.org/0009-0002-6897-2001) · LinkedIn: [linkedin.com/in/drjuanvaldez](https://www.linkedin.com/in/drjuanvaldez/)

## Google AI Edge / LiteRT-LM Quick Integration

Run the open-weight **MedGemma 2 E4B** model locally with OpenAI-compatible tool calling bound directly to `TOOL_SCHEMAS`:

```bash
# Serve locally via LiteRT-LM (Zero-PHI, offline capable)
litert-lm serve litert-community/medgemma-2-e4b-it-litert-lm --port 8080
```

Interactive browser suite & bilingual Multi-RADS packs: [Bohitío Multi-RADS Builder (EN)](https://mrjuanval.github.io/birads-v2025-builder/en/)
