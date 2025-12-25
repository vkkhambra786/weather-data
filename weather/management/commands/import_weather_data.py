"""
Management command to import weather data from UK MetOffice.
"""

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from django.db import transaction
from weather.models import Region, Parameter, WeatherData, DataImportLog
from data_parser.parser import MetOfficeDataParser
import logging

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Import weather data from UK MetOffice datasets'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--parameter',
            type=str,
            help='Specific parameter to import (e.g., Tmax, Rainfall)',
        )
        parser.add_argument(
            '--region',
            type=str,
            help='Specific region to import (e.g., UK, England)',
        )
        parser.add_argument(
            '--init',
            action='store_true',
            help='Initialize regions and parameters only',
        )
    
    def handle(self, *args, **options):
        parser = MetOfficeDataParser()
        
        # Initialize regions and parameters
        self.stdout.write('Initializing regions and parameters...')
        self.initialize_regions(parser)
        self.initialize_parameters(parser)
        
        if options['init']:
            self.stdout.write(self.style.SUCCESS('Initialization complete'))
            return
        
        # Import data
        parameter_filter = options.get('parameter')
        region_filter = options.get('region')
        
        if parameter_filter:
            parameters = [parameter_filter]
        else:
            parameters = list(parser.PARAMETERS.keys())
        
        if region_filter:
            regions = [region_filter]
        else:
            regions = parser.REGIONS
        
        for param_code in parameters:
            for region_code in regions:
                self.import_data(parser, param_code, region_code)
        
        self.stdout.write(self.style.SUCCESS('Data import completed'))
    
    def initialize_regions(self, parser):
        """Initialize region records."""
        for region_code in parser.REGIONS:
            region_name = region_code.replace('_', ' ')
            Region.objects.get_or_create(
                code=region_code,
                defaults={'name': region_name}
            )
        self.stdout.write(f'  Initialized {len(parser.REGIONS)} regions')
    
    def initialize_parameters(self, parser):
        """Initialize parameter records."""
        units_map = {
            'Tmax': 'degC',
            'Tmin': 'degC',
            'Tmean': 'degC',
            'Sunshine': 'hours',
            'Rainfall': 'mm',
            'Raindays1mm': 'days',
            'Raindays0.2mm': 'days',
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
        self.stdout.write(f'  Initialized {len(parser.PARAMETERS)} parameters')
    
    def import_data(self, parser, param_code, region_code):
        """Import data for specific parameter and region."""
        try:
            region = Region.objects.get(code=region_code)
            parameter = Parameter.objects.get(code=param_code)
        except (Region.DoesNotExist, Parameter.DoesNotExist) as e:
            self.stdout.write(self.style.ERROR(f'  Error: {e}'))
            return
        
        # Create import log
        import_log = DataImportLog.objects.create(
            parameter=parameter,
            region=region,
            status='running'
        )
        
        try:
            self.stdout.write(f'Importing {param_code} for {region_code}...')
            
            # Fetch and parse data
            result = parser.fetch_and_parse(param_code, region_code)
            
            records_imported = 0
            records_updated = 0
            
            with transaction.atomic():
                for record in result['data']:
                    weather_data, created = WeatherData.objects.update_or_create(
                        region=region,
                        parameter=parameter,
                        year=record['year'],
                        defaults={
                            'jan': record['monthly'].get('jan'),
                            'feb': record['monthly'].get('feb'),
                            'mar': record['monthly'].get('mar'),
                            'apr': record['monthly'].get('apr'),
                            'may': record['monthly'].get('may'),
                            'jun': record['monthly'].get('jun'),
                            'jul': record['monthly'].get('jul'),
                            'aug': record['monthly'].get('aug'),
                            'sep': record['monthly'].get('sep'),
                            'oct': record['monthly'].get('oct'),
                            'nov': record['monthly'].get('nov'),
                            'dec': record['monthly'].get('dec'),
                            'win': record['seasonal'].get('win'),
                            'spr': record['seasonal'].get('spr'),
                            'sum': record['seasonal'].get('sum'),
                            'aut': record['seasonal'].get('aut'),
                            'ann': record['seasonal'].get('ann'),
                        }
                    )
                    
                    if created:
                        records_imported += 1
                    else:
                        records_updated += 1
            
            # Update log
            import_log.status = 'completed'
            import_log.records_imported = records_imported
            import_log.records_updated = records_updated
            import_log.completed_at = timezone.now()
            import_log.save()
            
            self.stdout.write(self.style.SUCCESS(
                f'  ✓ Imported {records_imported} new records, updated {records_updated}'
            ))
            
        except Exception as e:
            import_log.status = 'failed'
            import_log.error_message = str(e)
            import_log.completed_at = timezone.now()
            import_log.save()
            
            self.stdout.write(self.style.ERROR(f'  ✗ Failed: {e}'))
