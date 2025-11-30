#!/usr/bin/env python
"""
Database setup script for IMS Backend
This script helps set up the PostgreSQL database for the IMS system.
"""

import os
import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line

def setup_database():
    """Set up the database and run migrations"""
    print("Setting up IMS Database...")
    
    # Set Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ims_backend.settings')
    django.setup()
    
    try:
        # Run migrations
        print("Running migrations...")
        execute_from_command_line(['manage.py', 'migrate'])
        
        # Create superuser (optional)
        print("\nDatabase setup completed successfully!")
        print("\nNext steps:")
        print("1. Make sure PostgreSQL is running")
        print("2. Update your .env file with correct database credentials")
        print("3. Run: python manage.py migrate")
        print("4. Run: python manage.py createsuperuser")
        print("5. Run: python manage.py runserver")
        
    except Exception as e:
        print(f"Error setting up database: {e}")
        print("\nMake sure PostgreSQL is installed and running.")
        print("You can install PostgreSQL using:")
        print("- macOS: brew install postgresql")
        print("- Ubuntu: sudo apt-get install postgresql postgresql-contrib")
        print("- Windows: Download from https://www.postgresql.org/download/")

if __name__ == '__main__':
    setup_database()
