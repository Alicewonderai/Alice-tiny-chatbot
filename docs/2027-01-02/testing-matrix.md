# Testing matrix

| Area | Example case | Expected behavior |
| --- | --- | --- |
| Input validation | Blank turn text | Reject with `ValueError` |
| Roles | Unknown role | Reject unsupported role |
| Transcript | Multiple turns | Preserve order |
| Fallback | Unknown intent | Ask for clarification without guessing |

Run the suite with `python -m unittest discover -s tests -v`. This is a checklist, not a claim that tests were executed during this batch.