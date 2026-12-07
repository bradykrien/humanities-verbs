# Use of AI in this project

This project, **Humanities Verbs**, is the work of Brady Krien (University of Wisconsin–Madison Libraries). It discloses its use of generative AI with the **Artificial Intelligence Disclosure (AID) Framework**:

> Kari D. Weaver, "The Artificial Intelligence Disclosure (AID) Framework: An Introduction." *College and Research Libraries News* 85, no. 10 (2024): 407-411, https://doi.org/10.48550/arXiv.2408.01904.

The statement is a living record: it is updated at each project milestone, alongside the data management plan. The article's own AID Statement, appended at its end as the framework recommends, will be written by the researcher from this record.

## AID Statement (project, as of 2026-11-23)

**AID Statement:** **Artificial Intelligence Tool:** Claude Opus 5.5 (Anthropic), accessed through Claude Code, used from September 2026 to the present.

**Conceptualization:** Claude was used to organize and order the researcher's research questions and to identify the data each one needs. The questions themselves come from the researcher's own free writing.

**Methodology:** Claude was used to raise methodological issues for the researcher to decide, including OCR quality, the handling of verbs embedded within quotations, and the article as the unit of statistical sampling.

**Information Collection:** Claude was used to search for published guidance and existing tools for working with the JSTOR metadata file, and to check how fully the two journals are covered in OpenAlex.

**Data Collection Method:** Claude wrote jstormeta, a tool for querying the JSTOR metadata file and generating lists of item identifiers for JSTOR dataset requests.

**Data Curation:** Claude was used to plan how the data would be organized, stored, and backed up under the data management plan.

 **Data Analysis:** Claude explained statistical and computational methods using invented data and reviewed the researcher's code when he asked. The researcher wrote and ran all analysis and code.
 
 **Privacy and Security:** Since the data management plan was adopted on 19 November 2026, no JSTOR full text or bibliographic metadata has been shared with Claude, which has seen only code, data structures, summary counts, invented examples, and public OpenAlex data 
 
 **Project Administration:** Claude was used to draft and maintain the project's work plan and task lists, and to help draft the data management plan and this disclosure.

## All fourteen AID headings, in detail

The statement above leaves out any heading where AI was not used. For transparency, this table covers every heading in the framework.

| AID Heading | Use in this Project |
|---|---|
| Artificial Intelligence Tool | Claude Opus 5.5 (Anthropic) through Claude Code. The model list is to be completed. |
| Conceptualization | Ordering the research questions and listing their data needs. The questions are the researcher's. |
| Methodology | Raising methodological issues and options. All design decisions are the researcher's. |
| Information Collection | Web searches for JSTOR guidance and existing tools; OpenAlex coverage checks. |
| Data Collection Method | Wrote `jstormeta` script for manipulating and filtering JSTOR metadata, before the researcher took on all project code himself. |
| Execution | **Not used.** The researcher runs all research procedures. |
| Data Curation | Planning the data's organization and storage, without access to the data. |
| Data Analysis | Teaching with invented data, and reviewing the researcher's code on request. No analysis performed. |
| Privacy and Security | Governed by the [data management plan](data-management-plan.md) and the assistant's rules in [`CLAUDE.md`](CLAUDE.md). |
| Interpretation | **Not used.** All interpretation is the researcher's. |
| Visualization | **Not used.** |
| Writing—Review & Editing | **Not used.** AI was not used to draft, revise, or give feedback on any of the project's writing. |
| Writing—Translation | **Not used.** |
| Project Administration | The work plan and task lists, and drafting help on the data management plan and this disclosure. |

## How AI is used, and limited, in this project

- **The research is the researcher's own:** the research questions, the design, the code, the analysis, the interpretation, and all writing.
- **The AI is a tutor and reviewer.** The project is a deliberate learning exercise in eight areas:
  - statistics for trends in text
  - count and regression models
  - NLP and parsing
  - corpus-linguistic methods
  - Python data pipelines
  - research software practice
  - high-throughput computing
  - bibliometric data

  In each area the researcher does the work himself. The AI explains concepts with invented examples, reviews his work when asked, and pushes him to explain his choices. His learning log privately records the process for his own notes in preparation of additional reflection later.
- **The JSTOR data stays out of AI tools.** The JSTOR full text and metadata are licensed under ITHAKA/JSTOR's Text Analysis Support Terms, and the data management plan treats them as confidential. JSTOR's terms permit using AI for text analysis; this project's plan is stricter. The AI does not see the data, and does not run code against it. Any step that requires reading real text is done by the researcher. The data is never used to train or improve any AI model.
- **The rules are written down.** The assistant's ground rules are in [`CLAUDE.md`](CLAUDE.md), which Claude Code loads automatically in every session in this repository.
- **Commits are the researcher's.** He makes every commit himself. A commit that includes material drafted by the AI, such as this file, carries a `Co-Authored-By: Claude` line. Commits of his own work don't, even when the AI taught or reviewed along the way.

## Responsibility

The researcher takes responsibility for all code, data, analysis, and writing in this project.
