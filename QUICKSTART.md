# Quick Start Guide

## Running Your First Report

### 1. Activate Virtual Environment

```bash
cd /home/sven/projects/robin_report
source venv/bin/activate
```

### 2. Run the Report

```bash
python main.py 2024-01-01 2024-01-31
```

### 3. Example Output

You'll see:
- A summary of the report configuration
- An ASCII table with KPI values for all periods
- Comprehensive logs showing the execution flow

```
================================================================================
KPI REPORT SUMMARY
================================================================================
Report Date: 2026-01-09 15:00:59
Number of KPIs: 2

KPIs included:
  1. Sessions: Total number of user sessions
  2. Transactions: Total number of transactions processed

Periods:
  - period: [2024-01-01, 2024-01-31]
  - period_before: [2023-12-01, 2023-12-31]
  - period_last_month: [2023-12-01, 2023-12-31]
  - period_last_year: [2023-01-01, 2023-01-31]
  - year_to_date: [2024-01-01, 2024-01-31]
  - last_year_to_date: [2023-01-01, 2023-01-31]
================================================================================

+--------------+----------------------------+----------------------------+...
| KPI Name     |                     Period |              Period Before |...
|              |   [2024-01-01, 2024-01-31] |   [2023-12-01, 2023-12-31] |...
+==============+============================+============================+...
| Sessions     |                         61 |                         34 |...
+--------------+----------------------------+----------------------------+...
| Transactions |                        743 |                        233 |...
+--------------+----------------------------+----------------------------+...
```

## Next Steps

### Add Your Own KPI

1. **Create a new KPI class** in `src/kpis/` (see `EXAMPLE_NEW_KPI.py` for templates)
2. **Add to configuration** in `config/kpi_config.py`
3. **Test it** by running the program

### Enable Debug Logging

Edit `main.py` line 108:
```python
setup_logging('DEBUG')  # Change from 'INFO' to 'DEBUG'
```

### Integrate with Real APIs

Replace the dummy implementations in your KPI classes with actual API calls:

```python
import requests

def get_value(self, begin_date: datetime, end_date: datetime) -> int:
    response = requests.get(
        "https://api.example.com/data",
        params={
            'start': begin_date.strftime('%Y-%m-%d'),
            'end': end_date.strftime('%Y-%m-%d')
        }
    )
    return response.json()['value']
```

### Schedule Daily Reports

Use cron (Linux/Mac) or Task Scheduler (Windows) to run daily:

```bash
# Run at 9 AM daily with yesterday's date
0 9 * * * cd /home/sven/projects/robin_report && source venv/bin/activate && python main.py $(date -d yesterday +\%Y-\%m-\%d) $(date -d yesterday +\%Y-\%m-\%d)
```

### Implement Email Sending

1. Edit `config/email_config.py` with your SMTP settings
2. Uncomment and complete the implementation in `src/email_sender.py`
3. Integrate into `main.py`

## Common Commands

```bash
# Activate virtual environment
source venv/bin/activate

# Run report for January 2024
python main.py 2024-01-01 2024-01-31

# Run report for last week
python main.py 2024-12-25 2024-12-31

# Show help
python main.py

# Deactivate virtual environment when done
deactivate
```

## Troubleshooting

### Problem: Module not found errors
**Solution**: Make sure virtual environment is activated
```bash
source venv/bin/activate
```

### Problem: Invalid date format error
**Solution**: Use YYYY-MM-DD format
```bash
python main.py 2024-01-01 2024-01-31  # Correct
python main.py 01/01/2024 01/31/2024  # Wrong
```

### Problem: Want more detailed logs
**Solution**: Change log level to DEBUG in `main.py`

## File Overview

- **`main.py`** - Entry point, argument parsing, orchestration
- **`config/kpi_config.py`** - Define all your KPIs here
- **`src/periods.py`** - Calculates all time periods
- **`src/kpi_base.py`** - Base class all KPIs inherit from
- **`src/report_generator.py`** - Generates the ASCII table
- **`src/kpis/dummy_kpis.py`** - Example KPI implementations

## Support

For questions or issues, refer to:
- `README.md` - Full documentation
- `EXAMPLE_NEW_KPI.py` - Template for creating new KPIs
- Code comments - All code is well-documented
