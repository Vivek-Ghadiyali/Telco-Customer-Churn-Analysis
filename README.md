# Telecom Customer Churn Analysis

An Exploratory Data Analysis (EDA) project focused on understanding customer churn patterns in the telecommunications industry using Python, data visualization, and an interactive Streamlit dashboard.

## 🚀 Live Dashboard

Explore the interactive Telecom Customer Churn Analysis dashboard:

🔗 **[Open Live Dashboard](https://telecom-customers-churn-analysis-dashboard.streamlit.app/)**


## 📌 Project Overview

Customer churn is a major challenge for telecommunications companies, as losing existing customers can affect business growth and revenue.

This project analyzes telecom customer data to understand customer behavior, identify churn patterns, explore factors associated with customer attrition, and derive meaningful business insights.

The project also includes an interactive dashboard developed using Streamlit and Plotly to explore customer churn patterns and revenue-related insights.

## 🎯 Project Objectives

- Understand customer demographics and service usage.
- Perform data cleaning and preprocessing.
- Analyze customer churn distribution.
- Explore relationships between customer attributes and churn.
- Identify customer segments with higher churn rates.
- Analyze revenue exposure associated with customer churn.
- Develop an interactive dashboard for exploring analytical findings.

## 🛠️ Technologies & Libraries Used

- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical data visualization
- **Plotly** – Interactive visualizations
- **Streamlit** – Interactive dashboard development
- **Jupyter Notebook** – Interactive analysis environment

## 📂 Project Structure

```text
Python EDA project SEM-6/
│
├── .streamlit/
├── .venv/
│
├── Dashboard/
│   └── app.py
│
├── Dataset/
│   └── Customer_Churn.csv
│
├── Documentation/
│   ├── Dashboard Screenshots/
│   │   ├── Churn Drivers.png
│   │   ├── Customer Explorer.png
│   │   ├── Overview.png
│   │   └── Revenue Insights.png
│   │
│   ├── Customer_Churn_Analysis_Report.docx
│   ├── Customer_Churn_Analysis_Report.pdf
│   └── Python_EDA_Project_of_Telecom_Churn_Analysis.pdf
│
├── Notebooks/
│   └── Customer_Churn_Analysis.ipynb
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 📊 Exploratory Data Analysis

The project covers the following analysis areas:

1. **Data Understanding**
   - Dataset information and structure
   - Statistical summary
   - Missing values and duplicate records

2. **Data Cleaning and Preprocessing**
   - Handling blank and missing values
   - Converting `TotalCharges` into numeric format
   - Transforming categorical values for better interpretation

3. **Customer Churn Analysis**
   - Overall churn distribution
   - Churn by gender and senior citizen status
   - Churn by customer tenure
   - Churn by contract type

4. **Service-Based Analysis**
   - Phone and internet services
   - Online security and online backup
   - Device protection and technical support
   - Streaming services

5. **Payment Analysis**
   - Customer payment methods
   - Churn patterns across payment methods and contract types

6. **Business Insights**
   - Revenue impact associated with churn
   - Customer segmentation by tenure and monthly charges
   - Churn patterns across service combinations
   - Revenue exposure across customer segments

## 🔍 Key Findings

The exploratory analysis of 7,043 customer records highlights several patterns:

- The overall customer churn rate is approximately **26.54%**.
- Customers with shorter tenure show higher churn rates.
- Month-to-month contract customers are more likely to churn.
- Senior citizens have a comparatively higher churn rate.
- Customers using Fiber Optic internet demonstrate higher churn.
- Customers without additional services such as Online Security and Tech Support show higher churn.
- Electronic check users demonstrate a higher tendency to churn.
- Customers with low tenure and high monthly charges represent an important high-churn segment.

These findings represent associations observed in the dataset and do not establish causation.

## 📈 Interactive Dashboard

The project includes a Streamlit dashboard developed using Plotly.

The dashboard provides four main sections:

- **Overview** – Customer statistics and overall churn performance.
- **Churn Drivers** – Exploration of factors associated with customer churn.
- **Revenue Insights** – Analysis of monthly charges associated with churn.
- **Customer Explorer** – Interactive customer-level exploration.

Dashboard features include interactive filters, visualizations, customer search, tenure filtering, and CSV download.

**Note:** The dashboard is currently available as source code and has not yet been deployed online. It can be run locally using Streamlit.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Vivek-Ghadiyali/Telco-Customer-Churn-Analysis.git
```

### 2. Navigate to the Project Directory

```bash
cd Telco-Customer-Churn-Analysis
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the `Notebooks` folder and run `Customer_Churn_Analysis.ipynb`.

### 5. Run the Interactive Dashboard

From the project root directory, execute:

```bash
streamlit run Dashboard/app.py
```

The dashboard will open in your default browser.

## 📁 Dataset

The project uses the Telco Customer Churn dataset containing 7,043 customer records and 21 attributes.

The dataset includes customer demographics, account information, subscribed services, billing details, and churn status.

Refer to the project report's References section for dataset attribution and source information.

## 👨‍💻 Author

**Vivek Ghadiyali**

- GitHub: [Vivek-Ghadiyali](https://github.com/Vivek-Ghadiyali)
- LinkedIn: [Vivek Ghadiyali](https://linkedin.com/in/vivek-ghadiyali-1a78b12a8)

---

*This project was developed as part of an academic Data Analysis project.*