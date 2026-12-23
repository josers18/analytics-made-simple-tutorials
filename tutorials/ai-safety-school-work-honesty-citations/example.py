# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Using AI honestly at school and work: authorship and citations (https://analyticsmadesimple.com/tutorials/ai-safety-school-work-honesty-citations/)
# License: MIT

# Citation gate. Grain: one dict per source in the file you will submit.
# You are the author. A 404 is a delete, not a rewrite.

sources = [
    {"n": 1, "title": "Primer design review (toy KEEP)",
     "doi": "10.0000/ex-keep-1", "opened": "yes",
     "title_matches": "yes", "claim_in_pdf": "yes", "status": "KEEP"},
    {"n": 2, "title": "Novel PCR kinetics in undergrads (toy 404)",
     "doi": "10.0000/ex-404-2", "opened": "404",
     "title_matches": "n/a", "claim_in_pdf": "n/a", "status": "DELETE"},
    {"n": 3, "title": "High-fidelity polymerases for lab courses (toy WRONG PAPER)",
     "doi": "10.0000/ex-wrong-3", "opened": "yes",
     "title_matches": "no (soil fungi)", "claim_in_pdf": "no", "status": "DELETE"},
    {"n": 4, "title": "Campus PCR protocol, methods note (toy KEEP)",
     "doi": "10.0000/ex-keep-4", "opened": "yes",
     "title_matches": "yes", "claim_in_pdf": "yes", "status": "KEEP"},
]

print(f"{'n':<3} {'status':<8} {'opened':<8} {'match':<18} doi")
for s in sources:
    print(f"{s['n']:<3} {s['status']:<8} {s['opened']:<8} {s['title_matches']:<18} {s['doi']}")

deletes = [s for s in sources if s["status"] != "KEEP"]
print("Do not submit until deletes == 0. Count:", len(deletes))

# Markdown you can paste under the assignment (fill the brackets).
disclosure = """
## AI use
- Tool and surface: [ChatGPT web / Claude / Copilot / none]
- Date: [YYYY-MM-DD]
- What I asked: [outline / search terms / grammar / none]
- What I wrote myself: [analysis, citations, final prose]
- Citations in this file: [N]. Each DOI opened. Deletes: 0.
- Policy I followed: [syllabus line / manager Slack / journal AI note]
"""
print(disclosure)
