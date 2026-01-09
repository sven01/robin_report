# Robin Report - KPI Report Generator

A Python framework for generating KPI reports with configurable periods and metrics.

## Features

- Configure KPIs through Python config files (no database required)
- Calculate multiple time periods automatically (period, period before, last month, last year, YTD, etc.)
- ASCII table output for easy reading
- Extensible KPI class system
- Comprehensive logging (DEBUG, INFO, WARNING, ERROR)
- Dummy KPI implementations for testing
- Ready for API integration and email delivery

## Installation

### Step 1: Create a Virtual Environment

```bash
cd /home/sven/projects/robin_report
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py <begin_date> <end_date>
```

Example:
```bash
python main.py 2024-01-01 2024-01-31
```

The report will display KPI values for the following periods:
- **Period**: The specified date range
- **Period Before**: The previous period of the same length
- **Period Last Month**: The same period in the previous month
- **Period Last Year**: The same period in the previous year
- **Year to Date**: From Jan 1 to the end date
- **Last Year to Date**: From Jan 1 of previous year to the same day last year

## Project Structure

```
robin_report/
├── config/
│   ├── kpi_config.py         # KPI definitions (dehydrated state)
│   └── email_config.py       # Email configuration (future use)
├── src/
│   ├── periods.py            # Period calculation logic
│   ├── kpi_base.py           # Base KPI class
│   ├── report_generator.py  # Report generation and ASCII table
│   ├── email_sender.py       # Email sender (future use)
│   └── kpis/
│       └── dummy_kpis.py     # Dummy KPI implementations for testing
├── main.py                   # Entry point
├── requirements.txt          # Python dependencies
└── README.md
```

## Adding New KPIs

### Step 1: Create a KPI Class

Create a new file in `src/kpis/` or add to an existing file:

```python
from datetime import datetime
from src.kpi_base import KPIBase
import requests  # for API calls

class MyCustomKPI(KPIBase):
    def __init__(self, name: str, description: str):
        super().__init__(name, description)
    
    def get_value(self, begin_date: datetime, end_date: datetime) -> int:
        # Implement your logic here
        # Make API calls, calculations, etc.
        # Example:
        # response = requests.get(f"https://api.example.com/data?start={begin_date}&end={end_date}")
        # return response.json()['value']
        return 42  # placeholder
```

### Step 2: Add to Configuration

Edit `config/kpi_config.py` and add your KPI:

```python
from src.kpis.my_kpis import MyCustomKPI

KPI_DEFINITIONS = [
    # ... existing KPIs ...
    {
        'name': 'My Custom KPI',
        'description': 'Description of what this measures',
        'type': MyCustomKPI
    },
]
```

### Step 3: Test Your KPI

```bash
python main.py 2024-01-01 2024-01-31
```

## Current Test KPIs

The framework includes two dummy KPIs for testing:

1. **Sessions**: Returns random numbers between 1-100
2. **Transactions**: Returns random numbers between 100-1000

## Future Enhancements

- Email delivery to stakeholders (placeholder code in `src/email_sender.py`)
- Integration with logging services (Mezmo or similar)
- Real API integrations for production KPIs
- Scheduling for daily automated reports
- HTML report format option
- Database storage for historical reports

## Logging

The framework includes comprehensive logging at multiple levels:

- **DEBUG**: Detailed information for troubleshooting
- **INFO**: General information about execution flow
- **WARNING**: Warning messages
- **ERROR**: Error messages with details

To enable DEBUG logging, edit `main.py` and change:
```python
setup_logging('INFO')  # Change to 'DEBUG'
```

## Troubleshooting

### Virtual Environment Issues

If you encounter "externally-managed-environment" errors, make sure you've activated the virtual environment:
```bash
source venv/bin/activate
```

### Date Format Errors

Dates must be in YYYY-MM-DD format. Example: `2024-01-31`

### Import Errors

Make sure you're running from the project root directory and the virtual environment is activated.
