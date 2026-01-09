"""
Report Generator - Generates ASCII table reports for KPIs.
"""
import logging
from datetime import datetime
from typing import List, Dict, Tuple
from tabulate import tabulate
from src.kpi_base import KPIBase
from src.periods import PeriodCalculator

logger = logging.getLogger(__name__)


class ReportGenerator:
    """
    Generates KPI reports in ASCII table format.
    """
    
    def __init__(self, kpis: List[KPIBase], period_calculator: PeriodCalculator):
        """
        Initialize the report generator.
        
        Args:
            kpis: List of KPI instances to include in the report
            period_calculator: PeriodCalculator instance for date ranges
        """
        self.kpis = kpis
        self.period_calculator = period_calculator
        logger.info(f"ReportGenerator initialized with {len(kpis)} KPIs")
    
    def generate_report(self) -> str:
        """
        Generate the complete KPI report.
        
        Returns:
            ASCII table as a string
        """
        logger.info("Starting report generation")
        
        # Get all periods
        periods = self.period_calculator.get_all_periods()
        
        # Build the header row
        headers = [
            'KPI Name',
            f"Period\n{self._format_period(periods['period'])}",
            f"Period Before\n{self._format_period(periods['period_before'])}",
            f"Period Last Month\n{self._format_period(periods['period_last_month'])}",
            f"Period Last Year\n{self._format_period(periods['period_last_year'])}",
            f"Year to Date\n{self._format_period(periods['year_to_date'])}",
            f"Last Year to Date\n{self._format_period(periods['last_year_to_date'])}"
        ]
        
        # Build the data rows
        table_data = []
        for kpi in self.kpis:
            logger.info(f"Collecting data for KPI: {kpi.name}")
            row = [kpi.name]
            
            # Get value for each period
            for period_name in ['period', 'period_before', 'period_last_month', 
                               'period_last_year', 'year_to_date', 'last_year_to_date']:
                begin, end = periods[period_name]
                try:
                    value = kpi.get_value(begin, end)
                    row.append(value)
                    logger.debug(f"{kpi.name} - {period_name}: {value}")
                except Exception as e:
                    logger.error(f"Error getting value for {kpi.name} ({period_name}): {e}")
                    row.append("ERROR")
            
            table_data.append(row)
        
        # Generate the ASCII table
        report = tabulate(table_data, headers=headers, tablefmt='grid')
        logger.info("Report generation completed")
        
        return report
    
    def _format_period(self, period: Tuple[datetime, datetime]) -> str:
        """
        Format a period tuple as a string.
        
        Args:
            period: Tuple of (begin_date, end_date)
            
        Returns:
            Formatted string
        """
        begin, end = period
        return f"[{begin.date()}, {end.date()}]"
    
    def generate_summary(self) -> str:
        """
        Generate a text summary of the report configuration.
        
        Returns:
            Summary string
        """
        summary_lines = [
            "=" * 80,
            "KPI REPORT SUMMARY",
            "=" * 80,
            f"Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Number of KPIs: {len(self.kpis)}",
            "",
            "KPIs included:",
        ]
        
        for i, kpi in enumerate(self.kpis, 1):
            summary_lines.append(f"  {i}. {kpi.name}: {kpi.description}")
        
        summary_lines.append("")
        summary_lines.append("Periods:")
        periods = self.period_calculator.get_all_periods()
        for period_name, (begin, end) in periods.items():
            summary_lines.append(f"  - {period_name}: [{begin.date()}, {end.date()}]")
        
        summary_lines.append("=" * 80)
        summary_lines.append("")
        
        return "\n".join(summary_lines)
