"""Put the VenLearn textbooks, workbooks, and teacher editions into the site's plan.

Run after building the books (python3 textbooks/build_all.py):

    python3 tools/integrate-textbooks.py

What it does, for every school day from 2026-10-26 on (the current core + electives plan):
  * adds the books to the resource library (teacher editions are parent-only),
  * makes each scheduled textbook lesson the assigned reading for that day, with exact printed and PDF pages
    for the textbook and workbook (students) and the teacher edition (parents),
  * rewrites that subject's task text to point at the lesson, and lists Friday checks and tests,
  * adds Art (Mon/Wed) as its own subject on days its book covers,
  * takes Spanish out of the year for both grades (the beginner-Spanish segment, practice, standards, materials, and
    weekly pattern), and replaces The Tempest in Grade 7 ELA with A Christmas Carol (old Tempest materials and the
    Shakespeare independent reading are dropped; the reading list's replacements are added),
  * records each day's lesson title so the calendar, agenda, and Home Assistant show it,
  * writes textbook-schedule.json (all books, including the parent's Data Science & Psychometrics book) and
    adds every book to the Books library.

Re-runnable: the first run saves the original plan to tools/textbook-baseline.json.gz and every run starts
from that baseline, so lessons added later (as more units are written) simply appear."""
import copy, datetime as dt, gzip, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools")); sys.path.insert(0, os.path.join(ROOT, "textbooks"))
from curriculum_pack import load, save
from build import BOOKS
from content import sched

START = "2026-10-26"
DL = "/downloads/textbooks"
COVER_PAGES = 2                     # front cover + inside cover before printed page 1
BASELINE = os.path.join(ROOT, "tools", "textbook-baseline.json.gz")
SUBJECT_OF = {"math": "math", "ela": "ela", "science": "science", "social": "social", "art": "art", "data": "data"}
PREFIX = {"math": "Math:", "ela": "ELA:", "science": "Sci:", "social": "SS:", "art": "Art:"}
LABEL = {"math": "Math", "ela": "ELA", "science": "Science", "social": "Social Studies", "art": "Art"}
KIND_TITLE = {"textbook": "Student Textbook", "workbook": "Student Workbook", "teacher": "Teacher Edition"}
TASK_SPLIT = re.compile(r"\s+(?=Math:|ELA:|Sci:|SS:|Art:|Life:|CS:|Skills:|Sp:|Friday:)")
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}
OLD_SPANISH = ["Practice beginner Spanish for 10-15 minutes.",
               "Include spelling/grammar editing and 10-15 minutes of beginner Spanish practice; read or listen to model phrases and use the current Spanish booklet."]
SHAKESPEARE = re.compile(r"Tempest|Shakespeare", re.I)
CAROL_BOOKS = ("rl7-littlewomen", "rl7-lays")            # reading-list books that replace the Shakespeare independent reading


def iso(label):
    """'Mon Oct 26' or 'Thu Nov 5 (homework) or as needed' -> '2026-10-26'."""
    m = re.match(r"\w{3} (\w{3}) (\d+)", label or "")
    if not m: return None
    mo = MONTHS[m.group(1)]
    return dt.date(2026 if mo >= 9 else 2027, mo, int(m.group(2))).isoformat()   # school year Oct 2026 – Aug 2027


def stem(book):
    return "data-science-psychometrics" if book.subject == "data" else f"grade{book.grade}-{book.subject}"


def page_index(book, kind):
    """heading text -> (first printed page, last printed page)"""
    path = os.path.join(ROOT, "downloads", "textbooks", f"{stem(book)}-{kind}.toc.json")
    if not os.path.exists(path): return {}
    toc = json.load(open(path)); out = {}
    last = toc[-1]["page"] + 40
    for i, e in enumerate(toc):
        nxt = next((x["page"] for x in toc[i + 1:] if x["page"] > e["page"]), None)
        out.setdefault(re.sub(r"<[^>]+>", "", e["text"]), (e["page"], (nxt - 1) if nxt else e["page"] + 3))
    return out


def rng(p): return f"p. {p[0]}" if p[0] == p[1] else f"pp. {p[0]}–{p[1]}"


