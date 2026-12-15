import copy
import os

import yaml
from jinja2 import Environment, FileSystemLoader

# Define paths relative to this script
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(SRC_DIR, "cv_data.yaml")
TEMPLATE_FILE = "cv_template.md.j2"
OUT_ES = os.path.join(SRC_DIR, "CV_Gonzalo_DiazAmor.md")
OUT_EN = os.path.join(SRC_DIR, "english", "CV_Gonzalo_DiazAmor_EN.md")
VARIANTS_DIR = os.path.join(SRC_DIR, "variants")


def apply_variant(data, v):
    """Same CV, different headline: title, summary, skill and project order, hidden bullets."""
    d = copy.deepcopy(data)
    d["titles"], d["profile"] = v["title"], v["profile"]
    if "skills_order" in v:
        assert sorted(v["skills_order"]) == list(range(len(data["skills"]))), f"{v['id']}: skills_order must list every skill once"
        d["skills"] = [data["skills"][i] for i in v["skills_order"]]
    if "projects_order" in v:
        by_title = {p["title"]: p for p in data["projects"]}
        assert sorted(v["projects_order"]) == sorted(by_title), f"{v['id']}: projects_order must list every project once"
        d["projects"] = [by_title[t] for t in v["projects_order"]]
    hide = v.get("hide", {})
    jobs = {job["id"]: job for job in d["experience"]}
    assert set(hide) <= set(jobs), f"{v['id']}: unknown job id in hide"
    for job_id, idx in hide.items():
        hl = jobs[job_id]["highlights"]
        assert len(hl["en"]) == len(hl["es"]), f"{job_id}: en and es highlights must be parallel to hide by index"
        jobs[job_id]["highlights"] = {lang: [h for i, h in enumerate(items) if i not in idx] for lang, items in hl.items()}
    return d


def render(template, data, lang, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(template.render(lang=lang, **data))
    print(f"✅ Generated {path}")


def build_cvs():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    template = Environment(loader=FileSystemLoader(SRC_DIR)).get_template(TEMPLATE_FILE)

    # Default CV: keeps its file names so existing links don't break
    render(template, data, "es", OUT_ES)
    render(template, data, "en", OUT_EN)

    for v in data.get("variants", []):
        vd = apply_variant(data, v)
        for lang in ("en", "es"):
            render(template, vd, lang, os.path.join(VARIANTS_DIR, f"CV_Gonzalo_DiazAmor_{v['id']}_{lang.upper()}.md"))


if __name__ == "__main__":
    build_cvs()
