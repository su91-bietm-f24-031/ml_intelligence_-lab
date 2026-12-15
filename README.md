# ML Intelligence Lab – Model Selection & Evaluation Simulator
Superior University Lahore · Artificial Intelligence · Assignment-2 (Fall 2026)

An interactive Streamlit simulator that trains students to (1) choose the right ML algorithm for a practical case,
(2) diagnose a failing model (underfitting, overfitting, class imbalance, unscaled features, data leakage), (3) choose the fix and the metric.
All models are really trained with scikit-learn; all metrics are calculated from the shown predictions.

## Project structure
```
app.py                  entry point (routing, theme)
core/cases.py           44 case profiles (including 10 Electrical Engineering cases) + reproducible dataset generator
core/algorithms.py      6 algorithm info cards + leakage-free Pipelines
core/checker.py         transparent rule engine (12 aspects, Pass/Review/Fail)
core/benchmark.py       training, testing, CV, timing, generalisation gap
core/diagnosis.py       5 injected problems, fix bank, retraining after fix
core/metrics.py         accuracy/precision/recall/F1, MAE/RMSE/R2 from formulas
core/scoring.py, viz.py scoring and Plotly charts
views/                  one file per page (8 pages aligned to the assignment)
tests/test_core.py      sample test cases
VIVA_NOTES.md           viva preparation
```
## Run locally
```bash
python -m venv venv && venv\Scripts\activate      # Windows  (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
streamlit run app.py
python tests/test_core.py                          # optional: run tests
```
## Deploy (free, public link)
1. Create a GitHub account and a **new public repository** (e.g. `ml-intelligence-lab`).
2. Upload all files keeping the folder structure (or: `git init && git add . && git commit -m "ML Lab" && git branch -M main && git remote add origin <repo-url> && git push -u origin main`).
3. Go to https://share.streamlit.io, sign in with GitHub, click **Create app**, choose the repository, branch `main`, main file `app.py`, then **Deploy**.
4. Copy the `*.streamlit.app` link into your PPT/report. First load may take ~1 minute (installing requirements).

## How the rules work (short)
Each of 12 aspects (task, size, dimensionality, feature types, relationship, local structure, interpretability, prediction speed, training speed, noise/overlap,
imbalance, feature independence) returns Pass (2) / Review (1) / Fail (0) for each algorithm. Best = highest total; ties → simpler model (Occam).
A choice is *Right* if it is the best, or has no Fail and is within 1 point of the best. Validation scores are shown only as supporting evidence.

## Assignment coverage
* Scenario 1: 44 case studies (28 classification / 16 regression), including 10 Electrical Engineering cases; searchable profiles, visual panels and navigation.
* Scenario 2: six algorithm cards, task-type choice, transparent multi-aspect Pass/Fail checking table, verdict and expert answer.
* Scenario 3: five injected diagnosis problems, train/test results, confusion matrices or regression errors, calculated metrics, explanations, fixes and re-training comparison.
* Scenario 4 / rubric: score tracking, references, hand-calculation practice, three detailed case analyses and automatic metric verification.

## Honest notes
* Datasets are synthetic (fixed seeds) but generated to match each profile; large cases are simulated with a ≤3000-row sample (stated in the app).
* "Linear Regression" for classification cases is used in its logistic form; Naive Bayes is blocked for regression.
* Stage-2 problems are deliberately staged; the training results are real.
* **AI-use statement:** ChatGPT (OpenAI) was used as an AI coding assistant for drafting, debugging and explaining parts of the simulator. Edit this disclosure if your own tool usage differs. You must read `VIVA_NOTES.md` and be able to explain every rule.
* Assignment also needs: demo video (2–3 min) and PPT (6–10 slides) – not part of this code.
* "Identical case banks/rules get zero": change case names/stories/rule thresholds in `core/cases.py` and `core/checker.py` to make it yours.
