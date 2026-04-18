"""
CareerPredictor — loads trained artifacts and serves predictions.
Preprocessing mirrors train_model.py exactly (fit on train, transform on input).
"""

import os
import joblib
import numpy as np
import scipy.sparse
import pandas as pd

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models")

CAT_COLS    = ["Education Level", "Specialization", "Certifications"]
SKILLS_COL  = "Skills"
NUMERIC_COL = "CGPA/Percentage"


class CareerPredictor:

    def __init__(self):
        self.rf            = joblib.load(os.path.join(MODEL_DIR, "rf_model.pkl"))
        self.tfidf         = joblib.load(os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl"))
        self.scaler        = joblib.load(os.path.join(MODEL_DIR, "scaler.pkl"))
        self.label_enc     = joblib.load(os.path.join(MODEL_DIR, "label_encoder.pkl"))
        self.ohe           = joblib.load(os.path.join(MODEL_DIR, "ohe_encoder.pkl"))
        self.meta          = joblib.load(os.path.join(MODEL_DIR, "feature_metadata.pkl"))
        self.career_labels = self.meta["career_labels"]
        print("Model loaded successfully")

    # ── Public API ────────────────────────────────────────────────────────────

    def predict(self, input_dict: dict) -> dict:
        """
        input_dict keys: Education Level, Specialization, Skills,
                         Certifications, CGPA/Percentage
        Returns:
            top_careers        – list of 3 career names
            confidence_scores  – list of 3 percentages (float, 0-100)
            all_predictions    – {career: percentage} for all 25
            skill_gap          – {career: [missing skills]} for top 3
        """
        row = self._preprocess(input_dict)
        probs = self.rf.predict_proba(row)[0]

        # Map label index → career name
        all_preds = {
            self.label_enc.inverse_transform([i])[0]: round(float(probs[i]) * 100, 2)
            for i in range(len(probs))
        }

        sorted_careers = sorted(all_preds, key=all_preds.get, reverse=True)
        top3           = sorted_careers[:3]
        top3_scores    = [all_preds[c] for c in top3]

        # Skill gap for each top-3 career
        user_skills = self._extract_skill_tokens(input_dict.get(SKILLS_COL, ""))
        skill_gap   = {c: self.get_skill_gap(user_skills, c) for c in top3}

        return {
            "top_careers":       top3,
            "confidence_scores": top3_scores,
            "all_predictions":   all_preds,
            "skill_gap":         skill_gap,
        }

    def get_skill_gap(self, user_skills, career_name: str) -> list:
        """
        user_skills – list of lowercase skill tokens OR a comma-separated string
        Returns list of skills required for career_name that the user is missing.
        """
        if isinstance(user_skills, str):
            user_skills = self._extract_skill_tokens(user_skills)

        user_set  = set(s.lower().strip() for s in user_skills)
        required  = self.meta["skills_per_career"].get(career_name, [])
        missing   = [s for s in required if s.lower() not in user_set]
        return missing

    def predict_from_skills_list(self, skills_list: list) -> dict:
        """
        Accepts a plain list of skill strings (e.g. from resume parser).
        Uses sensible defaults for unknown fields and returns same dict as predict().
        """
        input_dict = {
            "Education Level": "bachelor's",
            "Specialization":  "computer science",
            "Skills":          ", ".join(skills_list),
            "Certifications":  "no certification",
            "CGPA/Percentage": 70,
        }
        return self.predict(input_dict)

    def get_all_careers(self) -> list:
        return list(self.career_labels)

    def convert_gpa_to_percentage(self, gpa_value, scale: float = 4.0) -> float:
        """
        If value <= 4.0 → treat as GPA, convert to percentage.
        If value >  4.0 → already a percentage, return as-is.
        """
        try:
            val = float(gpa_value)
        except (TypeError, ValueError):
            return 70.0
        if val <= 4.0:
            return round((val / scale) * 100, 2)
        return round(val, 2)

    # ── Internal helpers ──────────────────────────────────────────────────────

    def _preprocess(self, input_dict: dict) -> scipy.sparse.csr_matrix:
        """
        Mirrors train_model.py preprocessing exactly:
          1. Lowercase all text fields
          2. TF-IDF on Skills
          3. OHE on [Education Level, Specialization, Certifications]
          4. StandardScaler on CGPA
          5. hstack → single feature row
        """
        # ── Clean & lowercase (mirrors fillna + lower in train_model.py) ──
        edu   = str(input_dict.get("Education Level", "")).strip().lower()
        spec  = str(input_dict.get("Specialization",  "")).strip().lower()
        skills = str(input_dict.get(SKILLS_COL,       "")).strip().lower()
        certs = str(input_dict.get("Certifications",  "")).strip().lower()
        cgpa  = self.convert_gpa_to_percentage(input_dict.get(NUMERIC_COL, 70))

        # ── TF-IDF on skills string ───────────────────────────────────────
        X_tfidf = self.tfidf.transform([skills])

        # ── OHE on categorical columns ────────────────────────────────────
        cat_df  = pd.DataFrame([[edu, spec, certs]], columns=CAT_COLS)
        X_cat   = self.ohe.transform(cat_df)

        # ── Scale CGPA — pass DataFrame to match scaler's fitted feature names ──
        X_num   = self.scaler.transform(pd.DataFrame([[cgpa]], columns=[NUMERIC_COL]))

        # ── Stack ────────────────────────────────────────────────────────
        return scipy.sparse.hstack([
            X_tfidf,
            X_cat,
            scipy.sparse.csr_matrix(X_num),
        ])

    @staticmethod
    def _extract_skill_tokens(skills_str: str) -> list:
        """
        Splits a comma-separated skill string into individual token strings.
        Handles both 'Python, Machine Learning' and 'python machine learning'.
        """
        if not skills_str:
            return []
        # Split on comma first; fall back to space-splitting each token
        tokens = []
        for part in skills_str.split(","):
            part = part.strip().lower()
            if part:
                tokens.append(part)
        return tokens
