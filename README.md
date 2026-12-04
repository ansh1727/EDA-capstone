# Indian E-Commerce Transaction Analysis (EDA Capstone)

## Project Overview

This project performs Exploratory Data Analysis (EDA) on an Indian e-commerce transaction dataset containing approximately 2 million records across 30 columns, covering January 2022 to December 2024.

The objective is to identify business insights related to product returns, delivery performance, payment preferences, regional revenue, product categories, customer behaviour and sales trends.

The project uses Python and its data analysis libraries to clean, analyse and visualise transaction data.

## Business Objectives

The analysis focuses on eight major areas:

1. **Return Analysis**
   - Analyse return rates across product categories and states.
   - Identify common return reasons.
   - Examine the relationship between seller ratings and returns.
   - Analyse the time taken for customers to return products.

2. **Delivery Analysis**
   - Compare delivery duration across states and categories.
   - Compare same-state and inter-state deliveries.
   - Examine monsoon-related delivery variations.
   - Analyse delivery duration against customer ratings.

3. **Payment Analysis**
   - Identify popular payment methods.
   - Compare payment preferences across states, segments and devices.
   - Analyse return rates by payment mode.
   - Estimate potential savings from shifting COD transactions to UPI.

4. **Regional Analysis**
   - Identify top revenue-generating states.
   - Compare average transaction value and customer counts.
   - Analyse state-wise return rates.
   - Identify potential regional growth opportunities.

5. **Product Category Analysis**
   - Rank categories by revenue.
   - Compare category-wise return rates and ratings.
   - Examine shipping costs and monthly category trends.

6. **Customer Segmentation**
   - Analyse customer segments and spending patterns.
   - Calculate repeat-customer rate.
   - Compare loyalty members and non-members.
   - Examine device preferences.

7. **Time-Series Analysis**
   - Analyse monthly and yearly revenue trends.
   - Calculate year-on-year revenue growth.
   - Identify seasonal and weekday transaction patterns.
   - Examine monthly return-rate trends.

8. **Outlier Analysis**
   - Investigate unusually high product prices.
   - Identify long delivery durations and session times.
   - Examine zero GST and negative shipping costs.
   - Apply the IQR method to numerical variables.

## Data Cleaning

The raw dataset contains data quality issues such as:

- Missing values
- Duplicate records
- Inconsistent categorical values
- Invalid numerical values
- Incorrect date formats
- Invalid delivery dates
- Out-of-range ratings and discounts
- Suspicious outliers

A separate Python script, `data_cleaning.py`, performs the cleaning process.

The final cleaned dataset retains the original 30 business columns. Temporary analysis and diagnostic columns are not included in the final cleaned CSV.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Jupyter Notebook
- Git and GitHub

## Project Structure

```text
Indian-Ecommerce-EDA/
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

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Aryan2531/EDA-capstone
```

### 2. Navigate to the project directory

```bash
cd Ecommerce_EDA_Capstone
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Add the dataset

Place the original dataset in:

```text
data/raw/
```

The raw dataset is not included in this repository because of its large size.

### 5. Run the data cleaning script

```bash
python scripts/data_cleaning.py
```

Update the input and output file paths in the script according to your local folder structure.

### 6. Run the EDA notebook

Open the following file in Jupyter Notebook:

```text
notebooks/capstone-eda-analysis.ipynb
```

Update the cleaned dataset path in the notebook and execute the cells sequentially.

## Key Analytical Considerations

- Revenue is calculated using the assignment formula: `final_price × quantity × 1.18`. The GST treatment of `final_price` should be verified.
- True on-time delivery cannot be determined without a promised delivery date.
- Actual profit margins cannot be calculated because cost of goods sold (COGS) is unavailable.
- Historical customer spending is used as a customer value proxy, not predictive lifetime value.
- Statistical association does not establish causation.

## Project Outcomes

The project aims to provide data-driven insights into:

- Reducing product returns
- Improving delivery operations
- Understanding payment preferences
- Identifying high-performing regions and categories
- Improving customer retention
- Understanding revenue and seasonal trends

## Author

Aryan Yadav

CDAC – PGCP-DBDA

**Project:** Indian E-Commerce Transaction Analysis

---

*This project was developed as an EDA capstone to apply Python-based data cleaning, statistical analysis and data visualisation techniques to a large transactional dataset.*