import json, sys
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "question-bank.json"))
errs = []
topics = {t["id"] for t in d["topics"]}
ids = set()
for q in d["questions"]:
    i = q.get("id")
    if not i or i in ids: errs.append(f"bad/duplicate id {i}")
    ids.add(i)
    if q.get("topicId") not in topics: errs.append(f"{i}: unknown topic")
    if not q.get("prompt") or not q.get("explanation"): errs.append(f"{i}: missing text")
    o = q.get("options", [])
    if len(o) < 2 or len(set(o)) != len(o): errs.append(f"{i}: bad options")
    c = q.get("correctOptionIndex")
    if not isinstance(c, int) or not 0 <= c < len(o): errs.append(f"{i}: bad correct index")
    s = q.get("sourceUrl")
    if s and not s.startswith("https://"): errs.append(f"{i}: source must be https")
if errs:
    print("\n".join(errs)); sys.exit(1)
print(f"OK: {len(d['questions'])} questions")
