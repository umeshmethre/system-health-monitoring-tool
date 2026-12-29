
# System Health Monitoring & Diagnostics Tool

A Python-based system monitoring application that tracks CPU, RAM and disk usage, generates resource alerts, stores historical readings and provides a visual dashboard and REST API.

## Features

- Real-time CPU, RAM and disk usage monitoring.
- Automatic resource health alerts.
- Normal, Warning and Critical status classification.
- SQLite database for storing monitoring history.
- Interactive Streamlit dashboard.
- Automatic dashboard refresh every 5 seconds.
- Historical resource usage charts.
- FastAPI REST API for accessing monitoring data.
- Automated tests using Pytest.

## Technologies Used

- Python
- Psutil
- SQLite
- Streamlit
- FastAPI
- Pandas
- Pytest

## Project Structure

```text
System_Health_Monitor/
│
├── app/
│   ├── __init__.py
│   ├── monitor.py
│   ├── alerts.py
│   ├── database.py
│   └── main.py
│
├── dashboard/
│   ├── __init__.py
│   └── dashboard.py
│
├── tests/
│   ├── test_alerts.py
│   └── test_monitor.py
│
├── api.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project:

```bash
cd System_Health_Monitor
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

### Run the system monitor

```bash
python -m app.main
```

### Run the Streamlit dashboard

```bash
python -m streamlit run dashboard/dashboard.py
```

### Run the FastAPI server

```bash
python -m uvicorn api:app --reload
```

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API home |
| `/health` | API health status |
| `/history` | Monitoring history |
| `/docs` | Interactive API documentation |

## Run Tests

```bash
python -m pytest tests -v
```

## Test Results

Current automated test suite: 9 tests passed.

## Author

Umesh Methre
