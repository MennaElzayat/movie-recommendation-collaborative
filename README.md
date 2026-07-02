# Movie Recommendation Engine

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python Version](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Category](https://img.shields.io/badge/Category-Recommendation%20Systems-brightgreen.svg)]()

This repository contains the complete implementation and artifacts for the **Movie Recommendation Engine** project. 

## 📖 Overview
A collaborative filtering recommendation engine using Singular Value Decomposition (SVD) on movie rating matrices.

---

## 🔍 Problem Statement & Objectives
* **Problem Statement:** With thousands of items available on streaming platforms, users suffer from choice overload, leading to lower engagement.
* **Objective:** Build a rating predictor and movie recommendation engine based on user history correlation.

---

## 🛠 Tech Stack & Methodology
* **Dataset Used:** MovieLens Latest Small Dataset (100k ratings).
* **Primary Technologies:** Python, Surprise library, SVD, Collaborative Filtering, Pandas.
* **Key Methods:** Matrix factorization (SVD), User-Item correlation collaborative filtering, Mean Absolute Error (MAE) cross-validation, top-K selection.

---

## 📈 Results Summary
SVD model achieved an RMSE of 0.873 on user ratings, mapping user tastes accurately to suggest relevant items.

---

## 📂 Repository Structure
```text
movie-recommendation-collaborative/
├── data/                  # Raw and preprocessed dataset folders (gitignored)
├── docs/                  # Project documentations and specifications
├── images/                # Visualization charts, dashboards, and schematics
├── models/                # Trained serialization model files (.pkl, .h5, etc.)
├── notebooks/             # Step-by-step Jupyter development notebooks
│   └── movie-recommendation-collaborative_development.ipynb
├── src/                   # Production-ready Python source code scripts
│   └── src/recommend.py
├── .gitignore             # Standard Python ignore file
├── LICENSE                # MIT Open-source license
├── README.md              # Detailed repository handbook
└── requirements.txt       # Environment dependencies list
```

---

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mennaelzayat/movie-recommendation-collaborative.git
   cd movie-recommendation-collaborative
   ```

2. **Set up virtual environment & install requirements:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Run the model training or dashboard:**
   ```bash
   python src/recommend.py
   ```

---

## 🎓 Author & Contact
* **Name:** Menna Elzayat
* **Graduation:** June 2026 (IT Graduate, Tanta University)
* **LinkedIn:** [menna-elzayat](https://linkedin.com/in/menna-elzayat-686916272)
* **GitHub:** [mennaelzayat](https://github.com/mennaelzayat)
