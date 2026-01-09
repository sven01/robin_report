"""
Base KPI class - Abstract base class for all KPI implementations.
"""
import logging
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any

logger = logging.getLogger(__name__)


class KPIBase(ABC):
    """
    Abstract base class for all KPI implementations.
    
    All KPI classes must inherit from this class and implement the get_value method.
    """
    
    def __init__(self, name: str, description: str):
        """
        Initialize the KPI.
        
        Args:
            name: Name of the KPI
            description: Description of what this KPI measures
        """
        self.name = name
        self.description = description
        logger.debug(f"Initialized KPI: {name}")
    
    @abstractmethod
    def get_value(self, begin_date: datetime, end_date: datetime) -> Any:
        """
        Retrieve or calculate the KPI value for the given period.
        
        This method must be implemented by all concrete KPI classes.
        It should handle API calls, calculations, or any other logic
        needed to obtain the KPI value.
        
        Args:
            begin_date: Start date of the period
            end_date: End date of the period
            
        Returns:
            The KPI value (can be int, float, str, etc.)
        """
        pass
    
    def __str__(self) -> str:
        """String representation of the KPI."""
        return f"{self.name}: {self.description}"
    
    def __repr__(self) -> str:
        """Debug representation of the KPI."""
        return f"<{self.__class__.__name__}(name='{self.name}')>"