def collect(key):
    """Every dated item in a book: lessons, weekly checks, reviews, and tests, with page ranges per book kind."""
    book = BOOKS[key]()
    idx = {k: page_index(book, k) for k in book.kinds}
    items = []
    for U in book.units:
        for L in U.lessons:
            head = f"Lesson {L.num}: {L.title}"
            items.append(dict(date=iso(L.date), kind="lesson", unit=U.num, unit_title=U.title, num=L.num, title=L.title, heading=head,
                              pages={k: idx[k].get(head) for k in book.kinds}, reader=reader_refs(book, L)))
        for C in list(U.checks) + [U.test]:
            items.append(dict(date=iso(C.date), kind="test" if C.kind == "test" else "check", unit=U.num, unit_title=U.title, title=C.title, minutes=C.minutes,
                              pages={"workbook": idx.get("workbook", {}).get(C.title), "teacher": idx.get("teacher", {}).get(C.title + " — Answer Key")}))
        R = U.review
        items.append(dict(date=iso(R.date), kind="review", unit=U.num, unit_title=U.title, title=R.title,
                          pages={"workbook": idx.get("workbook", {}).get(R.title), "teacher": idx.get("teacher", {}).get(R.title + " — Answer Key")}))
    return book, [i for i in items if i["date"]]


def rid(book, kind): return f"tb-{stem(book)}-{kind}"


# ---------------------------------------------------------------- ELA Readers (textbooks/readers/build_readers.py)
READER_PART = {"King Arthur and the Round Table Reader": "arthur", "Treasure Island Reader": "treasure", "A Christmas Carol Reader": "carol",
               "Strange Case of Dr. Jekyll and Mr. Hyde Reader": "jekyll", "The Time Machine Reader": "timemachine",
               "The Genius of the Harlem Renaissance Reader": "harlem"}
HARLEM_KEYS = [("language of race", "Introduction and a Note on Historical Language"), ("dunbar", "Literary Tradition and Paul Laurence Dunbar"),
               ("great migration", "The Great Migration and Charles S. Johnson"), ("black press", "Harlem, the Black Press, and J. A. Rogers"),
               ("new negro", "The New Negro: Locke and Kellogg"), ("langston hughes", "Langston Hughes"), ("georgia douglas", "Georgia Douglas Johnson"),
               ("mcdougald", "Elise Johnson McDougald")]


def reader_index(grade):
    path = os.path.join(ROOT, "downloads", "textbooks", f"grade{grade}-ela-reader.index.json")
    return json.load(open(path)) if os.path.exists(path) else None


def reader_sections(part, section):
    """A lesson's Reader assignment ('Chapters 5–6: ...', 'Stave One (first section)') -> section names in the Reader index."""
    low = section.lower()
    if part == "harlem":
        return [name for key, name in HARLEM_KEYS if key in low]
    if part == "carol":
        from readers.carol import INTRO, SECTIONS
        return [n for n in [INTRO["title"]] + [s["name"] for s in SECTIONS] if n.lower() in low]
    out = []
    m = re.search(r"chapters? (\d+)(?:\s*(?:–|-|and)\s*(\d+))?", low)
    if m:
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        out = [f"Chapter {a}", f"Chapter {b}"] if "and" in low[m.start():m.end()] else [f"Chapter {n}" for n in range(a, b + 1)]
    for extra in ("After the Story", "Epilogue", "The Voyage", "Blackbeard"):
        if extra.lower() in low: out.append(extra)
    return out


def reader_refs(book, L):
    """Reader pages for an ELA lesson: [{part, label, printed, pdf}] (one entry per Reader section)."""
    if book.subject != "ela": return []
    from engine import ReaderAssign
    idx = reader_index(book.grade)
    if not idx: return []
    found, seen = [], set()
    def walk(o):
        if id(o) in seen: return
        seen.add(id(o))
        if isinstance(o, ReaderAssign): found.append(o); return
        if isinstance(o, (list, tuple)): [walk(x) for x in o]
        elif hasattr(o, "__dict__") and not isinstance(o, type): [walk(v) for v in vars(o).values()]
    walk(L)
    refs = []
    for ra in found:
        part = READER_PART.get(ra.book)
        if not part or part not in idx["parts"]: continue
        P = idx["parts"][part]
        for name in reader_sections(part, ra.section):
            sec = P["sections"].get(name)
            if not sec: continue
            prev = refs[-1] if refs else None
            if prev and prev["part"] == P["short"] and prev["printed"][1] + 1 == sec["printed"][0]:   # contiguous sections read as one
                prev.update(section=prev["section"] + " – " + name, label=f"{prev['label']} – {name}", printed=[prev["printed"][0], sec["printed"][1]], pdf=[prev["pdf"][0], sec["pdf"][1]])
            else:
                refs.append({"part": P["short"], "section": name, "label": f"{P['short']}, {name}", "printed": list(sec["printed"]), "pdf": list(sec["pdf"])})
    return refs


