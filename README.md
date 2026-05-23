# SLTC Media Unit — Top Board Evaluation System

Local evaluation software for the SLTC Media Unit 2025/26 Top Board selection process.

## What it does

- 2 evaluation rounds:
  - Round 1 — Current Top Board (60% weight)
  - Round 2 — Past Top Board Members (40% weight)
- Multiple panellists can score the same candidate; the app averages all scores per round
- Final score = `Round 1 × 0.60 + Round 2 × 0.40`
- Shows qualifying tiers based on built-in cutoffs
- Bilingual UI — English / Sinhala
- All scores saved automatically to `scores.json`

## Files

```
sltc_app/
├── app.py            ← Tkinter desktop GUI
├── streamlit_app.py  ← optional Streamlit web interface
├── data.py           ← candidates, round definitions, UI text
├── storage.py        ← score persistence logic
├── requirements.txt  ← Streamlit dependencies
└── scores.json       ← created automatically when scores are saved
```

## Requirements

- Python 3.8 or newer
- Tkinter (built-in on Windows and macOS)
- `streamlit` and `pandas` only needed for `streamlit_app.py`

Install the web-app dependencies with:

```cmd
python -m pip install -r requirements.txt
```

## Run the desktop app

```cmd
python app.py
```

## Run the Streamlit app

```cmd
streamlit run streamlit_app.py
```

## Core workflow

1. Open the app.
2. Choose Round 1 or Round 2.
3. Select a candidate.
4. Enter the panellist name and scores for each criterion.
5. Save the scores.
6. Open Final Results to review rankings and tier qualification.

## Important behavior

- Saving a score with the same panellist name, candidate, and round overwrites the previous entry.
- `scores.json` is plain JSON and can be backed up or restored manually.
- Delete saved scores from the scoring screen using the ✕ button.

## Notes

- This project now supports only two rounds.
- The Streamlit app is an optional review interface.
- `requirements.txt` includes `streamlit` and `pandas` for the web app.

## Editing candidates

To change the candidate list, edit `data.py` and update the `CANDIDATES` array. Keep `id` values unique.

---

**SLTC MEDIA UNIT  •  Sri Lanka Technology Campus  •  2025/26**
