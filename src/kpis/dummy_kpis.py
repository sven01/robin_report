"""
Dummy KPI implementations for testing the framework.
"""
import logging
import random
from datetime import datetime
from src.kpi_base import KPIBase

logger = logging.getLogger(__name__)


class DummySessions(KPIBase):
    """
    Dummy KPI that returns random session counts.
    Used for testing the reporting framework.
    """
    
    def __init__(self, name: str, description: str):
        """Initialize the dummy sessions KPI."""
        super().__init__(name, description)
        logger.info(f"DummySessions KPI created: {name}")
    
    def get_value(self, begin_date: datetime, end_date: datetime) -> int:
        """
        Get a random session count between 1 and 100.
        
        Args:
            begin_date: Start date of the period
            end_date: End date of the period
            
        Returns:
            Random integer between 1 and 100
        """
        value = random.randint(1, 100)
        logger.debug(f"DummySessions.get_value({begin_date.date()}, {end_date.date()}) = {value}")
        return value


class DummyTransactions(KPIBase):
    """
    Dummy KPI that returns random transaction counts.
    Used for testing the reporting framework.
    """
    
    def __init__(self, name: str, description: str):
        """Initialize the dummy transactions KPI."""
        super().__init__(name, description)
        logger.info(f"DummyTransactions KPI created: {name}")
    
    def get_value(self, begin_date: datetime, end_date: datetime) -> int:
        """
        Get a random transaction count between 100 and 1000.
        
        Args:
            begin_date: Start date of the period
            end_date: End date of the period
            
        Returns:
            Random integer between 100 and 1000
        """
        value = random.randint(100, 1000)
        logger.debug(f"DummyTransactions.get_value({begin_date.date()}, {end_date.date()}) = {value}")
        return value
