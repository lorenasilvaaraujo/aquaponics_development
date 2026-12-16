# Site index pages

Scripts that write three pages of the site from their sources:

| Page | Script | Source |
|---|---|---|
| `content/claims.md` (Claims by topic) | `build_claims.py` | `data/claims_by_paper.md` (the claims extracted from the original paper notes, listed by paper), plus the numbered "Key findings" of every other paper note |
| `content/research-needs.md` (Next research needs) | `build_research_needs.py` | The "Next research needs, Stated by the authors" part of each Zotero note (Desktop `Zotero Notes`) whose paper has a note on the site. Readings of my own ("My reading") are left out. It also adds that section to converted site notes that lack it. |
| `content/model-parameters.md` (Model parameters) | `build_model_parameters.py` | Sheet `Parameter_Sources` of `S1_Aquaponics_NPV_Model.xlsx` (Papers_model/Submission_BSE). The Notes column is left out. |

Run all three:

```
python scripts/site-pages/build_all.py
```

Needs Python with `openpyxl`. Paths are set in `paths.py`; override them with the environment variables `SITE_CONTENT`, `ZOTERO_NOTES` and `S1_XLSX`.

Other files:

- `topics.py`: keyword rules that put a claim or research need under a topic (first match wins).
- `overrides.py`: claims placed by hand where the keywords get it wrong. Research needs placed by hand are in `build_research_needs.py` (`RO`).
- `names.py`: link labels ("Author et al. year") read from each note's Authors line.
- `zotero_notes.py`: reads the Zotero notes and matches each to a site note: by DOI first, then `data/zotero_site_map.json`, then title.
- `data/zotero_site_map.json`: Zotero note file → site cite key, and the list of notes made by the Zotero converter.
