# CV Automation Pipeline

This repository contains the source data and scripts for generating perfectly synchronized bi-lingual (English and Spanish) versions of Gonzalo Díaz Amor's CV.

The pipeline separates content data from layout and design, ensuring that as new experiences are added, both language versions and PDF files are updated seamlessly and accurately without duplication of effort.

## Repository Structure

- `src/cv_data.yaml`: **The source of truth.** All CV content resides here.
- `src/cv_template.md.j2`: The Jinja2 template dictating the layout of the Markdown file.
- `src/build_cv.py`: Python script that reads the YAML data and renders the template to produce the English and Spanish Markdown files.
- `generate_pdf.sh`: Main executable script. Runs the Python build and then uses Pandoc to generate the final PDFs.
- `src/CV_Gonzalo_DiazAmor.md`: Auto-generated Spanish Markdown output.
- `src/english/CV_Gonzalo_DiazAmor_EN.md`: Auto-generated English Markdown output.
- `output/`: Directory where the final PDF files are generated.
- `src/variants/`: Auto-generated Markdown for each profile in the `variants` block of `cv_data.yaml` (same experience, different headline, summary, skill and project order, and hidden bullets). Their PDFs go to `output/CV_Gonzalo_DiazAmor_<id>_<EN|ES>.pdf`.

## Requirements

The generation pipeline requires Python 3 and Pandoc. To install the required Python libraries, run:

```bash
pip install pyyaml jinja2
```

## Modifying the CV Data

To update or add new items to the CV, you **do not** need to edit the separate Markdown files manually. 

1. Open `src/cv_data.yaml`.
2. Locate the section you wish to update (e.g., `experience`, `education`, `skills`).
3. Add or modify the data. For text that varies by language, ensure both `en` and `es` keys are populated.
4. Save the file.

*Example item format:*
```yaml
  - id: "new_job"
    title:
      en: "Senior Data Scientist"
      es: "Data Scientist Semi-Senior"
    company:
      en: "Example Corp"
      es: "Example Corp"
...
```

## Generating the Final CVs

To generate both the Markdown updates and compile the new PDFs, simply execute the main shell script from the repository root:

```bash
./generate_pdf.sh
```

This command will:
1. Run `build_cv.py` to rewrite the `.md` files based on the latest `cv_data.yaml`.
2. Execute Pandoc to convert the newly built Markdown files into high-quality PDFs placed in the `output/` directory.

## Adding a New CV Version

Every version shares the same experience, projects, education and skills. A version only changes the headline, the summary, the order of skills and projects, and which bullets are hidden. To add one:

1. Add a block at the end of the `variants` list in `src/cv_data.yaml`:

```yaml
variants:
  - id: "MLEngineer"                 # used in the file names, no spaces
    title:
      en: "Machine Learning Engineer — ..."
      es: "Machine Learning Engineer — ..."
    profile:
      en: "Summary in English."
      es: "Resumen en español."
    skills_order: [3, 2, 1, 0, 4, 5, 6, 7]   # optional: indexes of `skills`, each one exactly once
    projects_order: ["sft-dpo-eval", "llm-judge-stats", "right-sizing-noninferiority"]   # optional: every project title once
    hide:                                    # optional: bullets to hide, by job id and index (starting at 0)
      aiengineer_beway: [3]
```

2. Run `./generate_pdf.sh` (or push to `main` and let GitHub Actions do it). It writes `src/variants/CV_Gonzalo_DiazAmor_<id>_<EN|ES>.md` and `output/CV_Gonzalo_DiazAmor_<id>_<EN|ES>.pdf`. The default CV keeps its file names.

The build stops with an error if `skills_order` or `projects_order` skip or repeat an item, if `hide` names an unknown job, or if that job's `en` and `es` bullets are not parallel lists.

## Automated CI/CD (GitHub Actions)

This repository includes a GitHub Actions workflow (`.github/workflows/generate_cv.yml`) that completely automates CV generation.

Whenever a push is made to the `main` branch containing changes to `src/cv_data.yaml` (or the generation scripts), GitHub Actions will automatically:
1. Setup a Python environment and install the required dependencies (`pyyaml`, `jinja2`).
2. Install Pandoc and LaTeX essentials.
3. Execute `./generate_pdf.sh` to build fresh Markdown files and PDFs.
4. Auto-commit and push the newly generated files back to the repository.

You simply edit the data, push your commit, and let GitHub handle the rest!

## Credits

The build pipeline is based on [GEJ1/cv](https://github.com/GEJ1/cv).