def resources_for(book):
    out = {}
    for kind in book.kinds:
        name = book.title if book.subject != "data" else "Data Science & Psychometrics"
        out[rid(book, kind)] = {
            "title": f"{name}: {KIND_TITLE[kind] if book.subject != 'data' else kind.title()}",
            "url": f"{DL}/{stem(book)}-{kind}.pdf", "provider": "VenLearn", "kind": "Teacher guide" if kind == "teacher" else "Textbook",
            "access": "Parent only" if kind == "teacher" or book.subject == "data" else "Included",
            "note": {"textbook": "The lesson to read together each day.", "workbook": "Practice pages, weekly checks, and tests for every lesson.",
                     "teacher": "Lesson plans, timing, and answer keys for every workbook page, check, and test."}[kind],
            "teacher_only": kind == "teacher" or book.subject == "data", "reviewed": "2026-10-27"}
    if book.subject == "ela" and reader_index(book.grade):
        out[rid(book, "reader")] = {"title": f"Grade {book.grade} ELA Reader", "url": f"{DL}/{stem(book)}-reader.pdf", "provider": "VenLearn",
                                    "kind": "Textbook", "access": "Included", "teacher_only": False, "reviewed": "2026-10-28",
                                    "note": "Every story, play, novel, and selection the ELA lessons read. Each part keeps its own page numbers."}
    return out


def reading(book, kind, item, weekday, section):
    p = item["pages"].get(kind)
    if not p: return None
    return {"resource_id": rid(book, kind), "section": section, "printed": [p[0], p[1]], "pdf": [p[0] + COVER_PAGES, p[1] + COVER_PAGES], "weekdays": [weekday]}


def lesson_task(subject, book, item):
    tb, wb, te = (item["pages"].get(k) for k in ("textbook", "workbook", "teacher"))
    s = f"{PREFIX[subject]} Lesson {item['num']}: {item['title']} - Read the textbook lesson together"
    s += f" ({rng(tb)})" if tb else ""
    for r in item.get("reader") or []:
        s += f", read in your Reader: {r['label']} ({rng(r['printed'])})"
    s += f", then complete Workbook Lesson {item['num']}" + (f" ({rng(wb)})" if wb else "") + "."
    if te: s += f" Parent: Teacher Edition {rng(te)}."
    return s


def friday_task(entries):
    parts = []
    for subject, book, item in entries:
        wb = item["pages"].get("workbook")
        parts.append(f"{LABEL[subject]}: {item['title']}" + (f" (Workbook {rng(wb)})" if wb else ""))
    return "Friday: Weekly checks and tests in the workbooks: " + "; ".join(parts) + ". Then finish, revise, take a field trip, or catch up."


def split_tasks(text):
    return [s.strip() for s in TASK_SPLIT.split(text.strip().strip('"')) if s.strip()]


def drop_old_spanish(seg):
    for s in OLD_SPANISH:
        seg = seg.replace(" " + s, "").replace(s, "Include spelling/grammar editing." if "spelling/grammar" in s else "")
    return seg.strip()


def is_spanish_resource(r):
    return bool(re.search(r"lightbulblanguages|spanishlearninglab|[Ss]panish", json.dumps(r)))


def week_keys(days, grades=("4", "7")):
    """'grade-module-week' keys of the weeks with a school day from START on."""
    return {f"{g}-{d['module']}-{d['week']}" for date, gd in days.items() if date >= START for g, d in gd.items() if g in grades}


