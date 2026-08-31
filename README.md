# Customer Shopping Behavior Analysis

Beginner-friendly end-to-end Data Analyst project using Python, SQL and Power BI.

## Workflow
Raw CSV → Python/Pandas cleaning → SQL business analysis → Power BI dashboard

## Included
- `data/customer_shopping_behavior.csv` - sample raw dataset
- `python/analysis.py` - Python cleaning, EDA and feature engineering
- `sql/customer_shopping_behavior.sql` - 10 SQL business questions
- `requirements.txt` - Python dependencies
- `dashboard/` - place your Power BI `.pbix` file here after building the dashboard

## Run
```bash
python -m pip install -r requirements.txt
cd python
python analysis.py
```

The script creates `data/cleaned_customer_shopping_behavior.csv`.

## SQL
Create the MySQL database, import the cleaned CSV into a table named `shopping_behavior`, then run the SQL file.

## Important
This package is a clean learning implementation inspired by the structure and workflow of public GitHub customer-shopping analytics projects. It is not a copy of any author's proprietary files or Power BI binary.
