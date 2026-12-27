# 9. Governance

[Home](../README.md) · Previous: [Production](08-production.md) · Next: [Projects and career](10-projects-and-career.md)

> This is a study guide, not legal advice. Ask your legal team about your product.

Quality engineers are often the ones who hold the evidence, so it helps to know who will ask for it.

## 9.1 What to know

| Framework | What it is | Where you fit |
|---|---|---|
| [EU AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | Law with duties based on risk level | Testing evidence, documentation, monitoring |
| [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | Voluntary US framework: Govern, Map, Measure, Manage | "Measure" is largely evaluation work |
| [ISO/IEC 42001](https://www.iso.org/standard/42001) | Certifiable AI management system standard (paid) | Process and audit records |

**EU AI Act dates moved in 2026.** An amendment known as the AI Omnibus took effect on 27 July 2026. High-risk rules now apply from **2 December 2027** for sensitive uses such as employment and education, and from **2 August 2028** for AI built into regulated products. ([European Commission](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)) Most transparency duties, such as those for chatbots, kept their August 2026 date. ([Jones Walker](https://www.joneswalker.com/en/insights/blogs/ai-law-blog/yes-august-2-still-matters-the-eu-approved-a-high-risk-ai-delay-but-most-trans.html))

## 9.2 Evidence to keep

- Intended use, and uses you ruled out
- Risks found, how you tested each, and what remains
- Dataset source, version and known gaps
- Eval results with configuration, dates and uncertainty
- How judges were validated
- Human approvals, exceptions and incidents

If you follow sections 3, 4 and 8, you already produce most of this.

## 9.3 Certifications

Optional. A project you can demo usually shows more than a certificate, but some employers and regions value them.

| Certificate | Focus |
|---|---|
| [ISTQB CT-AI v2.0](https://istqb.org/certifications/certified-tester-ai-testing-ct-ai/) | Testing **of** AI, now including LLMs and red teaming. Requires the Foundation certificate |
| [ISTQB CT-GenAI](https://istqb.org/certifications/gen-ai) | Testing **with** generative AI |

CT-AI v2.0 replaces v1.0. The English v1.0 exam is available only until 21 April 2027, so do not start with old v1.0 study material. Both syllabuses are free to read and useful even if you skip the exam.
