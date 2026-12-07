# Humanities Verbs: Data Management Plan

> This Markdown file is the master version of the plan. It was first exported from DMPTool on 2026-11-23 (DMPTool last modified 11-19-2026). This plan is reviewed at major project milestones and at least once a year (see [Review](#period-of-data-retention)).
>
> **Revised 2026-12-01:** the checksum algorithm changed from SHA-256 to MD5, and the date the checksums were recorded (November 23, 2026) was added.
>
> **AI assistance:** Claude Opus 5.5 (Anthropic), through Claude Code, helped draft and revise this plan. See the project's AI use statement (`AI_USE.md`).

## Plan details

- **Creator:** Brady Krien
- **Affiliation:** University of Wisconsin–Madison (wisc.edu)
- **Template:** National Endowment for the Humanities (neh.gov)

**Project abstract.** This project examines how scholars describe their own work by analyzing the verbs they use in published writing (for example, “serve,” “advocate,” “evaluate”) and how that vocabulary changes over time. It compares two fields through the full available runs of two long-standing journals: PMLA, for literary and language studies, and The Library Quarterly, for library and information science. Both corpora were obtained from ITHAKA/JSTOR under its Text Analysis Support Terms. Using natural language processing in Python, the project tags parts of speech, extracts verbs and their grammatical contexts, and uses rules built on the grammatical structure of each sentence to separate authors’ claims about their own work from their reports of others’ work. It then tracks verb frequencies across decades. The aim is to understand what shifts in this language reveal about changing ideas of scholarly and professional work in each field. Expected outputs are a journal article, conference presentations, teaching materials, the project’s code, and, pending confirmation from JSTOR, a derived dataset of verb-level counts.

**Copyright information.** The above plan creator(s) have agreed that others may use as much of the text of this plan as they would like in their own plans, and customize it as necessary. You do not need to credit the creator(s) as the source of the language used, but using any of the plan's text does not imply that the creator(s) endorse, or have any relationship to, your project or proposal

## Contents

- [Plan details](#plan-details)
- [Roles and responsibilities](#roles-and-responsibilities)
- [Expected data](#expected-data)
- [Period of data retention](#period-of-data-retention)
- [Data formats and dissemination](#data-formats-and-dissemination)
- [Data storage and preservation of access](#data-storage-and-preservation-of-access)
- [Planned research outputs](#planned-research-outputs)

## Roles and responsibilities

Brady Krien (Digital Humanities Coordinator, UW–Madison Libraries) is the sole researcher on this project and is responsible for all data management: acquiring, storing, securing, processing, documenting, and eventually deleting the data. He is also responsible for complying with the ITHAKA/JSTOR Text Analysis Support Terms.

ITHAKA/JSTOR provided the primary data, the full text and bibliographic metadata of *PMLA* and *The Library Quarterly*, under its Text Analysis Support Terms and the JSTOR Terms and Conditions of Use. ITHAKA keeps all rights to that data. Under those terms, the researcher is obligated to:

- treat the full-text data as confidential and keep it reasonably secure;
- use it only for the project described in the data request;
- keep no more than one backup copy;
- delete the data when it is no longer needed for the project, and notify JSTOR when that happens.

UW–Madison provides the research computing environment, including the Center for High Throughput Computing (CHTC) for large processing jobs.

**Sharing of primary data.** The full-text corpus will not be shared or redistributed. Researchers who want to reproduce the work will be directed to request the same materials from JSTOR, using the list of item identifiers the project will publish. What the project will share is its code and documentation, plus derived data such as verb-level counts, if JSTOR confirms that sharing that data is permitted.

**Changes in personnel.** If anyone joins the project, including a student assistant, they will be informed of the JSTOR terms and must agree to them before they get access to the full-text data, as the terms require. If the researcher leaves UW–Madison or the project ends, the full-text data will be deleted and JSTOR notified, unless JSTOR agrees in writing that the project can continue somewhere else.

Code, approved derived data, and publications will remain available through Dryad, Zenodo, and MINDS@UW, which do not depend on the researcher's institutional affiliation.

**Costs.** The project has no direct data management costs. Storage and computing use existing university resources at no cost to the project.

## Expected data

The project will produce or use five kinds of material:

1. **Source data (restricted).** Supplied by ITHAKA/JSTOR under its Text Analysis Support Terms:
   - a JSTOR-wide bibliographic metadata file (JSONL, about 1.2 GB);
   - two full-text files (JSONL) for *PMLA* and *The Library Quarterly*, each record holding a JSTOR item identifier and the article's full text.
2. **Intermediate data (restricted).** Files made while processing the source data:
   - the metadata joined to the full text;
   - samples used for development and testing;
   - linguistic annotations, meaning tokens, part-of-speech tags, and dependency parses produced with an NLP library.

   Because token-level annotations can be used to rebuild the original text, they are treated with the same restrictions as the full text.
3. **Derived data.** Tables of extracted verbs with the information needed to analyze them: item identifier, publication year, journal, verb lemma (the dictionary form of the verb), grammatical role, and whether the verb describes the author's own work or someone else's. These tables are combined into counts by year and decade.
4. **Software and documentation.** Python code for the whole pipeline, the rules used to separate authors' claims about their own work from their reports of others' work, environment specifications, and supporting documentation.
5. **Scholarly and teaching outputs.** A journal article, conference presentations, and teaching materials. These will include only brief excerpts of the source text, as the JSTOR terms allow.

### Restrictions on access

The JSTOR terms require that the full text be kept confidential and secure and used only for this project. They prohibit redistributing it, using it to build or train AI models or systems, or keeping it longer than the project needs. When the project ends, the source data and the restricted intermediate data will be deleted and JSTOR notified.

The analysis concerns published scholarship, not human subjects. Findings will be reported at the level of fields and periods. The project will not rank or characterize individual scholars.

### Sharing, repositories, and licensing

Each output will have one designated home, with records linked to each other:

- **Code** will be developed in a public GitHub repository and released under the MIT License. The repository will exclude all source and intermediate data from version control, using a `.gitignore` file, and notebook outputs will be cleared before each commit, so restricted text cannot be published by accident. A `CITATION.cff` file will tell others how to cite the work.
- **Derived data and the item identifier list** will be deposited in Dryad through UW–Madison's institutional membership and released under a CC0 public domain dedication, with a request for citation. The archived release of the code will be deposited in Zenodo at the same time through Dryad's integration, under the MIT License, so the dataset and code are linked and each has its own DOI. The item identifier list is shared for the purpose the JSTOR terms permit: enabling other researchers to request the same materials from JSTOR.
- **The article** (preprint or accepted manuscript, as the publisher allows), **conference presentations, and teaching materials** will be deposited in MINDS@UW under a Creative Commons Attribution 4.0 (CC BY 4.0) license.

Depositing derived data depends on JSTOR confirming both that sharing is permitted and that a CC0 release is compatible with its terms. If JSTOR permits sharing only with conditions, such as non-commercial use, the data will be deposited in Zenodo under a license that meets those conditions, since Dryad accepts only CC0 data. If sharing is not permitted, only the code will be archived, through GitHub's Zenodo integration.

### Documentation

The project will keep the following records:

- **Provenance:** the original data request, delivery dates, file sizes, and MD5 checksums of the source files. A checksum is a digital fingerprint that confirms a file hasn't changed.
- **Corpus citation:** a formal citation of each corpus as a dataset (journal, years covered, number of items, provided by ITHAKA/JSTOR through Text Analysis Support, date received), used in the article and in repository READMEs.
- **Software environment:** the Python version, pinned versions of all libraries, and the exact NLP model name and version, since model updates can change tagging results.
- **Analytical decisions:** the claim-classification rules, with examples, and a log of decisions about sampling, cleaning, and filtering.
- **Data dictionary:** a description of every field in each shared table.
- **Change history:** the Git commit history, as a record of how the analysis developed.

Each repository deposit will include a README with this documentation.

## Period of data retention

### Timely access and retention

Outputs will be released at the earliest point appropriate to each kind of material:

- **Code** will be public on GitHub from the start of the project and updated as work progresses. Versioned releases will be archived in Zenodo when the derived data is deposited, or earlier if the code is cited in a presentation or publication.
- **Derived data and the item identifier list** will be deposited no later than publication of the journal article, which is the norm in the field. While the article is under review, the dataset can be held privately in Dryad and released when the article is published. To avoid delays, the project will ask JSTOR to confirm permission to share once the structure of the derived dataset is finalized, before the article is submitted (target: May 2027).
- **The article, presentations, and teaching materials** will be deposited in MINDS@UW at publication, or when presented, as publisher agreements allow.

If the article has not been published by May 31, 2029, two years after the planned submission, the derived data and code will be deposited anyway, with a short description of the dataset, so that access doesn't depend on a publication schedule.

**Retention of restricted data.** The JSTOR source data and the restricted intermediate data will be kept only as long as the project requires: until six months after the article is published, including any revisions requested during peer review. In any case they will be deleted no later than December 31, 2029, unless JSTOR approves an extension in writing. At deletion, the working copies, the backup copy, and any temporary copies will be destroyed and JSTOR notified in writing. Because the full-text corpus cannot be redistributed, researchers who want access to it will be directed to request the same materials from JSTOR, using the published item identifier list.

**Long-term retention of shared outputs.** Materials deposited in Dryad, Zenodo, and MINDS@UW will be kept indefinitely under each repository's preservation policies and will remain accessible through their DOIs or persistent URLs.

**Review.** This plan will be reviewed at major project milestones (finalizing the derived dataset, submitting the article, and publication) and at least once a year, and updated as needed.

## Data formats and dissemination

### Data formats, media, and dissemination

All project data is digital. No physical materials or samples will be produced. Open, non-proprietary formats will be used wherever possible:

| Material | Format | Notes |
|---|---|---|
| Source data (restricted) | JSONL, as delivered by JSTOR | Kept unmodified and treated as read-only |
| Intermediate data (restricted) | Apache Parquet | Compressed, column-based format that preserves data types; works directly with the polars library |
| Derived data (shared) | CSV (UTF-8) | Plain-text tables readable by any software |
| Item identifier list (shared) | CSV (UTF-8) | JSTOR item identifier, journal, and publication year |
| Code | Python modules (`.py`) and Jupyter notebooks (`.ipynb`, outputs cleared) | |
| Environment record | `requirements.txt` with pinned versions, plus the Python version recorded in the README | |
| Documentation | Markdown (README, data dictionary, decision log) and `CITATION.cff` | |

**Metadata.** Each repository deposit will include a README describing:

- the provenance of the data;
- the processing steps;
- the software environment and NLP model version;
- a data dictionary covering every field.

Dryad and Zenodo assign DOIs and register descriptive metadata with DataCite, which makes the deposits discoverable and citable. Records in different repositories will link to one another and to the published article.

**Dissemination.** Data and code will be made available through the repositories described under [Sharing, repositories, and licensing](#sharing-repositories-and-licensing). Findings will be disseminated through the journal article, conference presentations, and teaching.

**Protection of confidentiality and security.** The JSTOR full text is confidential under the JSTOR Text Analysis Support Terms. The following measures apply to both the source data and the restricted intermediate data:

- Access is limited to the researcher.
- Data are stored only in the researcher's UW–Madison OneDrive account and on two encrypted, password-protected devices (a university-managed computer and a personal computer), as described under [Storage and preservation](#storage-and-preservation).
- Restricted data are excluded from version control and are never placed in public or shared folders.
- No source text is uploaded to third-party services, including generative AI tools. When outside help is needed with code, only the code, the data structure, or invented example sentences are shared.
- Copies on university computing resources such as CHTC are temporary and are deleted when each processing job finishes.

**Privacy.** The project involves no human subjects and no personal data beyond author names in published bibliographic records. Shared data identifies articles only by JSTOR item identifiers, and findings are reported at the level of fields and periods.

**Intellectual property.** Copyright in the source articles belongs to the publishers and authors, and the full-text data is licensed to the researcher by ITHAKA/JSTOR, which keeps all rights to it. Derived data consists of factual counts. Licenses for the project's own outputs are given under [Sharing, repositories, and licensing](#sharing-repositories-and-licensing). Publications will acknowledge ITHAKA and JSTOR as the source of the corpus, as the JSTOR terms require.

**Partners and stakeholders.** The project has no research center, industry partners, or other institutional collaborators. The only external party is ITHAKA/JSTOR, the data provider. As agreed in the data request, the researcher will share progress with JSTOR, notify JSTOR when the data is deleted, and provide JSTOR with a copy of the published article.

## Data storage and preservation of access

### Storage and preservation

The project uses no physical materials or facilities. Digital storage is organized by how restricted each kind of data is.

#### Restricted data (JSTOR source data and intermediate data)

As the JSTOR terms allow, the project keeps working copies only where needed for the research, plus one backup copy.

- **Working copies:** kept in a project folder in the researcher's UW–Madison OneDrive account and synced to two devices, a university-managed computer and a personal computer. Both have full-disk encryption, password protection, and current security updates. On both devices, the folder is excluded from other backup services, such as Time Machine.
- **Backup copy:** a single backup of the source data, kept in a separate OneDrive folder that is not synced to any device and is never shared. Intermediate data are not backed up, because they can be regenerated from the source data and the project code. MD5 checksums of the source files, recorded on November 23, 2026, after the data was delivered, are used to confirm that the backup still matches the original.
- **Processing copies:** large processing jobs may run on UW–Madison's Center for High Throughput Computing (CHTC). Copies placed there are temporary, limited to what each job needs, and deleted when the job finishes. CHTC is used for computation, not storage.

#### Code and derived data during the project

Code is version-controlled with Git and pushed regularly to GitHub, which serves as an off-site copy during active work. Derived data contains no source text. It is stored with the project files and backed up to OneDrive until it is deposited in a repository.

#### Long-term preservation

Long-term preservation is handled by third-party and institutional repositories rather than project storage:

- Dryad, for derived data;
- Zenodo, for archived code;
- MINDS@UW, for the article, presentations, and teaching materials.

Each repository provides persistent identifiers and keeps preserved copies under its own policies. GitHub is used for active development only and is not relied on for preservation.

#### Deletion

When the retention period ends, the researcher will:

- delete the OneDrive working folder and backup, the synced copies on both devices, and any remaining CHTC copies;
- empty both OneDrive recycle bins and remove any earlier versions, so the data cannot be restored;
- check for stray copies, such as downloads folders, either device's trash, and exported files;
- record the deletion date in the project's documentation;
- notify JSTOR in writing.

University OneDrive accounts are removed after an employee leaves UW–Madison. However, the deletion steps above apply regardless, including if the researcher leaves, as described under [Roles and responsibilities](#roles-and-responsibilities).

## Planned research outputs

| Title | Type | Anticipated release date | Initial access level | Intended repository | Anticipated file size | License | Metadata standard | May contain sensitive data? | May contain PII? |
|---|---|---|---|---|---|---|---|---|---|
| Working Title: What Do Humanists DO? | Text | 2027-11-30 | Open | MINDS@UW | | CC BY 4.0 International | None specified | No | No |
| Humanities Verbs derived dataset | Dataset | 2029-04-30 | Open | Dryad | | CC0 1.0 Universal | DataCite Metadata Schema | No | No |
| Humanities Verbs code | Software | Unspecified | Open | Zenodo | | MIT License | DataCite Metadata Schema | No | No |
| Presentations and teaching materials | Text | Unspecified | Open | MINDS@UW | | CC BY 4.0 International | None specified | No | No |
