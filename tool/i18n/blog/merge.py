"""Merge tr_<lang>.py (SINK, SPLIT lists, NAMES) into the per-post JSON files used by i18n_pages.py."""
import importlib.util, json
from pathlib import Path
HERE = Path(__file__).parent
POSTS = {"SINK": "sinking-funds-annual-expenses", "SPLIT": "split-bills-with-flatmates"}
for f in sorted(HERE.glob("tr_*.py")):
    lang = f.stem[3:]
    spec = importlib.util.spec_from_file_location(f.stem, f); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    for var, slug in POSTS.items():
        p = HERE / f"{slug}.json"; d = json.loads(p.read_text(encoding="utf-8"))
        lst = getattr(mod, var)
        assert len(lst) == len(d["en"]), (lang, slug, len(lst), len(d["en"]))
        d[lang] = lst; d["__name__"][lang] = mod.NAMES[slug]
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("merged", lang)
