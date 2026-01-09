"""
Example: How to Add a New KPI

This file demonstrates how to create a new KPI class.
Copy this template and modify it for your specific needs.
"""
import logging
from datetime import datetime
from src.kpi_base import KPIBase
# import requests  # Uncomment when you need to make API calls

logger = logging.getLogger(__name__)


class ExampleRevenueKPI(KPIBase):
    """
    Example KPI that retrieves revenue data.
    
    This demonstrates how to:
    - Inherit from KPIBase
    - Implement get_value method
    - Make API calls (commented out)
    - Handle errors
    - Add logging
    """
    
    def __init__(self, name: str, description: str):
        """Initialize the revenue KPI."""
        super().__init__(name, description)
        self.api_base_url = "https://api.example.com"
        self.api_key = "your-api-key-here"  # Better: load from environment variable
        logger.info(f"ExampleRevenueKPI created: {name}")
    
    def get_value(self, begin_date: datetime, end_date: datetime) -> float:
        """
        Get revenue value for the specified period.
        
        Args:
            begin_date: Start date of the period
            end_date: End date of the period
            
        Returns:
            Revenue value as a float
        """
        try:
            logger.debug(f"Fetching revenue for {begin_date.date()} to {end_date.date()}")
            
            # Example API call (uncomment and modify for real use)
            # url = f"{self.api_base_url}/revenue"
            # params = {
            #     'start_date': begin_date.strftime('%Y-%m-%d'),
            #     'end_date': end_date.strftime('%Y-%m-%d'),
            #     'api_key': self.api_key
            # }
            # response = requests.get(url, params=params, timeout=30)
            # response.raise_for_status()
            # data = response.json()
            # revenue = data['total_revenue']
            
            # For now, return a dummy value
            revenue = 12345.67
            
            logger.info(f"Revenue retrieved: ${revenue:.2f}")
            return revenue
            
        except Exception as e:
            logger.error(f"Error fetching revenue: {e}", exc_info=True)
            # You can either:
            # 1. Raise the exception to show ERROR in the report
            # 2. Return a default value like 0
            # 3. Return None or "N/A"
            raise


class ExampleActiveUsersKPI(KPIBase):
    """
    Example KPI that retrieves active user count.
    
    This demonstrates a simpler implementation.
    """
    
    def __init__(self, name: str, description: str):
        """Initialize the active users KPI."""
        super().__init__(name, description)
        logger.info(f"ExampleActiveUsersKPI created: {name}")
    
    def get_value(self, begin_date: datetime, end_date: datetime) -> int:
        """
        Get active users count for the specified period.
        
        Args:
            begin_date: Start date of the period
            end_date: End date of the period
            
        Returns:
            Number of active users
        """
        logger.debug(f"Fetching active users for {begin_date.date()} to {end_date.date()}")
        
        # TODO: Implement actual API call or calculation
        # For now, return a dummy value
        active_users = 1500
        
        logger.info(f"Active users: {active_users}")
        return active_users


# After creating your KPI class, add it to config/kpi_config.py:
#
# from src.kpis.example_kpis import ExampleRevenueKPI, ExampleActiveUsersKPI
#
# KPI_DEFINITIONS = [
#     # ... existing KPIs ...
#     {
#         'name': 'Revenue',
#         'description': 'Total revenue in USD',
#         'type': ExampleRevenueKPI
#     },
#     {
#         'name': 'Active Users',
#         'description': 'Number of active users',
#         'type': ExampleActiveUsersKPI
#     },
# ]
