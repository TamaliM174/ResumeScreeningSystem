# 📄 Resume Screening using Machine Learning

## 📌 Project Overview

This project is an end-to-end Resume Screening System that automatically classifies resumes into different job categories using Natural Language Processing (NLP) and Machine Learning.

The system preprocesses resume text, converts it into numerical features using TF-IDF Vectorization, and predicts the most suitable job category using a trained machine learning model. Users can upload a resume in PDF or TXT format or paste resume text directly into the application.

Additionally, users can provide a job description. The application compares the processed resume with the processed job description and identifies words present in the job description but missing from the resume as potential missing skills. A downloadable Resume Analysis Report is also generated containing the predicted category and missing skills.

The application is deployed using Streamlit, providing an interactive interface for resume analysis.

---

## 🚀 Features

* Upload Resume in PDF or TXT format
* Paste Resume Text
* Automatic Resume Text Extraction
* NLP-based Text Preprocessing
* Resume Classification into Multiple Job Categories
* Optional Job Description Comparison
* Missing Skills Identification
* Downloadable Resume Analysis Report
* Interactive Streamlit Web Application
* End-to-End Machine Learning Pipeline

---

## 📂 Dataset

**Dataset:** Updated Resume Dataset

**Number of Resumes:** 962

**Categories:** 25 Job Roles

Some categories include:

* Data Science
* Python Developer
* Java Developer
* HR
* Testing
* DevOps Engineer
* Hadoop
* Blockchain
* Sales
* Mechanical Engineer
* ETL Developer
* Web Designing
* Civil Engineer
* Database
* SAP Developer
* Network Security Engineer
* Operations Manager
* and more...

---

## 🛠 Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-learn
* NLTK
* Joblib
* Streamlit
* PyPDF2

---

## 📖 Machine Learning Workflow

### 1. Data Loading

* Load Resume Dataset
* Inspect Dataset
* Handle Duplicate Records

### 2. Text Preprocessing

* Lowercase Conversion
* Remove URLs
* Remove Email Addresses
* Remove Numbers
* Remove Punctuation
* Tokenization
* Stopword Removal
* Lemmatization
* Text Reconstruction

### 3. Label Encoding

Convert resume categories into numerical labels.

### 4. Train-Test Split

Split the dataset into training and testing sets.

### 5. TF-IDF Vectorization

Transform cleaned resume text into numerical feature vectors.

### 6. Model Training

The following machine learning models were trained and compared:

* Logistic Regression
* Multinomial Naive Bayes
* Linear SVM
* Random Forest
* Decision Tree

### 7. Model Comparison

All models were evaluated using:

* Accuracy
* Precision
* Recall
* F1 Score

### 8. Hyperparameter Tuning

GridSearchCV was applied to the best-performing model.

### 9. Final Model

The trained model was saved and integrated into the Streamlit application for resume category prediction.

### 10. Resume Analysis

* Predict Resume Category
* Compare Resume with Job Description
* Identify Missing Skills
* Generate Downloadable Resume Analysis Report

---

## 📊 Model Performance

| Model                   | Accuracy |
| ----------------------- | -------- |
| Logistic Regression     | 44.12%   |
| Multinomial Naive Bayes | 32.35%   |
| Linear SVM              | 88.24%   |
| Random Forest           | 88.24%   |
| Decision Tree           | 61.76%   |

Linear SVM and Random Forest achieved the highest accuracy. The final deployed model is the one saved as `resume_screening_model.pkl`.

---

## 📁 Project Structure

```text
Resume-Screening/
│
├── app.py
├── ResumeScreening.ipynb
├── resume_screening_model.pkl
├── tfidf_vectorizer.pkl
├── label_encoder.pkl
├── requirements.txt
├── README.md
└── UpdatedResumeDataSet.csv
```

---

## ▶️ How to Run

### Clone Repository

```bash
git clone https://github.com/TamaliM174/ResumeScreeningSystem.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit

```bash
streamlit run app.py
```

---

## 📱 Application Workflow

1. Upload Resume (PDF/TXT) or Paste Resume Text
2. Resume Text Extraction
3. Text Cleaning and Preprocessing
4. TF-IDF Transformation
5. Resume Category Prediction
6. (Optional) Compare with Job Description
7. Display Missing Skills
8. Download Resume Analysis Report

---

## 🎯 Future Improvements

* Semantic Skill Matching
* Named Entity Recognition (NER) for Skill Extraction
* Resume Ranking Based on Job Description
* ATS Compatibility Score
* Resume Similarity Score
* Candidate Recommendation System
* BERT-based Resume Classification
* Multi-language Resume Support

---

## 📌 Skills Demonstrated

* Natural Language Processing (NLP)
* Text Preprocessing
* Feature Engineering
* TF-IDF Vectorization
* Machine Learning Classification
* Model Evaluation
* Hyperparameter Tuning
* Streamlit Deployment
* Git & GitHub

---

## 👩‍💻 Author

**Tamali Mahapatra**

**Machine Learning | Data Science | NLP**