def remove_spanish(days, keys, lib, planner, ic, books_lib):
    """No Spanish this school year (decided Nov 2026): from START on, take the beginner-Spanish segment, practice, and standards out
    of every day, the Spanish materials out of the weekly plans, and Spanish out of the weekly pattern and the Books library."""
    spanish_ids = {k for k, r in lib["resources"].items() if is_spanish_resource(r)}
    for date, gd in days.items():
        if date < START: continue
        for g, d in gd.items():
            for rec in (d, keys.get(date, {}).get(g)):
                if not rec: continue
                tasks = " ".join(drop_old_spanish(x) if x.startswith("ELA:") else x for x in split_tasks(rec.get("tasks") or ""))
                if tasks != " ".join(split_tasks(rec.get("tasks") or "")): rec["tasks"] = tasks
                if rec.get("practice"): rec["practice"] = [p for p in rec["practice"] if "spanish" not in (p.get("title") or "").lower()]
                if rec.get("standards"): rec["standards"] = re.sub(r"\s*\|\s*Spanish:[^|]*", "", rec["standards"])
                if rec.get("integration"): rec["integration"] = rec["integration"].replace(" Spanish is Tuesday/Thursday.", "")
                if rec.get("subjects"): rec["subjects"] = [s for s in rec["subjects"] if s != "spanish"]
    weeks = week_keys(days)
    for wkey in weeks:
        m = lib["weeks"].get(wkey, {})
        m.pop("spanish", None)
        e = m.get("ela")
        if not e: continue
        drop = lambda r: r.get("resource_id") in spanish_ids or "spanish" in (r.get("section") or "").lower()
        e["readings"] = [r for r in e.get("readings", []) if not drop(r)]
        e["teacher_readings"] = [r for r in e.get("teacher_readings", []) if not drop(r)]
        for k in ("resources", "teacher_resources", "supplements"):
            if k in e: e[k] = [x for x in e[k] if x not in spanish_ids]
        e.pop("spanish_topic", None)
        if e.get("gap_note"): e["gap_note"] = e["gap_note"].replace(", and a beginner Spanish segment", "")
        if e.get("reading_instruction"):
            e["reading_instruction"] = re.sub(r"\s*Spanish: .*$", "", e["reading_instruction"].replace(" Beginner Spanish uses its separate selection within this block.", ""))
    for p in planner["plans"]:
        if p.get("standards"): p["standards"] = re.sub(r"\s*\|\s*Spanish:[^|]*", "", p["standards"])
        for w in p["weeks"]:
            if f"{p['grade']}-{p['module']}-{w['number']}" in weeks and w.get("integration"): w["integration"] = w["integration"].replace(" Spanish is Tuesday/Thursday.", "")
    for w in ic["weeks"]:
        if f"{w['grade']}-{w['module']}-{w['week']}" not in weeks: continue
        w["integration"] = (w.get("integration") or "").replace(" Spanish is Tuesday/Thursday.", "")
        w["subjects"].pop("spanish", None)
        e = w["subjects"].get("ela")
        if e:
            if e.get("reading_instruction"): e["reading_instruction"] = re.sub(r"\s*Spanish: .*$", "", e["reading_instruction"])
            e["resources"] = [x for x in e.get("resources", []) if x not in spanish_ids]
    ic["subjects"] = [s for s in ic["subjects"] if s["id"] != "spanish"]
    for src in (planner, ic):
        for day, items in (src.get("rotation") or {}).get("weekly_pattern", {}).items():
            src["rotation"]["weekly_pattern"][day] = ["ELA" if x == "ELA + beginner Spanish" else x for x in items]
    books_lib["subjects"].pop("spanish", None)
    books_lib["items"] = [b for b in books_lib["items"] if b.get("subject") != "spanish" and "lightbulblanguages" not in (b.get("url") or "")]


def replace_shakespeare(days, lib, books_lib):
    """Grade 7 ELA reads A Christmas Carol instead of The Tempest (decided Nov 2026): from START on, drop the Core Knowledge
    Tempest materials and the Shakespeare independent reading, and add the reading list's replacements to their module's ELA weeks."""
    old = {k for k, r in lib["resources"].items() if SHAKESPEARE.search(json.dumps(r, ensure_ascii=False))}
    rl = json.load(open(os.path.join(ROOT, "reading-list.json"), encoding="utf-8"))
    new = {b["id"]: b for b in rl["grades"]["7"]["books"] if b["id"] in CAROL_BOOKS}
    for k, b in new.items():
        lib["resources"][k] = {"title": f"{b['title']} ({b['author']}) — independent reading", "url": b["links"][0]["url"], "provider": "Project Gutenberg (public domain)",
                               "kind": "Ebook · 2026–27 reading list", "access": "Free e-book (EPUB, Kindle, web)", "note": b.get("note", ""), "teacher_only": False, "reviewed": "2026-11-02"}
    for wkey in week_keys(days, ("7",)):
        e = lib["weeks"].get(wkey, {}).get("ela")
        if not e: continue
        for k in ("resources", "teacher_resources", "supplements"):
            if k in e: e[k] = [x for x in e[k] if x not in old]
        for k in ("readings", "teacher_readings"):
            if k in e: e[k] = [r for r in e[k] if r.get("resource_id") not in old]
        for k, b in new.items():
            if b["module"] == int(wkey.split("-")[1]) and k not in e.setdefault("resources", []): e["resources"].append(k)
    books_lib["items"] = [b for b in books_lib["items"] if not (b.get("grade") == 7 and SHAKESPEARE.search(b.get("title") or ""))]
    for k, b in new.items():
        r = lib["resources"][k]
        books_lib["items"].append({"grade": 7, "subject": "ela", "title": r["title"], "url": r["url"], "provider": r["provider"], "kind": r["kind"],
                                   "access": r["access"], "teacher": False, "weeks": 4})


