# MPLADS Fund Intelligence

Analysis and ML-powered forecasting of MP Local Area Development Scheme (MPLADS) fund utilization across India.

## Features
- Scraped 252,003 works records from eSAKSHI portal (17th & 18th Lok Sabha)
- DistilBERT work category classifier (98% accuracy, 8 categories)
- XGBoost fund utilization predictor (R²: 0.41)
- SMOTE for class imbalance handling
- Interactive dashboard

## Tech Stack
Python, PyTorch, DistilBERT, XGBoost, SMOTE, SQLite, Powewr BI

## Data Source
Official eSAKSHI Portal: mplads.mospi.gov.in

## Setup
pip install -r requirements.txt
