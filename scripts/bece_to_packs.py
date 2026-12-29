#!/usr/bin/env python3
"""Turn the Junior WAEC question bank (flutter_examready/assets/data/*.json)
into the JAMB app's question packs (format v2) and syllabus files, for the
JAMB-style app in flutter_cbt/.

Run from the repository root:  python3 scripts/bece_to_packs.py
Writes flutter_cbt/assets/question_packs/practice_bece_<code>.json and
flutter_cbt/backend/src/syllabus/<slug>.json. Question ids are
BECE-<CODE>-<number> from the bank's own numbers, so never renumber them.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "flutter_examready" / "assets" / "data"
APP = ROOT / "flutter_cbt"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from subtopics import classify  # noqa: E402

PACKS = APP / "assets" / "question_packs"
SYLLABUS = APP / "backend" / "src" / "syllabus"

# bank slug -> (subject code, name shown in the app)
SUBJECTS = {
    "english-language": ("ENG", "English Language"),
    "mathematics": ("MTH", "Mathematics"),
    "national-values-education": ("NVE", "National Values Education"),
    "physical-health-education": ("PHE", "Physical and Health Education"),
    "cultural-creative-arts": ("CCA", "Cultural and Creative Arts"),
    "pre-vocational-studies": ("PVS", "Pre-Vocational Studies"),
    "computer-studies": ("CMP", "Computer Studies"),
    "french-language": ("FRE", "French"),
    "hausa": ("HAU", "Hausa"),
    "igbo-language": ("IGB", "Igbo"),
    "yoruba-language": ("YOR", "Yoruba"),
    "basic-science": ("BSC", "Basic Science"),
    "business-studies": ("BUS", "Business Studies"),
    "history": ("HIS", "History"),
    "christian-religious-studies": ("CRS", "Christian Religious Studies"),
}

REVIEWED_AT = "2026-12-29"
# Raise when the bank changes, so phones that already seeded a pack load the new one.
PACK_VERSION = 4
FREE_ONE_IN = 5  # about one question in five is open on the free plan


def topic_tag(name: str) -> str:
    """Same rule as topicTagOf in lib/features/topic_drill/domain/entities/syllabus.dart."""
    return re.sub(r"^_+|_+$", "", re.sub(r"[^a-z0-9]+", "_", name.lower()))


def fnv1a(text: str) -> int:
    h = 0x811C9DC5
    for ch in text:
        h ^= ord(ch)
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h


def escape_dollars(text: str) -> str:
    # $...$ is LaTeX in the app; a plain dollar sign is written \$.
    return text.replace("$", r"\$")


def dart_string(text: str) -> str:
    return '"' + text + '"' if "'" in text else "'" + text + "'"


def dart_entry(tag, name):
    """One map line, broken after the colon past 80 columns, as dart format does."""
    line = f"  '{tag}': {dart_string(name)},"
    return line if len(line) <= 80 else f"  '{tag}':\n      {dart_string(name)},"


def main() -> None:
    PACKS.mkdir(parents=True, exist_ok=True)
    SYLLABUS.mkdir(parents=True, exist_ok=True)
    total = 0
    names = {}  # topic tag -> name shown in the app
    for slug, (code, name) in SUBJECTS.items():
        bank = json.loads((SRC / f"{slug}.json").read_text(encoding="utf-8"))
        topics = [t["name"] for t in sorted(bank["topics"], key=lambda t: t["index"])]

        # Sections are the bank's topics; topics are the syllabus subtopics.
        sub = classify(slug, bank["questions"], topics)
        sections = []
        for t in topics:
            counts = {}
            for q in bank["questions"]:
                if q["topic"] == t:
                    counts[sub[q["id"]]] = counts.get(sub[q["id"]], 0) + 1
            mixed = f"{t}: mixed questions"
            order = sorted(counts, key=lambda n: (n == mixed, -counts[n], n))
            sections.append({"name": t, "topics": [{"name": n, "target": counts[n]} for n in order]})
        tags = [topic_tag(x["name"]) for sec in sections for x in sec["topics"]]
        assert len(tags) == len(set(tags)), (slug, "two topics share a tag")
        for sec in sections:
            for x in sec["topics"]:
                assert names.setdefault(topic_tag(x["name"]), x["name"]) == x["name"], x["name"]
        syllabus = {
            "subject": name,
            "target": len(bank["questions"]),
            "note": "Junior WAEC (BECE) syllabus topics, sorted by scripts/subtopics.py.",
            "sections": sections,
        }
        (SYLLABUS / f"{slug}.json").write_text(
            json.dumps(syllabus, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )

        questions = []
        free_topics = set()
        for q in bank["questions"]:
            qid = f"BECE-{code}-{int(q['id']):04d}"
            free = fnv1a(qid) % FREE_ONE_IN == 0
            if free:
                free_topics.add(sub[q["id"]])
            questions.append(
                {
                    "id": qid,
                    "question_text": escape_dollars(q["q"].strip()),
                    "has_formula": False,
                    "topic_tag": topic_tag(sub[q["id"]]),
                    "explanation": escape_dollars(q["explanation"].strip()),
                    "content": {
                        "source": "ExamReady original practice question (Junior WAEC)",
                        "syllabus_topic": sub[q["id"]],
                        "difficulty": q["difficulty"].lower(),
                        "reviewer": "ExamReady team",
                        "reviewed_at": REVIEWED_AT,
                        "review_status": "approved",
                        "explanation_status": "reviewed",
                    },
                    "publishable": True,
                    **({"free": True} if free else {}),
                    "options": [
                        {
                            "label": label,
                            "text": escape_dollars(text.strip()),
                            "is_correct": label == q["answer"],
                        }
                        for label, text in zip("ABCD", q["options"])
                    ],
                }
            )
        # Every topic has at least one free question.
        for t in sorted(set(sub.values())):
            if t not in free_topics:
                first = next(x for x in questions if x["content"]["syllabus_topic"] == t)
                first["free"] = True

        pack = {
            "format_version": 2,
            "pack_id": f"practice-bece-{code.lower()}",
            "version": PACK_VERSION,
            "description": "Original ExamReady Junior WAEC (BECE) practice questions.",
            "exam": {"code": "BECE", "name": "Basic Education Certificate Examination (Junior WAEC)"},
            "subject": {"code": code, "name": name},
            "content_defaults": {
                "licence_status": "original",
                "author": "ExamReady",
            },
            "questions": questions,
        }
        out = PACKS / f"practice_bece_{code.lower()}.json"
        out.write_text(json.dumps(pack, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        free = sum(1 for x in questions if x.get("free"))
        print(f"{out.name}: {len(questions)} questions, {free} free, {len(tags)} topics")
        total += len(questions)
    dart = [
        "/// Topic names as written, by topic tag. Made by",
        "/// scripts/bece_to_packs.py in the question bank; never edit by hand.",
        "const beceTopicNames = {",
        *(dart_entry(k, v) for k, v in sorted(names.items())),
        "};",
    ]
    out = APP / "lib" / "features" / "exam" / "presentation" / "widgets" / "bece_topic_names.dart"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(dart) + "\n", encoding="utf-8")
    print("total", total)


if __name__ == "__main__":
    main()
