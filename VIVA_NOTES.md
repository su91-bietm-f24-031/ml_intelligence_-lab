# Viva Preparation Notes

## 1. One-minute project story
The case bank contains 44 cases: 28 classification and 16 regression, including 10 Electrical Engineering cases. Every one of the six algorithms is the rule-engine expert answer for at least two cases.
Stage 1: user picks task type + algorithm → rule engine compares the choice with the case profile → Right/Wrong + table + expert answer.
Stage 2: simulator trains a model with a hidden problem → user diagnoses, picks fix and metric → metrics computed from the confusion matrix / errors.

## 2. Algorithms (be ready to say principle, strength, weakness)
| Algorithm | Idea | Best when | Fails when |
|---|---|---|---|
| Linear/Logistic Regression | weighted sum of features | linear, explainable, fast | non-linear data |
| Naive Bayes | Bayes theorem + independent features | text, tiny data, fast retrain | correlated features, regression |
| Decision Tree | if-then splits (entropy/gain) | rules, categorical, explain | noisy/small data (overfits) |
| Random Forest | many trees on bootstrap samples, vote | big, noisy, non-linear, imbalance | need explanation, strict speed |
| KNN | vote of k nearest points | low-dim local clusters, instant retrain | large data speed, high dimension, unscaled |
| SVM | max-margin boundary + kernel | small/medium, wide data | very large data, explanation |

## 3. Key rules (core/checker.py) and reasons
* NB + regression → Fail (outputs classes only).  * Linear + nonlinear → Fail (high bias).
* RF/SVM + high interpretability → Fail (black box).  * KNN + strict speed + large → Fail (compares with all records).
* KNN with ≥50 features → Fail (curse of dimensionality).  * DT with <10 records/feature → Fail (memorises).
* Kernel SVM + large nonlinear → Fail (about O(n²) training).  * KNN/NB/DT with minority <20% → Review.
Change-a-rule-live tip: edit one threshold (e.g. `d >= 50` in `a_dim`) and show a verdict change.

## 4. Problems and evidence
* Underfitting: train and test both low, small gap. Fix: more complexity/features, less regularisation.
* Overfitting: train ≈ 1.0, test much lower (big gap). Fix: prune, regularise, CV, more data.
* Imbalance: accuracy high, recall low (FN large). Fix: class weights, resampling, use recall/F1.
* Unscaled: KNN/SVM weak because one large-unit feature dominates distance. Fix: StandardScaler in a Pipeline.
* Leakage: results too good (feature copies the answer). Fix: remove it; split first, fit preprocessing on train only.

## 5. Formulas
Accuracy=(TP+TN)/(TP+TN+FP+FN); Precision=TP/(TP+FP); Recall=TP/(TP+FN); F1=2PR/(P+R).
MAE=mean|y−ŷ|; RMSE=√mean(y−ŷ)²; R²=1−SSres/SStot. Gap = train − test.
Example: TP=40,TN=45,FP=5,FN=10 → Acc 0.85, Prec 0.889, Rec 0.80, F1 0.842.

## 6. Important code to explain
* `build_pipeline` (algorithms.py): ColumnTransformer(impute → scale/one-hot) inside Pipeline = no leakage, because fit() only sees training data.
* `train_test_split(..., stratify=y, random_state=42)` = reproducible, class-preserving split.
* `ranking/verdict` (checker.py): sum of Pass=2/Review=1/Fail=0; tie → SIMPLICITY_ORDER.
* `inject` (diagnosis.py): each problem is created by a specific training setup (stump on weak features, tiny noisy training set, 4% minority, big-unit column, leaked column).
* Random Forest is one of the six selectable algorithms. In `algorithms.py`, its scikit-learn classifier/regressor uses an ensemble of trees; the Stage-1 card explains bootstrap aggregation, random feature subsets and voting/averaging.

## 7. Likely questions
* Why not choose the highest training accuracy? → memorisation; only test/CV shows generalisation.
* Why scale for KNN/SVM but not trees? → distance/margin depend on units; trees split on one feature at a time.
* Why does Random Forest use bootstrap samples? → each tree is trained on a sample drawn with replacement, so trees see different training subsets and their combined vote/average reduces variance.
* Why stratified split? → keeps class ratio in train and test.
* Are the datasets real? → synthetic with fixed seeds, built to match each profile (say so honestly).
