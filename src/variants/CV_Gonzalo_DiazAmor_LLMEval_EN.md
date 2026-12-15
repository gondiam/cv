# Gonzalo Díaz Amor
**AI/ML Research Engineer — LLM Evaluation, RAG & Fine-tuning · Healthcare & Pharma**

Palencia, Spain (CET) · Remote · Open to EOR or contractor

[gdiazamor.ds@gmail.com](mailto:gdiazamor.ds@gmail.com) | [+34 693 29 97 47](tel:+34693299747)\
[linkedin.com/in/gdiazamor](https://www.linkedin.com/in/gdiazamor/) | [github.com/gondiam](https://github.com/gondiam) | [gondiam.github.io/Gonzalo_Portfolio](https://gondiam.github.io/Gonzalo_Portfolio)



## Professional Summary

AI/ML Research Engineer and statistician with 6 years across pharma, healthtech, and mobility, focused on proving whether LLM systems actually work. Designed LLM-as-a-Judge audits and a RAG pipeline with pre-registered evaluation, fine-tuned Qwen3 with SFT and DPO on PubMedQA, and tested cheaper models against larger ones as a non-inferiority trial on MedQA. Maintains llm-judge-stats, an open-source package on PyPI for judge reliability, and reports failed hypotheses alongside the wins, such as a hallucination rate cut from 57.5% to 14%, still short of the 5% target.


## Relevant Experience


### AI/ML Research Engineer
**BeWay (rejoined by invitation)** | *Jan 2026 - Present* | Remote



*   **LLM-as-a-Judge for decision audits:** designed a judge that audits narrative–quantitative consistency in multi-criteria decision analyses (BOCR/AHP), mitigating position bias with per-replica shuffling and 5-replica majority voting.

*   Reached 91.7% unanimous verdicts across replicas over 1,272 comparisons, showing the judge was stable enough to trust at scale.

*   Flagged 19% of comparisons as narrative–quantitative contradictions and routed only those to targeted human review, replacing exhaustive manual checks.

*   Benchmarked 36 runs across 2 models (GPT-4o, GPT-5.2) and 3 temperatures, refining the prompt over 5 human-reviewed iterations.

*   Co-authored the chapter on this system, *Choice Engine: An LLM and AHP-Powered Behavioral Science Tool* (Behavioral Economics Guide 2026), leading its preregistered evaluation and LLM judge: 17 of 18 confirmatory tests significant replicating Spence and Kahneman & Tversky.

*   **RAG evidence builder (PoC, lead developer):** end-to-end pipeline with human-in-the-loop source curation: multi-format ingestion, LLM-as-a-Judge source scoring, hybrid retrieval (dense + BM25, RRF), and multi-agent synthesis with mandatory chunk-level citations (LangChain orchestration, Gemini API, local Phi-3 fallback).

*   Pre-registered the evaluation protocol (confirmatory vs. exploratory hypotheses, power analysis, bootstrap CIs, Benjamini-Hochberg): LLM–expert source selection met the criterion (F1 = 0.762 vs. 0.70 threshold) after I caught a caching bug that produced a spurious F1 = 0.45. Generalized these statistics into the open-source package llm-judge-stats.

*   Reported failed hypotheses without post-hoc threshold changes: LLM–human quality scores correlated weakly (Spearman rho = 0.19, 95% CI -0.09 to 0.45); chunk-level citations cut the audited hallucination rate from 57.5% to 14.0%, still above the pre-registered 5%.

*   Shipped a React/TypeScript + FastAPI web app with live SSE progress for non-technical analysts, Dockerized, with pytest and CI (mypy, flake8).


*Tech stack:* Python, R, OpenAI API, Gemini API, Hugging Face transformers, ChromaDB, FastAPI, React, TypeScript, AWS (S3), Docker, GitHub Actions.


### AI/ML Specialist Data Scientist
**Daiichi-Sankyo (Contract)** | *Nov 2025 - Dec 2025* | Remote



*   Worked on the discovery phase of a Causal AI engagement linking German environmental data to ~100,000 patients, screening ~200 candidate drivers of patient outcomes with Double ML and Causal Forest.

*   Contributed to the causal analysis framework (confounder selection, estimation strategy) that set the methodology for the subsequent effect-estimation phase.

*   Built the data infrastructure and high-performance analytics scripts for Google Cloud deployment.


*Tech stack:* Python, Google Cloud.


### Behavioral Data Scientist
**BeWay** | *Jun 2025 - Oct 2025* | Remote



*   Supported a Geo Data Science analysis across hundreds of features to measure product penetration over 60M+ tickets and inform strategic decisions.

*   Owned survival and funnel analytics on 10k+ customers to identify conversion barriers and accelerate time-to-first-purchase.


*Tech stack:* R, Python, Quarto, AWS (S3, Athena, Redshift), PostgreSQL, Git.


### Data Science Specialist
**Minsait** | *Nov 2023 - Jun 2025* | Remote



*   Built an enterprise OMOP-CDM data lake integrating clinical and operational sources from 3 major Madrid hospitals.

*   Owned RESTful ML/AI inference APIs with FastAPI, enabling embeddings, vector search, and LLM-powered analytics for downstream applications.

*   Deployed 100+ components with Docker and Airflow for ELADAIS, a NextGenerationEU-funded federated health-data platform: data preprocessing, supervised and unsupervised ML models, and anonymization methods.


*Tech stack:* R, Python, Docker, FastAPI, PowerShell, GitLab, MySQL, PostgreSQL, Spark, Airflow, OHDSI.


### Data Scientist
**TFS HealthScience** | *Jun 2022 - May 2023* | Remote



*   Served as programming lead for a Phase IV study, validating SDTM and ADaM workflows.

*   Delivered propensity-score-matched comparative analyses on real-world evidence (RWE) from 20,000 patients over 7 years, supporting the case to the EMA for using real-world evidence instead of a new clinical trial, plus regulatory-ready statistical plans and study reports.


*Tech stack:* R, SAS, Python, CDISC, OHDSI.


### Data Scientist
**Animal Data Analytics (formerly PigCHAMP Pro Europa)** | *Sep 2020 - Jun 2022* | Remote

*Segovia-based provider of herd-management software, benchmarking, and data science services for the swine and animal health industry, serving international clients.*



*   Delivered analytics and ML solutions for 5+ international clients across clinical and commercial engagements, working remotely in English.

*   Led a 2-person team to build a regression model that reduced RMSE by 7% vs. the baseline model, with fully reproducible reporting in RMarkdown.

*   Co-authored peer-reviewed research as second author (“Feed intake patterns of modern genetics lactating sows”, *Porcine Health Management*, 2023), owning data curation and analysis: applied unsupervised ML (PAM clustering, silhouette-based model selection in R) to electronic-feeder data from 585 sows and 1,058 lactations, identifying 5 feeding patterns.

*   Quantified the effect of those feeding patterns on reproductive outcomes with GLMMs and non-parametric tests in SAS.


*Tech stack:* R, Python, SAS, RMarkdown, PyTorch, TensorFlow, MongoDB.




## Selected Projects


**llm-judge-stats** | *Open-source Python package on PyPI* | [github.com/gondiam/llm-judge-stats](https://github.com/gondiam/llm-judge-stats)


*   Statistics to check whether an LLM judge can be trusted: Cohen's/Fleiss' kappa, ICC, F1/MCC with bootstrap CIs, sample-size planning, and position-bias shuffling; tests validated against published values.

*   Applied to the public MT-Bench human judgments (1,814 items): GPT-4 vs. human-majority kappa = 0.51 (95% CI 0.47-0.54), on par with the human-human kappa of 0.50, with 15.8% position-inconsistent verdicts. The same data gives kappa = 0.38 under a different label order.


**sft-dpo-eval** | *Pre-registered post-training study* | [github.com/gondiam/sft-dpo-eval](https://github.com/gondiam/sft-dpo-eval)


*   Fine-tuned Qwen3-1.7B on PubMedQA with SFT followed by DPO (LoRA, TRL) on a free Kaggle T4 GPU, committing the analysis plan before any training run.

*   SFT raised accuracy from 38.6% to 71.7% (+33.1 pts, 95% CI 27.4–38.9). DPO added no gain (–1.0 pt) and was reported as a null result. An exploratory analysis traced a ~7-pt MMLU drop mainly to repetition loops.

*   Three seeds, paired comparisons with 95% CIs and Holm correction, run with llm-judge-stats.


**right-sizing-noninferiority** | *Pre-registered non-inferiority study* | [github.com/gondiam/right-sizing-noninferiority](https://github.com/gondiam/right-sizing-noninferiority)


*   Tested whether a cheaper LLM can replace a larger one as a clinical-style non-inferiority trial (ICH E9/E10): margins fixed before the test run, Qwen3 1.7B–8B on 1,273 MedQA items, Holm-adjusted.

*   No cheaper option was shown non-inferior: 4B vs. 8B –9.2 pts (95% CI –12.0 to –6.4); 4-bit quantization –3.3 pts and a confidence cascade –2.4 pts, both measurably worse. A 1.7B sensitivity control confirmed the setup tells models apart.



## Education


*   **MSc. Big Data & Data Science** | VIU (2025) · Thesis: Trading strategy optimization with Deep Learning & quantitative analysis
*   **BSc. Statistics** | UVa – Valladolid, Spain (2020)

## Certifications


*   **AI Agents Intensive Course** — Google x Kaggle *(2025)*
*   **6.86x: Machine Learning with Python – From Linear Models to Deep Learning** — MITx *(2021)*





## Technical Skills


*   **LLM Evaluation & Statistics:** LLM-as-a-Judge, bias mitigation, pre-registered evaluation protocols, power analysis, bootstrap CIs, inter-rater agreement (Cohen's kappa, ICC), Spearman, F1/MCC, Benjamini-Hochberg.
*   **GenAI & LLMs:** RAG pipelines, hybrid retrieval (dense + BM25, RRF), multi-agent pipelines, embeddings, vector search (ChromaDB), prompt engineering, LangChain, LLM-based architectures, LLM fine-tuning (SFT, DPO, LoRA, TRL).
*   **Languages & ML:** Python, R, SQL, SAS, PyTorch, TensorFlow, Scikit-Learn, Pandas, NumPy, Causal ML (Causal Forest, Double ML), survival analysis, predictive modeling.
*   **MLOps & Cloud:** Docker, Apache Airflow, AWS, GCP, Git (GitHub, GitLab), CI/CD.
*   **Data Engineering & Databases:** ETL pipelines, MySQL, PostgreSQL, MongoDB.
*   **Clinical Data Standards:** CDISC (SDTM, ADaM), OMOP-CDM (OHDSI).
*   **AI-Assisted Development:** Claude Code, Cursor, Google Antigravity, Warp.
*   **Languages:** Spanish (Native), English (professional; working language for 5+ years in international projects).