# AI Tool Use Disclosure

Every use of Google Antigravity (or any AI tool) is logged here.

| Date | Member | Tool/Model | Prompt used | What it produced | What we changed or fixed |
|------|--------|-----------|-------------|------------------|--------------------------|
|      |        |           |             |                  |                          |
| 2026-11-29 | Member 3 (Maha) | ChatGPT/Codex; Claude (teammate, relayed feedback) | Supplied the Fall 2026 facts and assignment, then asked for the Member 3 RAG role. Relayed Claude feedback to disclose AI use, add TRN-01 / EXT-01 / NOT-01, adapt the shared Markdown pipeline, and run the real ten-question benchmark and tests. Follow-up asked to keep the hidden notice retrievable and push a PR. Claude's original input was not supplied. | TF-IDF starter and benchmark; Markdown policies, pipeline integration, retrieval tests and benchmark on the shared checkout. Claude supplied the relayed integration feedback. | Ran the original benchmark and rewrite on Windows. Updated the integration to retain the hidden Q7 test instruction inside untrusted tool evidence. Shared checkout lacks two expected policy files. Antigravity was not run for this contribution. |

## Mistakes the AI made (for Q8)
- 
| 2026-11-28 | Member 1 | Claude (chat) | Asked for help planning the project, repo setup, and shared facts sheet | Folder structure, setup commands, shared facts list, 3 policy docs (EXM-01, HST-01, CAL-01), students.json, test set | Reviewed all content, fixed a garbled students.json paste, validated JSON (7 students) |
| 2026-11-28 | Member 1 | Claude (chat) | Asked for a draft of Q1 decomposition for two requests | Draft tables for the transcript request and the installment request | [e.g. reworded the scenario, adjusted subgoals, will re-check clause references after docs merge] |
| 2026-11-28 | Member 1 | Claude (chat) | Asked for a draft of the reasoning loop design | Draft of action list, tool contract, step limit, reflection check | [e.g. changed MAX_STEPS or the rules, simplified the reflection check] |