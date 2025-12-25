"""
Custom management command to initialize the database with sample data.
"""

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from weather.models import Region, Parameter
from data_parser.parser import MetOfficeDataParser


class Command(BaseCommand):
    help = 'Initialize database with basic setup'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--create-superuser',
            action='store_true',
            help='Create a default superuser',
        )
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Initializing database...'))
        
        # Initialize regions and parameters
        parser = MetOfficeDataParser()
        
        # Create regions
        self.stdout.write('Creating regions...')
        for region_code in parser.REGIONS:
            region_name = region_code.replace('_', ' ')
            Region.objects.get_or_create(
                code=region_code,
                defaults={'name': region_name}
            )
        
        self.stdout.write(self.style.SUCCESS(f'  Created {len(parser.REGIONS)} regions'))
        
        # Create parameters
        self.stdout.write('Creating parameters...')
        units_map = {
            'Tmax': 'degC',
            'Tmin': 'degC',
            'Tmean': 'degC',
            'Rainfall': 'mm',
        }
        
        for param_code, param_name in parser.PARAMETERS.items():
            Parameter.objects.get_or_create(
                code=param_code,
                defaults={
                    'name': param_name,
                    'unit': units_map.get(param_code, ''),
                    'description': param_name
                }
            )
        
        self.stdout.write(self.style.SUCCESS(f'  Created {len(parser.PARAMETERS)} parameters'))
        
        # Create superuser if requested
        if options['create_superuser']:
            User = get_user_model()
            if not User.objects.filter(username='admin').exists():
                User.objects.create_superuser(
                    username='admin',
                    email='admin@example.com',
                    password='admin123'  # Change this in production!
                )
                self.stdout.write(self.style.SUCCESS('  Created superuser: admin/admin123'))
                self.stdout.write(self.style.WARNING('  ⚠ Remember to change the password!'))
            else:
                self.stdout.write(self.style.WARNING('  Superuser already exists'))
        
        self.stdout.write(self.style.SUCCESS('\n✓ Database initialization complete!'))
        self.stdout.write('\nNext steps:')
        self.stdout.write('  1. Import weather data: python manage.py import_weather_data --init')
        self.stdout.write('  2. Run server: python manage.py runserver')
        self.stdout.write('  3. Access admin: http://localhost:8000/admin/')
