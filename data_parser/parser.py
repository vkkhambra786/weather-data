"""
UK MetOffice Data Parser

Parses data from UK MetOffice climate datasets.
Format example from: metoffice.gov.uk/pub/data/weather/uk/climate/datasets/Tmax/date/UK.txt
"""

import requests
import re
from typing import Dict, List, Tuple, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class MetOfficeDataParser:
    """
    Parser for UK MetOffice climate data files.
    
    The data format includes:
    - Header lines with metadata
    - Data lines with year and monthly values
    - Seasonal and annual averages
    """
    
    BASE_URL = "https://www.metoffice.gov.uk/pub/data/weather/uk/climate/datasets"
    
    # UK region as per task example: metoffice.gov.uk/.../Tmax/date/UK.txt
    REGIONS = [
        'UK'
    ]
    
    # Common weather parameters
    PARAMETERS = {
        'Tmax': 'Maximum Temperature',
        'Tmin': 'Minimum Temperature',
        'Tmean': 'Mean Temperature',
        'Rainfall': 'Rainfall',
    }
    
    MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 
              'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
    
    SEASONS = ['WIN', 'SPR', 'SUM', 'AUT', 'ANN']
    
    def __init__(self, base_url: Optional[str] = None):
        """Initialize parser with optional custom base URL."""
        self.base_url = base_url or self.BASE_URL
        
    def construct_url(self, parameter: str, region: str, date_format: str = 'date') -> str:
        """
        Construct URL for specific parameter and region.
        
        Args:
            parameter: Weather parameter (e.g., 'Tmax', 'Rainfall')
            region: Region name (e.g., 'UK', 'England')
            date_format: 'date' or 'ranked'
            
        Returns:
            Complete URL for the dataset
        """
        return f"{self.base_url}/{parameter}/{date_format}/{region}.txt"
    
    def fetch_data(self, url: str) -> str:
        """
        Fetch data from MetOffice URL.
        
        Args:
            url: Complete URL to fetch
            
        Returns:
            Raw text data
            
        Raises:
            requests.RequestException: If fetch fails
        """
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            logger.error(f"Failed to fetch data from {url}: {e}")
            raise
    
    def parse_header(self, lines: List[str]) -> Dict[str, str]:
        """
        Parse header information from data file.
        
        Args:
            lines: List of text lines from file
            
        Returns:
            Dictionary with metadata
        """
        metadata = {}
        for line in lines[:20]:  # Headers are typically in first 20 lines
            if line.strip().startswith('Location:'):
                metadata['location'] = line.split(':', 1)[1].strip()
            elif 'degC' in line or 'mm' in line or 'hours' in line:
                metadata['unit'] = self._extract_unit(line)
            elif 'Provisional' in line:
                metadata['provisional'] = True
                
        return metadata
    
    def _extract_unit(self, line: str) -> str:
        """Extract unit from header line."""
        if 'degC' in line:
            return 'degC'
        elif 'mm' in line:
            return 'mm'
        elif 'hours' in line:
            return 'hours'
        elif 'days' in line:
            return 'days'
        return ''
    
    def parse_data_line(self, line: str) -> Optional[Dict]:
        """
        Parse a single data line.
        
        Args:
            line: Single line of data
            
        Returns:
            Dictionary with parsed data or None if invalid
        """
        # Skip empty lines and headers
        if not line.strip() or line.strip().startswith(('Location', 'Provisional', 'Year')):
            return None
            
        parts = line.split()
        if len(parts) < 2:
            return None
            
        try:
            year = int(parts[0])
        except ValueError:
            return None
            
        # Parse monthly values (positions 1-12)
        monthly_data = {}
        for i, month in enumerate(self.MONTHS):
            try:
                value = parts[i + 1] if i + 1 < len(parts) else None
                if value and value != '---':
                    monthly_data[month.lower()] = float(value)
                else:
                    monthly_data[month.lower()] = None
            except (ValueError, IndexError):
                monthly_data[month.lower()] = None
        
        # Parse seasonal and annual values (positions 13-17)
        seasonal_data = {}
        for i, season in enumerate(self.SEASONS):
            try:
                value = parts[i + 13] if i + 13 < len(parts) else None
                if value and value != '---':
                    seasonal_data[season.lower()] = float(value)
                else:
                    seasonal_data[season.lower()] = None
            except (ValueError, IndexError):
                seasonal_data[season.lower()] = None
        
        return {
            'year': year,
            'monthly': monthly_data,
            'seasonal': seasonal_data
        }
    
    def parse_file_content(self, content: str) -> Tuple[Dict, List[Dict]]:
        """
        Parse complete file content.
        
        Args:
            content: Raw file content
            
        Returns:
            Tuple of (metadata, list of data records)
        """
        lines = content.split('\n')
        metadata = self.parse_header(lines)
        
        data_records = []
        for line in lines:
            parsed_line = self.parse_data_line(line)
            if parsed_line:
                data_records.append(parsed_line)
        
        return metadata, data_records
    
    def fetch_and_parse(self, parameter: str, region: str) -> Dict:
        """
        Fetch and parse data for given parameter and region.
        
        Args:
            parameter: Weather parameter
            region: Region name
            
        Returns:
            Dictionary with metadata and parsed data
        """
        url = self.construct_url(parameter, region)
        logger.info(f"Fetching data from: {url}")
        
        content = self.fetch_data(url)
        metadata, data_records = self.parse_file_content(content)
        
        return {
            'url': url,
            'parameter': parameter,
            'region': region,
            'metadata': metadata,
            'data': data_records,
            'record_count': len(data_records)
        }
    
    def fetch_all_regions(self, parameter: str) -> List[Dict]:
        """
        Fetch data for all regions for a given parameter.
        
        Args:
            parameter: Weather parameter
            
        Returns:
            List of parsed data for all regions
        """
        results = []
        for region in self.REGIONS:
            try:
                result = self.fetch_and_parse(parameter, region)
                results.append(result)
                logger.info(f"Successfully parsed {region} - {parameter}")
            except Exception as e:
                logger.error(f"Failed to parse {region} - {parameter}: {e}")
                
        return results
    
    def fetch_all_data(self) -> Dict[str, List[Dict]]:
        """
        Fetch all available data for all parameters and regions.
        
        Returns:
            Dictionary mapping parameters to their regional data
        """
        all_data = {}
        for parameter in self.PARAMETERS.keys():
            logger.info(f"Fetching all regions for {parameter}")
            all_data[parameter] = self.fetch_all_regions(parameter)
            
        return all_data
