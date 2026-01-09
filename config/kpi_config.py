"""
KPI Configuration File

This file contains the dehydrated state of all KPIs.
Each KPI definition includes:
- name: The display name of the KPI
- description: What the KPI measures
- type: The class type to instantiate

To add a new KPI:
1. Create a new KPI class inheriting from KPIBase
2. Add its definition to the KPI_DEFINITIONS list below
"""
from src.kpis.dummy_kpis import DummySessions, DummyTransactions

# List of all KPI definitions
# Each definition is a dictionary with the KPI's metadata and class type
KPI_DEFINITIONS = [
    {
        'name': 'Sessions',
        'description': 'Total number of user sessions',
        'type': DummySessions
    },
    {
        'name': 'Transactions',
        'description': 'Total number of transactions processed',
        'type': DummyTransactions
    },
]

# You can add more KPI definitions here as the project grows
# Example:
# {
#     'name': 'Revenue',
#     'description': 'Total revenue generated',
#     'type': RevenueKPI
# },
