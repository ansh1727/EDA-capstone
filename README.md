# 🇮🇳 Indian E-Commerce Transaction Analysis | EDA Capstone

An end-to-end Exploratory Data Analysis (EDA) project focused on analysing approximately **2 million Indian e-commerce transactions** across 30 columns, covering January 2022 to December 2024.

The project uses Python-based data analysis, statistical techniques, and data visualisation to uncover business insights into customer behaviour, product returns, delivery performance, payment preferences, regional revenue, and sales trends.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Business Objectives](#-business-objectives)
- [Data Cleaning](#-data-cleaning)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Key Analytical Considerations](#-key-analytical-considerations)
- [Expected Outcomes](#-expected-outcomes)
- [Author and Credits](#-author-and-credits)

---

## 📊 Project Overview

The objective of this project is to perform comprehensive exploratory data analysis on a large-scale Indian e-commerce transaction dataset.

The analysis explores eight major business dimensions:

1. Product Return Analysis
2. Delivery Performance Analysis
3. Payment Behaviour Analysis
4. Regional Revenue Analysis
5. Product Category Analysis
6. Customer Segmentation
7. Time-Series Analysis
8. Outlier Detection and Analysis

The findings aim to help understand business performance, identify operational challenges, and discover opportunities for improvement through data-driven insights.

---

## 🎯 Business Objectives

### 1. Product Return Analysis

- Calculate return rates across product categories and states.
- Identify the most common reasons for product returns.
- Investigate the relationship between seller ratings and return rates.
- Analyse the time taken by customers to return products.

### 2. Delivery Performance Analysis

- Compare delivery durations across different states and product categories.
- Analyse same-state versus inter-state deliveries.
- Investigate monsoon-related delivery variations.
- Examine the relationship between delivery duration and customer ratings.

### 3. Payment Behaviour Analysis

- Identify the most popular payment methods.
- Compare payment preferences across states, customer segments, and devices.
- Analyse return rates across different payment modes.
- Estimate potential savings from shifting Cash on Delivery (COD) transactions to UPI.

### 4. Regional Revenue Analysis

- Identify the highest revenue-generating states.
- Compare average transaction values and customer counts.
- Examine state-wise product return rates.
- Identify potential regional growth opportunities.

### 5. Product Category Analysis

- Rank product categories based on revenue.
- Compare category-wise return rates and customer ratings.
- Analyse shipping costs across categories.
- Identify monthly sales trends for different product categories.

### 6. Customer Segmentation

- Analyse customer segments and spending behaviour.
- Calculate the repeat-customer rate.
- Compare loyalty members with non-members.
- Examine customer device preferences.

### 7. Time-Series Analysis

- Analyse monthly and yearly revenue trends.
- Calculate year-over-year revenue growth.
- Identify seasonal and weekday transaction patterns.
- Examine monthly product return trends.

### 8. Outlier Detection and Analysis

- Investigate unusually high product prices.
- Identify unusually long delivery durations and session times.
- Examine zero GST values and negative shipping costs.
- Apply the Interquartile Range (IQR) method to numerical variables.

---

## 🧹 Data Cleaning

Data quality is essential for reliable analysis. The raw dataset contains several potential data quality issues.

The separate `data_cleaning.py` script handles:

- Missing value detection and treatment.
- Duplicate record identification and removal.
- Inconsistent categorical values.
- Invalid numerical values.
- Incorrect date formats.
- Invalid delivery dates.
- Out-of-range ratings and discount values.
- Suspicious numerical outliers.

The final cleaned dataset retains the original 30 business columns. Temporary diagnostic and analysis columns are excluded from the final cleaned CSV.

---

## 🛠️ Technologies Used

| Technology       | Purpose                             |
| ---------------- | ----------------------------------- |
| Python           | Core programming language           |
| Pandas           | Data manipulation and analysis      |
| NumPy            | Numerical computations              |
| Matplotlib       | Data visualisation                  |
| Seaborn          | Statistical visualisation           |
| SciPy            | Statistical analysis                |
| Jupyter Notebook | Interactive analysis                |
| Git & GitHub     | Version control and project hosting |

---

## 📁 Project Structure

```text
EDA-capstone/
│
├── README.md
├── .gitignore
├── requirements.txt
│
├── scripts/
│   └── data_cleaning.py
│
├── notebooks/
│   └── capstone-eda-analysis.ipynb
│
├── data/
│   ├── raw/
│   └── processed/
│
└── reports/
    ├── eda_outputs/
    ├── visualizations/
    └── cleaning_report.pdf
```

---

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/ansh1727/EDA-capstone.git
```

### Step 2: Navigate to the Project Directory

```bash
cd EDA-capstone
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Add the Dataset

Place the original dataset inside:

```text
data/raw/
```

**Note:** The raw dataset is not included in this repository due to its large file size.

### Step 5: Execute the Data Cleaning Script

```bash
python scripts/data_cleaning.py
```

Update the input and output file paths in the script according to your local directory structure.

### Step 6: Run the EDA Notebook

Open the following notebook using Jupyter Notebook:

```text
notebooks/capstone-eda-analysis.ipynb
```

Update the cleaned dataset path and execute the notebook cells sequentially.

---

## 📌 Key Analytical Considerations

To ensure accurate interpretation of results, the following limitations and assumptions are considered:

- **Revenue Calculation:** Revenue is calculated using the assignment formula: `final_price × quantity × 1.18`. The GST treatment of `final_price` should be verified.
- **Delivery Performance:** True on-time delivery cannot be determined without a promised delivery date.
- **Profitability:** Actual profit margins cannot be calculated because Cost of Goods Sold (COGS) is unavailable.
- **Customer Lifetime Value:** Historical customer spending is used as a customer value proxy, not predictive lifetime value.
- **Statistical Interpretation:** Statistical association does not necessarily establish causation.

---

## 📈 Expected Project Outcomes

The analysis aims to generate actionable business insights that can help with:

- Understanding and reducing product return rates.
- Identifying delivery bottlenecks.
- Improving payment method adoption.
- Discovering high-performing regions and product categories.
- Understanding customer retention and loyalty.
- Identifying seasonal revenue patterns.
- Supporting data-driven business decisions.

---

## 👨‍💻 Author and Credits

**Repository Maintainer:** Ansh Pathak

**Programme:** CDAC – PGCP-DBDA

**Project:** Indian E-Commerce Transaction Analysis (EDA Capstone)

**Original Project Credit:** Ansh Pathak

**GitHub:** [Ansh Pathak](https://github.com/ansh1727)

---

*This repository maintains and presents an EDA capstone project focused on applying Python-based data cleaning, statistical analysis, and data visualisation techniques to large-scale e-commerce transactional data.*
