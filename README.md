# Swimming Analytics Project

This project is a starter scaffold for building a swimming analytics tool using Python and SQL.
It shows how to ingest data from APIs, store it in a database, analyze swimmer performance, predict improvement, and rate swims.

## What you will learn

- Python project structure and how to organize code
- How to use REST APIs in Python with `requests`
- How to define a SQL schema and store data in SQLite
- How to analyze time-series swim performance with `pandas`
- How to build a simple improvement prediction model with `scikit-learn`

## Project layout

- `src/api_clients.py` - API client functions for SwimCloud and USASwimming
- `src/db.py` - SQLite database creation and queries
- `src/analysis.py` - performance analysis and prediction logic
- `src/main.py` - example workflow to load data, store it, and analyze it
- `requirements.txt` - Python dependencies

## Setup

1. Open a terminal in `Swimming Analytics Project`
2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install required packages:

```powershell
python -m pip install -r requirements.txt
```

4. Run the example script:

```powershell
python -m src.main
```

## Next steps

- Replace placeholder API endpoints in `src/api_clients.py` with real SwimCloud and USASwimming API URLs
- Add authentication keys or tokens if required
- Extend the database schema with more swimmer metadata, training sessions, or workout logs
- Improve prediction with more features: age, event type, training volume, rest days
- Build a UI or dashboard using Streamlit, Flask, or a Jupyter notebook
