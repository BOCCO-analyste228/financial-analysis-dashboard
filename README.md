# Financial Analysis Dashboard

A Python project that analyzes sales data to calculate revenue, cost of goods sold and gross margin.

## Objective

Turn raw sales records into key financial indicators, using Python and pandas.

## Project structure

```
financial-analysis-dashboard/
├── data/
│   ├── README.md
│   └── sales_data.csv
├── analyst.py
└── README.md
```

## Data

`data/sales_data.csv` contains sample sales records (illustrative data):

| Column | Description |
|---|---|
| Date | Date of the sale |
| Product | Product sold |
| Quantity | Units sold |
| Unit_Price | Selling price per unit |
| Unit_Cost | Cost per unit |

## Calculations

- **Revenue** = Quantity × Unit_Price
- **Cost of goods sold** = Quantity × Unit_Cost
- **Gross margin** = Revenue − Cost of goods sold

## Results on the sample data

| Indicator | Amount |
|---|---|
| Total revenue | 1,698,500 |
| Total cost of goods sold | 1,395,500 |
| Gross margin | 303,000 |

## How to run

1. Install Python and pandas: `pip install pandas`
2. Run the script: `python analyst.py`

## Tools

Python, pandas, VS Code, GitHub

## Author

BOCCO-analyste228, Accounting, Finance and Data Analytics student.
