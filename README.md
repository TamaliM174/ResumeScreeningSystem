# 📄 Resume Screening using Machine Learning

## 📌 Project Overview

This project is an end-to-end **Resume Screening System** that automatically classifies resumes into different job categories using **Natural Language Processing (NLP)** and **Machine Learning**.

The system preprocesses resume text, converts it into numerical features using **TF-IDF Vectorization**, and predicts the most suitable job category using a trained **Linear Support Vector Machine (Linear SVM)** model.

The application is deployed using **Streamlit**, allowing users to upload a resume and receive an instant prediction.

---

## 🚀 Features

- Upload resume in **PDF** or **TXT** format
- Automatic resume text extraction
- NLP-based text preprocessing
- Resume classification into multiple job categories
- Real-time prediction using a trained ML model
- Interactive Streamlit web application
- End-to-end machine learning pipeline

---

## 📂 Dataset

- **Dataset:** Updated Resume Dataset
- **Number of resumes:** 962
- **Categories:** 25 Job Roles

Some categories include:

- Data Science
- Python Developer
- Java Developer
- HR
- Testing
- DevOps Engineer
- Hadoop
- Blockchain
- Sales
- Mechanical Engineer
- ETL Developer
- Web Designing
- Civil Engineer
- Database
- SAP Developer
- Network Security Engineer
- Operations Manager
- and more...

---

## 🛠 Technologies Used

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Scikit-learn
- NLTK
- Joblib
- Streamlit
- PyPDF2

---

## 📖 Machine Learning Workflow

### 1. Data Loading

- Load resume dataset
- Inspect dataset
- Handle duplicate records

### 2. Text Preprocessing

- Lowercase conversion
- URL removal
- Email removal
- Number removal
- Punctuation removal
- Tokenization
- Stopword removal
- Lemmatization
- Text reconstruction

### 3. Label Encoding

Convert resume categories into numerical labels.

### 4. Train-Test Split

Split dataset into training and testing sets.

### 5. TF-IDF Vectorization

Transform resume text into numerical feature vectors.

### 6. Model Training

The following machine learning models were trained and compared:

- Logistic Regression
- Multinomial Naive Bayes
- Linear SVM
- Random Forest
- Decision Tree

### 7. Model Comparison

All models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score

### 8. Hyperparameter Tuning

GridSearchCV was applied to the best-performing model.

### 9. Final Model

**Linear SVM** was selected as the final model for deployment.

---

## 📊 Model Performance

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 44.12% |
| Multinomial Naive Bayes | 32.35% |
| Linear SVM | **88.24%** |
| Random Forest | **88.24%** |
| Decision Tree | 61.76% |

Linear SVM was selected because it is well-suited for high-dimensional sparse text data and provided strong overall performance for resume classification.

---

## 📁 Project Structure

```
Resume-Screening/
│
├── app.py
├── ResumeScreening.ipynb
├── requirements.txt
├── README.md
├── resume_screening_model.pkl
├── tfidf_vectorizer.pkl
├── label_encoder.pkl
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

1. Upload Resume (PDF/TXT)
2. Resume Text Extraction
3. Text Cleaning
4. TF-IDF Transformation
5. Linear SVM Prediction
6. Display Predicted Job Category

---

## 🎯 Future Improvements

- Resume ranking based on job descriptions
- Skill extraction and matching
- BERT-based resume classification
- Candidate recommendation system
- Multi-language resume support
- ATS compatibility scoring

---

## 📌 Skills Demonstrated

- Natural Language Processing (NLP)
- Text Preprocessing
- Feature Engineering
- TF-IDF Vectorization
- Machine Learning Classification
- Model Evaluation
- Hyperparameter Tuning
- Streamlit Deployment
- Git & GitHub

---

## 👩‍💻 Author

**Tamali Mahapatra**

Machine Learning | Data Science | NLP