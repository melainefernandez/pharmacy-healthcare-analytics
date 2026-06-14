# 💊 Florida Pharmacy Healthcare Analytics

An end-to-end data science project analyzing pharmacy operations across assisted living facilities in **Tampa, Orlando, and Miami, Florida**. Built with Python, SQL, pandas, and Streamlit.

> **Background:** This project was inspired by 4 years of real-world pharmacy experience working with EHR systems, insurance claims, and patient medication workflows at Novopharm.

---

## 📁 Project Structure

```
pharmacy-healthcare-analytics/
│
├── data/                        # Simulated datasets (CSV)
│   ├── facilities.csv           # 18 assisted living facilities
│   ├── doctors.csv              # 40 physicians across FL
│   ├── doctor_facility.csv      # Doctor ↔ Facility assignments
│   ├── patients.csv             # 300 patients
│   ├── patient_doctor.csv       # Patient ↔ Doctor relationships
│   ├── medications.csv          # 20 common medications
│   ├── prescriptions.csv        # 1,000 prescription records
│   └── insurance_claims.csv     # 815 insurance claims
│
├── sql/
│   ├── schema.sql               # Database schema with relationships
│   └── queries.sql              # 8 analytical SQL queries
│
├── notebooks/
│   ├── 01_EDA.ipynb             # Exploratory Data Analysis
│   ├── 02_adherence.ipynb       # Medication Adherence Analysis
│   └── 03_claims.ipynb          # Insurance Claims Analysis
│
├── app/
│   └── app.py                   # Streamlit interactive dashboard
│
├── requirements.txt
└── README.md
```

---

## 🗄️ Database Schema

The schema models real-world pharmacy relationships:

```
Facilities  ←──(1:M)──  Patients  ──(M:M)──  Doctors
                │                                │
                └──────── Prescriptions ─────────┘
                                │
                         Insurance Claims
```

**Key relationships:**
- A **patient** belongs to exactly **one facility**
- A **patient** has exactly **one PCP** but can be seen by **multiple doctors**
- A **doctor** can visit **multiple facilities**
- A **facility** can have **multiple doctors and patients**

---

## 📊 Analytical Questions Answered

| # | Question |
|---|----------|
| 1 | Which facilities have the highest patient load and occupancy? |
| 2 | Which doctors cover the most facilities across Florida? |
| 3 | What is the medication adherence rate by facility and city? |
| 4 | What are the most common insurance claim rejection reasons? |
| 5 | Which insurance providers have the best approval rates? |
| 6 | What are the top prescribed medications? |
| 7 | How are diagnoses distributed across the patient population? |
| 8 | How do Tampa, Orlando, and Miami compare on key metrics? |

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/melainefernandez/pharmacy-healthcare-analytics.git
cd pharmacy-healthcare-analytics
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Jupyter notebooks
```bash
jupyter notebook notebooks/
```

### 4. Launch the Streamlit dashboard
```bash
streamlit run app/app.py
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `Python` | Core programming language |
| `pandas` | Data manipulation and analysis |
| `NumPy` | Numerical computations |
| `Matplotlib` | Data visualization |
| `SQLite / SQL` | Database schema and analytical queries |
| `Streamlit` | Interactive dashboard |
| `Jupyter` | Exploratory analysis notebooks |

---

## 📋 Requirements

```
pandas
numpy
matplotlib
streamlit
jupyter
```

---

## 🔑 Key Findings

- **300 patients** across **18 facilities** in Tampa, Orlando, and Miami
- **1,000 prescriptions** with detailed adherence tracking
- **815 insurance claims** with rejection reason analysis
- Most common diagnosis: **Hypertension**
- Most prescribed medication: **Metformin**

---

*See my other projects: [Housing Price Intelligence](https://github.com/melainefernandez/housing-price-intelligence)*
