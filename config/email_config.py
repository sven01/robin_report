"""
Email Configuration (Future Enhancement)

This configuration file will be used for sending reports to stakeholders.
Currently, this is a placeholder for future implementation.
"""

# Email settings (to be configured when implementing email functionality)
EMAIL_CONFIG = {
    'smtp_server': 'smtp.example.com',
    'smtp_port': 587,
    'use_tls': True,
    'sender_email': 'reports@example.com',
    'sender_password': '',  # Should be loaded from environment variable
}

# List of stakeholders who should receive the daily report
STAKEHOLDERS = [
    {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'role': 'CEO'
    },
    {
        'name': 'Jane Smith',
        'email': 'jane.smith@example.com',
        'role': 'CFO'
    },
    # Add more stakeholders here
]

# Email template settings
EMAIL_TEMPLATE = {
    'subject': 'Daily KPI Report - {date}',
    'body_prefix': '''
Dear Stakeholder,

Please find below the daily KPI report for the period: {period}

''',
    'body_suffix': '''

Best regards,
Robin Report System
'''
}