def extend_year(days, lib, planner, ic, keys):
    """Summer extension: school days after the original last day (Jul 16, 2027) through sched.LAST_DAY, so every textbook
    lesson and unit test has a day. Core subjects only (no elective); module 9 continues as weeks 5, 6, 7."""
    last = max(days)
    planner["calendar"]["instructionEnd"] = planner["calendar"]["end"] = sched.LAST_DAY.isoformat()
    planner["calendar"]["breaks"] = [b for b in planner["calendar"]["breaks"] if not b[2].startswith("Portfolio")]
    d0 = dt.date.fromisoformat(last) + dt.timedelta(1); added = 0
    while d0 <= sched.LAST_DAY:
        if d0.weekday() < 5 and not sched._off(d0):
            date, wd = d0.isoformat(), d0.weekday()
            tmpl_date = (dt.date.fromisoformat(last) - dt.timedelta(4 - wd)).isoformat()
            for g in ("4", "7"):
                t = days[tmpl_date][g]; mod = t["module"]; last_mon = dt.date.fromisoformat(last) - dt.timedelta(dt.date.fromisoformat(last).weekday())
                wk = t["week"] + ((d0 - dt.timedelta(wd)) - last_mon).days // 7
                n_ext = wk - t["week"]
                core = ["math", "ela", "science" if wd in (0, 2) else "social"] if wd < 4 else ["review"]
                # Placeholders; days with a scheduled textbook lesson are rewritten below to name the lesson and pages.
                filler = {"Math:": "Math: Year-end review - Rework missed problems from the unit reviews in the workbook and prepare for the year-end test.",
                          "ELA:": "ELA: Year-end review - Finish and revise portfolio pieces and prepare for the year-end test.",
                          "Sci:": "Sci: Catch-up - Finish any unfinished Science textbook lessons, or review the unit's vocabulary and investigations.",
                          "SS:": "SS: Catch-up - Finish any unfinished Social Studies textbook lessons, or review the unit's maps, timeline, and vocabulary."}
                segs = [filler["Math:"], filler["ELA:"], filler["Sci:" if wd in (0, 2) else "SS:"]] if wd < 4 else \
                       ["Friday: Review this week's textbook work, finish and revise, or catch up."]
                rec = copy.deepcopy(t) | {"date": date, "week": wk, "day": wd, "tasks": " ".join(segs), "subjects": core, "practice": [], "elective": None,
                    "goals": "Summer extension: daily Math and ELA; Science Monday/Wednesday; Social Studies Tuesday/Thursday. No elective.",
                    "integration": f"Summer extension week {n_ext} of 3: finish the year's textbook lessons and unit tests.",
                    "lesson_context": "Summer extension · core textbooks"}
                days.setdefault(date, {})[g] = rec
                keys[date] = keys.get(date, {}) | {g: {k: v for k, v in rec.items()}}
                wkey = f"{g}-{mod}-{wk}"
                if wkey not in lib["weeks"]:
                    src = lib["weeks"][f"{g}-{mod}-{t['week']}"]
                    lib["weeks"][wkey] = {k: copy.deepcopy(v) for k, v in src.items() if k in ("math", "ela", "science", "social", "review")}
                    plan = next(p for p in planner["plans"] if str(p["grade"]) == g and p["module"] == mod)
                    pw = copy.deepcopy(plan["weeks"][-1])
                    start = (d0 - dt.timedelta(wd)).isoformat()
                    pw |= {"number": wk, "start": start, "goals": rec["goals"], "integration": rec["integration"], "elective": None, "assessment": None,
                           "subjects_by_day": [["math", "ela", "science"], ["math", "ela", "social"], ["math", "ela", "science"], ["math", "ela", "social"], ["review"]]}
                    plan["weeks"].append(pw)
                    iw = copy.deepcopy(next(w for w in ic["weeks"] if str(w["grade"]) == g and w["module"] == mod and w["week"] == t["week"]))
                    iw |= {"week": wk, "school_week": iw["school_week"] + n_ext, "start": start, "assessment": (d0 + dt.timedelta(4 - wd)).isoformat(),
                           "integration": rec["integration"], "elective": None, "active_subjects": ["math", "ela", "science", "social", "review"],
                           "subjects": {k: v for k, v in iw["subjects"].items() if k in ("math", "ela", "science", "social")}}
                    ic["weeks"].append(iw)
                pw = next(w for p in planner["plans"] if str(p["grade"]) == g and p["module"] == mod for w in p["weeks"] if w["number"] == wk)
                pw["days"] = pw["days"] if isinstance(pw["days"], list) else []
                while len(pw["days"]) < 5: pw["days"].append("")
                pw["days"][wd] = rec["tasks"]; pw["subjects_by_day"][wd] = core
            added += 1
        d0 += dt.timedelta(1)
    return added


