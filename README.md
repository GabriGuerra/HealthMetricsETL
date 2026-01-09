# Health Metrics ETL

![Python](https://img.shields.io/badge/Python-black)
![ETL](https://img.shields.io/badge/Data-ETL-darkgray)
![Health](https://img.shields.io/badge/Domain-Health-gray)
![Status](https://img.shields.io/badge/Status-Active-lightgray)
![License](https://img.shields.io/badge/License-MIT-black)

ETL pipeline designed to transform Apple Health export files into structured, analytics-ready datasets.

## Tech Stack
- Python
- Pandas
- PyArrow / Parquet

## How to run
```bash
git clone https://github.com/GabriGuerra/health-metrics-etl.git
cd health-metrics-etl
pip install -r requirements.txt
python run_etl.py
