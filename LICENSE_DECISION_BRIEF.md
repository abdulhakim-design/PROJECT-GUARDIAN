# Licensing Decision Brief

**Status: decided. On 2026-12-21 the maintainer chose CC BY 4.0 and the `LICENSE` file was added. The text below is the comparison that preceded the decision. It is not legal advice and the open question about AI-assisted drafts remains.** This brief is general information, not legal advice; see [LEGAL_FINANCIAL_READINESS.md](LEGAL_FINANCIAL_READINESS.md).

## Why it matters
The project is a set of public principles. Its aim is wide reuse and translation, but without a license people cannot be sure they may reuse the text. [CONTRIBUTING.md](CONTRIBUTING.md) currently says that no license has been chosen.

## Content licenses and software licenses
This repository holds written documents, not software. Content licenses fit writing. Software licenses (MIT, Apache-2.0, GPL) are written for code and do not fit documents well. If code is added later, it could be licensed separately.

## Options
| Option | What others may do | Conditions | Main consequence |
|---|---|---|---|
| **CC BY 4.0** | Copy, adapt, translate, and use commercially | Give credit, link the license, mark changes | Wide reuse. Others may change the text and still credit the project, so use of the name needs separate rules ([PUBLIC_COMMUNICATION.md](PUBLIC_COMMUNICATION.md)). |
| **CC BY-SA 4.0** | Same as above | Credit, plus adaptations must use the same license | Keeps derivatives open. Less convenient for some organizations to adopt. |
| **CC BY-ND 4.0** | Copy and share unchanged | Credit; no adaptations | Protects wording, but blocks translations and community improvement, which this project wants. |
| **CC0 (public domain dedication)** | Anything, with no credit needed | None | Maximum reuse, no attribution, cannot be taken back. |
| **No license (current state)** | Nothing clear | All rights reserved | Others cannot safely reuse or translate the text. |

## Points to check before choosing
- **Third-party material:** the maintainer's AI-assisted drafting means authorship and rights in generated text are unsettled in some jurisdictions. Ask an adviser (question 4 in the readiness list).
- **Contributions:** once a license is chosen, [CONTRIBUTING.md](CONTRIBUTING.md) should say that contributors license their work under it. Today it does not, because none exists.
- **Past contributions:** the repository history shows contributions only from the maintainer account; a quick check should confirm before choosing.
- **Translations** are derivative works: they need a license that allows adaptation (rules out CC BY-ND).
- **Name and trademark:** a content license does not grant use of the project name or imply endorsement.
- **Code:** if tools or scripts are added later, choose a software license for them separately.

## Recommendation, with limits
CC BY 4.0 fits the stated goals best (open reuse, translation, credit to the project) and is widely understood. CC BY-SA 4.0 is the alternative if the maintainer wants derivatives kept open. Limits: this is a general comparison, not a legal opinion, and the AI-assisted drafting question above is unanswered.

## Decision needed from the maintainer
1. Which license, if any?
2. Should contributors' rights wording in [CONTRIBUTING.md](CONTRIBUTING.md) be updated at the same time?
3. Ask an adviser first, or decide now and record it in [DECISIONS.md](DECISIONS.md)?

The maintainer chose option 1 (CC BY 4.0) in chat on 2026-12-21 after this brief. Asking an adviser remains advisable.