def rebrand(obj):
    """The program was renamed VenLearn in December 2026; older saved records still say VenvLearning."""
    return json.loads(json.dumps(obj, ensure_ascii=False).replace("VenvLearning", "VenLearn"))


def family_breaks(days, lib, planner, ic, keys):
    """Weeks the family took off unplanned (sched.FAMILY_BREAKS) become breaks like Thanksgiving: no daily packets, no
    planner or curriculum week, and a labeled break on the calendar. Returns the number of days removed."""
    import datetime as dt
    gone = 0
    for a, b in sched.FAMILY_BREAKS:
        for d in [k for k in days if a <= k <= b]:
            days.pop(d); keys.pop(d, None); gone += 1
        for pl in planner["plans"]:
            drop = [w for w in pl["weeks"] if a <= w["start"] <= b]
            for w in drop: lib["weeks"].pop(f"{pl['grade']}-{pl['module']}-{w['number']}", None)
            pl["weeks"] = [w for w in pl["weeks"] if w not in drop]
        ic["weeks"] = [w for w in ic["weeks"] if not a <= w["start"] <= b]
        if not any(x[0] == a for x in planner["calendar"]["breaks"]):
            planner["calendar"]["breaks"].append([a, b, "Family Break"])
    planner["calendar"]["breaks"].sort()
    return gone


