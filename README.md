# Humanities Verbs README

## Project Overview
**Description:** This project examines how scholars describe their own work by analyzing the verbs they use in published writing (for example, “serve,” “advocate,” “evaluate”) and how that vocabulary changes over time. It compares two fields through the full available runs of two long-standing journals: PMLA, for literary and language studies, and The Library Quarterly, for library and information science. Both corpora were obtained from ITHAKA/JSTOR under its Text Analysis Support Terms. Using natural language processing in Python, the project tags parts of speech, extracts verbs and their grammatical contexts, and uses rules built on the grammatical structure of each sentence to separate authors’ claims about their own work from their reports of others’ work. It then tracks verb frequencies across decades. The aim is to understand what shifts in this language reveal about changing ideas of scholarly and professional work in each field. Expected outputs are a journal article, conference presentations, teaching materials, the project’s code, and, pending confirmation from JSTOR, a derived dataset of verb-level counts.

**Status:** **In-Progress.** This research is still in its early stages, specifically at the point of project setup and data cleanup.

## Data
The data for this project was access from JSTOR and the initial dataset is not shareable. Lists of items included in the analysis and derived products are forthcoming, in accordance with the terms of use of JSTOR text and data mining data products. 

## Environment
- Python 3.14.10
- Uses a `venv` virtual environment with `pip`, specifics of which are in the `requirements.txt` file. 
> Note: This repo is intended to use the `nbstripout` library to remove the outputs of notebooks to ensure that data is not inadvertently disclosed. This must be installed in each cloned repo. 

## AI Use
One of the goals of this project is to think through the ways that AI can be used productively in humanities research projects and to experiment with different approaches while maintaining scholarly rigor, transparency, and focusing on learning and development. 

To this end, I am experimenting with developing and using an "AI management plan" that, following the Weaver (2024) AI Disclosure Framework, lays out the permissible uses of AI within the scope of this project. This AI management plan was developed with the assistance of Claude Opus 5.5 (Anthropic) and the specific details of the permissible uses are laid out in the AI_USE.md file included in this repo. 

## License
The code covered in this repo is covered under an MIT License. This excluded the original data from JSTOR. 

## Citation
Forthcoming

