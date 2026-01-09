#!/usr/bin/env python3
"""
Robin Report - KPI Report Generator

Main entry point for generating KPI reports.
Usage: python main.py <begin_date> <end_date>
Example: python main.py 2024-01-01 2024-01-31
"""
import sys
import logging
from datetime import datetime
from typing import List

from config.kpi_config import KPI_DEFINITIONS
from src.kpi_base import KPIBase
from src.periods import PeriodCalculator
from src.report_generator import ReportGenerator


def setup_logging(log_level: str = 'INFO') -> None:
    """
    Configure logging for the application.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR)
    """
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Setup console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    
    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    root_logger.addHandler(console_handler)
    
    logging.info("Logging configured")


def parse_date(date_string: str) -> datetime:
    """
    Parse a date string in YYYY-MM-DD format.
    
    Args:
        date_string: Date in YYYY-MM-DD format
        
    Returns:
        datetime object
        
    Raises:
        ValueError: If date format is invalid
    """
    try:
        return datetime.strptime(date_string, '%Y-%m-%d')
    except ValueError as e:
        logging.error(f"Invalid date format: {date_string}. Expected YYYY-MM-DD")
        raise ValueError(f"Invalid date format: {date_string}. Expected YYYY-MM-DD") from e


def load_kpis() -> List[KPIBase]:
    """
    Load and instantiate all KPIs from the configuration.
    
    Returns:
        List of instantiated KPI objects
    """
    kpis = []
    logging.info(f"Loading {len(KPI_DEFINITIONS)} KPI definitions from config")
    
    for kpi_def in KPI_DEFINITIONS:
        try:
            # Extract KPI properties
            name = kpi_def['name']
            description = kpi_def['description']
            kpi_type = kpi_def['type']
            
            # Instantiate the KPI class
            kpi_instance = kpi_type(name=name, description=description)
            kpis.append(kpi_instance)
            logging.info(f"Loaded KPI: {name} (type: {kpi_type.__name__})")
            
        except Exception as e:
            logging.error(f"Failed to load KPI: {kpi_def.get('name', 'Unknown')}: {e}")
            continue
    
    logging.info(f"Successfully loaded {len(kpis)} KPIs")
    return kpis


def main():
    """Main entry point for the report generator."""
    # Setup logging
    setup_logging('INFO')  # Change to 'DEBUG' for more detailed logs
    
    logging.info("=" * 80)
    logging.info("Robin Report - KPI Report Generator")
    logging.info("=" * 80)
    
    # Parse command line arguments
    if len(sys.argv) != 3:
        logging.error("Invalid number of arguments")
        print("\nUsage: python main.py <begin_date> <end_date>")
        print("Example: python main.py 2024-01-01 2024-01-31")
        print("\nDate format: YYYY-MM-DD")
        sys.exit(1)
    
    try:
        begin_date = parse_date(sys.argv[1])
        end_date = parse_date(sys.argv[2])
        
        # Validate date range
        if begin_date > end_date:
            logging.error("Begin date must be before or equal to end date")
            print("\nError: Begin date must be before or equal to end date")
            sys.exit(1)
        
        logging.info(f"Date range: {begin_date.date()} to {end_date.date()}")
        
    except ValueError as e:
        print(f"\nError: {e}")
        sys.exit(1)
    
    # Load KPIs from configuration
    try:
        kpis = load_kpis()
        
        if not kpis:
            logging.error("No KPIs loaded from configuration")
            print("\nError: No KPIs could be loaded. Check your configuration.")
            sys.exit(1)
            
    except Exception as e:
        logging.error(f"Failed to load KPIs: {e}")
        print(f"\nError loading KPIs: {e}")
        sys.exit(1)
    
    # Initialize period calculator
    try:
        period_calculator = PeriodCalculator(begin_date, end_date)
    except Exception as e:
        logging.error(f"Failed to initialize period calculator: {e}")
        print(f"\nError initializing period calculator: {e}")
        sys.exit(1)
    
    # Generate report
    try:
        report_generator = ReportGenerator(kpis, period_calculator)
        
        # Print summary
        summary = report_generator.generate_summary()
        print(summary)
        
        # Generate and print the report
        logging.info("Generating report table")
        report = report_generator.generate_report()
        print(report)
        print()
        
        logging.info("Report generation completed successfully")
        
    except Exception as e:
        logging.error(f"Failed to generate report: {e}", exc_info=True)
        print(f"\nError generating report: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
