window.FIGURE_DATA = {
  "n_eligible": 88,
  "n_appraised": 88,
  "n_ml": 80,
  "n_supervised": 77,
  "mmat": {
    "Outcome data completeness": {
      "yes": 54,
      "cannot_tell": 33,
      "no": 1
    },
    "Appropriateness of measurements": {
      "yes": 81,
      "cannot_tell": 7,
      "no": 0
    },
    "Intervention as intended and sampling strategy": {
      "yes": 79,
      "cannot_tell": 6,
      "no": 3
    },
    "Sample representativeness": {
      "yes": 35,
      "cannot_tell": 41,
      "no": 12
    },
    "Confounding control and analysis": {
      "yes": 24,
      "cannot_tell": 37,
      "no": 27
    }
  },
  "challenges": [
    {
      "label": "Poor generalization in small samples",
      "n": 20,
      "pct": 22.7
    },
    {
      "label": "Class imbalance and sampling biases",
      "n": 9,
      "pct": 10.2
    },
    {
      "label": "Classification uncertainty and low predictive robustness",
      "n": 3,
      "pct": 3.4
    },
    {
      "label": "Limited interpretability of black-box models",
      "n": 3,
      "pct": 3.4
    },
    {
      "label": "Multicollinearity in multimodal data",
      "n": 1,
      "pct": 1.1
    }
  ],
  "families": {
    "CNN / Deep Learning": {
      "non_ensemble": 46,
      "ensemble": 10
    },
    "Traditional ML": {
      "non_ensemble": 17,
      "ensemble": 5
    },
    "Computer Vision pipelines": {
      "non_ensemble": 1,
      "ensemble": 1
    }
  },
  "metrics": [
    {
      "label": "ACC",
      "n": 71,
      "pct": 92
    },
    {
      "label": "F1-score",
      "n": 38,
      "pct": 49
    },
    {
      "label": "Precision",
      "n": 40,
      "pct": 52
    },
    {
      "label": "Recall",
      "n": 53,
      "pct": 69
    },
    {
      "label": "AUC",
      "n": 35,
      "pct": 45
    }
  ],
  "datasets": {
    "Own clinical data": 33,
    "Clinical eye-tracking": 17,
    "Kaggle ASD collections": 21,
    "FERAC": 2,
    "CAFE": 1,
    "DREAM": 1,
    "Robot therapy data": 3,
    "Web videos (SSBD and YouTube)": 1,
    "Own non-ASD training data": 1,
    "FER-2013": 1,
    "Public FER datasets (CK+, FER-2013, RAF-DB, MMI)": 1,
    "Public eye-tracking datasets": 5,
    "Multimodal Autism Dataset (public)": 1
  },
  "inputs": {
    "Facial descriptor extraction": {
      "n": 48,
      "pct": 54.5
    },
    "End-to-end learning (CNN)": {
      "n": 36,
      "pct": 40.9
    },
    "Physiological signal derivation": {
      "n": 3,
      "pct": 3.4
    },
    "Capture format definition": {
      "n": 1,
      "pct": 1.1
    }
  },
  "years": [
    "2018",
    "2019",
    "2020",
    "2021",
    "2022",
    "2023",
    "2024",
    "2025",
    "2026"
  ],
  "temporal": {
    "CNN / Deep Learning": [
      0,
      2,
      2,
      2,
      5,
      8,
      13,
      15,
      9
    ],
    "Traditional ML": [
      0,
      0,
      6,
      1,
      2,
      2,
      2,
      3,
      6
    ],
    "Computer Vision pipelines": [
      1,
      1,
      0,
      0,
      0,
      0,
      0,
      0,
      0
    ],
    "Other designs (clinical / conceptual)": [
      0,
      2,
      1,
      3,
      0,
      0,
      0,
      2,
      0
    ]
  },
  "domains": {
    "D1": 21,
    "D3": 8,
    "D2": 15,
    "D4": 44
  },
  "primary_evidence": 36,
  "translational": 51,
  "metrics_numeric": 80,
  "challenge_any": 29
};
