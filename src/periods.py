"""
Period Calculator - Calculates all time periods for KPI reporting.
"""
import logging
from datetime import datetime, timedelta
from typing import Tuple, Dict
from dateutil.relativedelta import relativedelta

logger = logging.getLogger(__name__)


class PeriodCalculator:
    """
    Calculates various time periods based on a given date range.
    
    Periods calculated:
    - period: The main period (begin_date to end_date)
    - period_before: Previous period of same length
    - period_last_month: Same period in the previous month
    - period_last_year: Same period in the previous year
    - year_to_date: From Jan 1 of current year to end_date
    - last_year_to_date: From Jan 1 of previous year to same day last year
    """
    
    def __init__(self, begin_date: datetime, end_date: datetime):
        """
        Initialize the period calculator.
        
        Args:
            begin_date: Start date of the main period
            end_date: End date of the main period
        """
        self.begin_date = begin_date
        self.end_date = end_date
        self.period_length = (end_date - begin_date).days
        
        logger.info(f"PeriodCalculator initialized with period: {begin_date.date()} to {end_date.date()} ({self.period_length} days)")
    
    def get_period(self) -> Tuple[datetime, datetime]:
        """Get the main period."""
        return (self.begin_date, self.end_date)
    
    def get_period_before(self) -> Tuple[datetime, datetime]:
        """
        Get the period immediately before the main period.
        Same length as the main period.
        """
        end_before = self.begin_date - timedelta(days=1)
        begin_before = end_before - timedelta(days=self.period_length)
        logger.debug(f"Period before: {begin_before.date()} to {end_before.date()}")
        return (begin_before, end_before)
    
    def get_period_last_month(self) -> Tuple[datetime, datetime]:
        """
        Get the same period in the previous month.
        """
        begin_last_month = self.begin_date - relativedelta(months=1)
        end_last_month = self.end_date - relativedelta(months=1)
        logger.debug(f"Period last month: {begin_last_month.date()} to {end_last_month.date()}")
        return (begin_last_month, end_last_month)
    
    def get_period_last_year(self) -> Tuple[datetime, datetime]:
        """
        Get the same period in the previous year.
        """
        begin_last_year = self.begin_date - relativedelta(years=1)
        end_last_year = self.end_date - relativedelta(years=1)
        logger.debug(f"Period last year: {begin_last_year.date()} to {end_last_year.date()}")
        return (begin_last_year, end_last_year)
    
    def get_year_to_date(self) -> Tuple[datetime, datetime]:
        """
        Get year-to-date period: from Jan 1 of current year to end_date.
        """
        begin_ytd = datetime(self.end_date.year, 1, 1)
        end_ytd = self.end_date
        logger.debug(f"Year to date: {begin_ytd.date()} to {end_ytd.date()}")
        return (begin_ytd, end_ytd)
    
    def get_last_year_to_date(self) -> Tuple[datetime, datetime]:
        """
        Get last year-to-date period: from Jan 1 of previous year 
        to the same day/month as end_date but in the previous year.
        """
        begin_lytd = datetime(self.end_date.year - 1, 1, 1)
        end_lytd = self.end_date - relativedelta(years=1)
        logger.debug(f"Last year to date: {begin_lytd.date()} to {end_lytd.date()}")
        return (begin_lytd, end_lytd)
    
    def get_all_periods(self) -> Dict[str, Tuple[datetime, datetime]]:
        """
        Get all periods as a dictionary.
        
        Returns:
            Dictionary with period names as keys and date tuples as values.
        """
        periods = {
            'period': self.get_period(),
            'period_before': self.get_period_before(),
            'period_last_month': self.get_period_last_month(),
            'period_last_year': self.get_period_last_year(),
            'year_to_date': self.get_year_to_date(),
            'last_year_to_date': self.get_last_year_to_date()
        }
        logger.info(f"Calculated {len(periods)} periods")
        return periods
    
    @staticmethod
    def format_period(begin: datetime, end: datetime) -> str:
        """
        Format a period as a string.
        
        Args:
            begin: Start date
            end: End date
            
        Returns:
            Formatted string: [YYYY-MM-DD, YYYY-MM-DD]
        """
        return f"[{begin.date()}, {end.date()}]"