def main():
    days, lib = load("daily-packets.json"), load("planner-resources.json")
    planner, ic = load("planner-data.json"), load("integrated-curriculum.json")
    books_lib = json.load(open(os.path.join(ROOT, "books-library.json")))
    if not os.path.exists(BASELINE):
        json.dump({"days": days, "lib": lib, "planner": planner, "ic": ic, "books": books_lib}, gzip.open(BASELINE, "wt"), ensure_ascii=False)
    base = json.load(gzip.open(BASELINE, "rt"))
    days, lib, planner, ic, books_lib = (copy.deepcopy(base[k]) for k in ("days", "lib", "planner", "ic", "books"))
    keys = load("daily-practice-keys.json")
    print("summer extension days:", extend_year(days, lib, planner, ic, keys))
    remove_spanish(days, keys, lib, planner, ic, books_lib)
    replace_shakespeare(days, lib, books_lib)

    schedule = {"4": {}, "7": {}, "parent": {}}
    by_date = {}          # (grade, date) -> {subject: [(book, item)]}
    all_books = {}
    for key in ["math4", "math7", "ela4", "ela7", "sci4", "sci7", "ss4", "ss7", "art4", "art7", "data"]:
        book, items = collect(key)
        all_books[key] = book
        lib["resources"].update(resources_for(book))
        for it in items:
            g = "parent" if book.subject == "data" else str(book.grade)
            schedule[g].setdefault(it["date"], {}).setdefault(book.subject, []).append(
                {k: it[k] for k in ("kind", "unit", "unit_title", "title") if k in it} | ({"num": it["num"]} if "num" in it else {})
                | {"links": {k: f"{DL}/{stem(book)}-{k}.pdf#page={p[0] + COVER_PAGES}" for k, p in it["pages"].items() if p}}
                | {"pages": {k: list(p) for k, p in it["pages"].items() if p}}
                | ({"reader": [r | {"link": f"{DL}/{stem(book)}-reader.pdf#page={r['pdf'][0]}"} for r in it["reader"]]} if it.get("reader") else {}))
            if g != "parent": by_date.setdefault((g, it["date"]), {}).setdefault(book.subject, []).append((book, it))

    touched = set(); changed_days = 0
    for date in sorted(days):
        if date < START: continue
        for g, d in days[date].items():
            todays = by_date.get((g, date), {})
            if not todays: continue
            wd = dt.date.fromisoformat(date).isoweekday() % 7          # JS getUTCDay: Mon=1 ... Fri=5
            wkey = f"{g}-{d['module']}-{d['week']}"
            mapping = lib["weeks"][wkey]
            segs = split_tasks(d["tasks"]); subjects = list(d["subjects"])
            if wd == 5:
                entries = [(s, b, it) for s in ["math", "ela", "science", "social", "art"] for b, it in todays.get(s, []) if it["kind"] in ("check", "test")]
                if entries and "review" in mapping:
                    segs = [x for x in segs if not x.startswith("Friday:")] + [friday_task(entries)]
                    rv = mapping["review"]
                    for s, b, it in entries:
                        r = reading(b, "workbook", it, 5, f"{LABEL[s]}: {it['title']}")
                        if r: rv.setdefault("readings", []).append(r)
                        t = reading(b, "teacher", it, 5, f"{LABEL[s]}: {it['title']} answer key")
                        if t: rv.setdefault("teacher_readings", []).append(t)
                        for k in ("workbook",):
                            if rid(b, k) not in rv.setdefault("resources", []): rv["resources"].append(rid(b, k))
                        if rid(b, "teacher") not in rv.setdefault("teacher_resources", []): rv["teacher_resources"].append(rid(b, "teacher"))
                    rv.setdefault("daily", {})[date] = "Weekly checks: " + ", ".join(f"{LABEL[s]} {it['title'].split(':')[0]}" for s, b, it in entries)
                    touched.add(wkey)
            else:
                for s in ["math", "ela", "science", "social", "art"]:
                    lessons = [(b, it) for b, it in todays.get(s, []) if it["kind"] == "lesson"]
                    if not lessons: continue
                    b, it = lessons[0]
                    if s not in subjects:
                        if s in ("science", "social", "math", "ela"): continue          # core rotation stays as planned
                        pos = max([subjects.index(x) + 1 for x in ("math", "ela", "science", "social") if x in subjects] or [0])
                        subjects.insert(pos, s)
                    # weekly mapping: textbook readings replace the old selections (art keeps its elective pages alongside)
                    m = mapping.setdefault(s, {"resources": [], "teacher_resources": [], "readings": [], "teacher_readings": []})
                    if not m.get("textbook"):
                        if s != "art" or "display_name" not in m or m.get("category") != "Elective":
                            m["readings"], m["teacher_readings"] = [], []
                        m["textbook"] = stem(b)
                        if s == "art" and not m.get("display_name"): m.update(display_name="Art", category="Arts")
                    for k in ("textbook", "workbook"):
                        if rid(b, k) not in m.setdefault("resources", []): m["resources"].insert(0 if k == "textbook" else 1, rid(b, k))
                    if rid(b, "teacher") not in m.setdefault("teacher_resources", []): m["teacher_resources"].insert(0, rid(b, "teacher"))
                    if any(li.get("reader") for _, li in lessons) and rid(b, "reader") not in m["resources"]: m["resources"].insert(1, rid(b, "reader"))
                    m["primary"] = rid(b, "textbook")
                    for _, li in lessons:            # usually one lesson; two when a pacing.json anchor doubles up
                        for k, label in (("textbook", "Textbook"), ("workbook", "Workbook practice")):
                            r = reading(b, k, li, wd, f"{label} · Lesson {li['num']}: {li['title']}")
                            if r: m["readings"].append(r)
                            if k == "textbook":
                                for rr in li.get("reader") or []:
                                    m["readings"].append({"resource_id": rid(b, "reader"), "section": f"Reader · {rr['label']}",
                                                          "printed": rr["printed"], "pdf": rr["pdf"], "weekdays": [wd]})
                        t = reading(b, "teacher", li, wd, f"Teacher Edition · Lesson {li['num']} plan and answer key")
                        if t: m["teacher_readings"].append(t)
                    m.setdefault("daily", {})[date] = " + ".join(f"Lesson {li['num']}: {li['title']}" for _, li in lessons)
                    m["mode"] = "VenLearn textbook" + (" + elective pages" if s == "art" and m.get("category") == "Elective" else "")
                    m["reading_instruction"] = ("Read the textbook lesson together, then complete the matching workbook pages. "
                                                "Exact printed and PDF pages are listed for each day; the Teacher Edition pages are under Parent preparation.")
                    m.pop("gap_note", None)
                    units = sorted({(x[1]["unit"], x[1]["unit_title"]) for dd in range(5) for x in by_date.get((g, (dt.date.fromisoformat(date) - dt.timedelta(wd - 1 - dd)).isoformat()), {}).get(s, [])})
                    if units and s != "art": m["topic"] = f"Unit {units[0][0]}: {units[0][1]}"
                    elif units and m.get("category") != "Elective": m["topic"] = f"Unit {units[0][0]}: {units[0][1]}"
                    seg = lesson_task(s, b, it) + "".join(" Also " + lesson_task(s, b, li)[len(PREFIX[s]) + 1:] for _, li in lessons[1:])
                    old = next((i for i, x in enumerate(segs) if x.startswith(PREFIX[s])), None)
                    if s == "art" and old is not None and mapping.get("art", {}).get("category") == "Elective":
                        segs[old] = segs[old] + " Art textbook: " + seg[len(PREFIX[s]) + 1:]
                    elif old is not None: segs[old] = seg
                    else:
                        at = next((i for i, x in enumerate(segs) if x.split(":")[0] + ":" in ("Art:", "Life:", "CS:", "Skills:")), len(segs))
                        segs.insert(at, seg)
                    touched.add(wkey)
            new_tasks = " ".join(segs)
            if new_tasks != d["tasks"] or subjects != d["subjects"]:
                d["tasks"], d["subjects"] = new_tasks, subjects; changed_days += 1

    # one copy of each reading per weekday (re-runs and multi-week units never duplicate)
    for wkey in touched:
        for s in lib["weeks"][wkey].values():
            for k in ("readings", "teacher_readings"):
                seen, keep = set(), []
                for r in s.get(k, []):
                    sig = json.dumps(r, sort_keys=True)
                    if sig not in seen: seen.add(sig); keep.append(r)
                s[k] = keep

    # planner keeps a copy of every day's tasks and subjects
    for p in planner["plans"]:
        for w in p["weeks"]:
            start = dt.date.fromisoformat(w["start"])
            for i in range(5):
                dd = (start + dt.timedelta(i)).isoformat(); rec = days.get(dd, {}).get(str(p["grade"]))
                if rec and dd >= START:
                    w["days"][i] = rec["tasks"]
                    if "subjects_by_day" in w: w["subjects_by_day"][i] = rec["subjects"]

    # weekly pattern and subject list
    lib["rotation"]["weekly_pattern"] = {
        "Monday": ["Math", "ELA", "Science", "Art", "Current elective"], "Tuesday": ["Math", "ELA", "Social Studies", "Current elective"],
        "Wednesday": ["Math", "ELA", "Science", "Art", "Current elective"], "Thursday": ["Math", "ELA", "Social Studies", "Current elective"],
        "Friday": ["Weekly checks and unit tests from the workbooks", "Projects / field trips / catch-up"]}
    for s in ic["subjects"]:
        if s["id"] in ("math", "ela"): s["days"] = "Monday–Thursday"
        if s["id"] == "art": s["days"] = "Monday / Wednesday"
    ic.setdefault("notes", []).append("VenLearn textbooks, workbooks, and teacher editions are the primary materials for Math, ELA, Science, Social Studies, and Art; earlier selections remain as supporting resources.") if not any("VenLearn textbooks" in n for n in ic.get("notes", [])) else None

    # Books library: every book (Art has its own subject)
    books_lib["subjects"]["data"] = "Data Science & Psychometrics (parent)"
    books_lib["items"] = [b for b in books_lib["items"] if not ("lightbulblanguages" in (b.get("url") or "")) and not (b.get("provider") == "VenLearn" and b.get("kind") in ("Textbook", "Teacher guide"))]
    lesson_weeks = {}
    for (g, date), subs in by_date.items():
        for s, lst in subs.items(): lesson_weeks.setdefault((g, s), set()).add(dt.date.fromisoformat(date).isocalendar()[:2])
    new_items = []
    for key, book in all_books.items():
        g = 0 if book.subject == "data" else book.grade
        weeks = len(lesson_weeks.get((str(g), book.subject), set())) or len({it["date"] for it in [] }) or (33 if book.subject == "data" else 0)
        for kind in book.kinds:
            r = resources_for(book)[rid(book, kind)]
            new_items.append({"grade": g, "subject": book.subject, "title": r["title"], "url": r["url"], "provider": "VenLearn", "kind": r["kind"],
                              "access": r["access"], "teacher": kind == "teacher", "weeks": weeks, "note": r["note"]})
        if rid(book, "reader") in lib["resources"]:
            r = lib["resources"][rid(book, "reader")]
            new_items.append({"grade": g, "subject": "ela", "title": r["title"], "url": r["url"], "provider": "VenLearn", "kind": "Textbook",
                              "access": "Included", "teacher": False, "weeks": weeks, "note": r["note"]})
    books_lib["items"] = new_items + books_lib["items"]

    print("family break days removed:", family_breaks(days, lib, planner, ic, keys))
    days, lib, planner, ic, keys, books_lib = (rebrand(x) for x in (days, lib, planner, ic, keys, books_lib))
    save("daily-packets.json", days); save("planner-resources.json", lib); save("planner-data.json", planner); save("integrated-curriculum.json", ic); save("daily-practice-keys.json", keys)
    json.dump(books_lib, open(os.path.join(ROOT, "books-library.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({"generated": "2026-10-27", "cover_pages": COVER_PAGES, "grades": schedule}, open(os.path.join(ROOT, "textbook-schedule.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    n = {g: sum(len(v) for v in schedule[g].values()) for g in schedule}
    print(f"days updated: {changed_days}; weeks touched: {len(touched)}; scheduled items: {n}")


if __name__ == "__main__":
    main()
