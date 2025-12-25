"""
Database models for UK MetOffice weather data.
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Region(models.Model):
    """Geographic regions for weather data."""
    
    code = models.CharField(max_length=50, unique=True, db_index=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    class Meta:
        ordering = ['name']
        
    def __str__(self):
        return self.name


class Parameter(models.Model):
    """Weather parameters (temperature, rainfall, etc.)."""
    
    code = models.CharField(max_length=50, unique=True, db_index=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    unit = models.CharField(max_length=20)
    
    class Meta:
        ordering = ['name']
        
    def __str__(self):
        return f"{self.name} ({self.unit})"


class WeatherData(models.Model):
    """Main weather data records."""
    
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='weather_data')
    parameter = models.ForeignKey(Parameter, on_delete=models.CASCADE, related_name='weather_data')
    year = models.IntegerField(
        db_index=True,
        validators=[MinValueValidator(1800), MaxValueValidator(2100)]
    )
    
    # Monthly values
    jan = models.FloatField(null=True, blank=True)
    feb = models.FloatField(null=True, blank=True)
    mar = models.FloatField(null=True, blank=True)
    apr = models.FloatField(null=True, blank=True)
    may = models.FloatField(null=True, blank=True)
    jun = models.FloatField(null=True, blank=True)
    jul = models.FloatField(null=True, blank=True)
    aug = models.FloatField(null=True, blank=True)
    sep = models.FloatField(null=True, blank=True)
    oct = models.FloatField(null=True, blank=True)
    nov = models.FloatField(null=True, blank=True)
    dec = models.FloatField(null=True, blank=True)
    
    # Seasonal values
    win = models.FloatField(null=True, blank=True, help_text="Winter average")
    spr = models.FloatField(null=True, blank=True, help_text="Spring average")
    sum = models.FloatField(null=True, blank=True, help_text="Summer average")
    aut = models.FloatField(null=True, blank=True, help_text="Autumn average")
    ann = models.FloatField(null=True, blank=True, help_text="Annual average")
    
    # Metadata
    is_provisional = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-year', 'region', 'parameter']
        unique_together = ['region', 'parameter', 'year']
        indexes = [
            models.Index(fields=['region', 'parameter', 'year']),
            models.Index(fields=['year']),
            models.Index(fields=['parameter', 'year']),
        ]
        
    def __str__(self):
        return f"{self.region.code} - {self.parameter.code} - {self.year}"
    
    @property
    def monthly_values(self):
        """Return dictionary of monthly values."""
        return {
            'jan': self.jan, 'feb': self.feb, 'mar': self.mar,
            'apr': self.apr, 'may': self.may, 'jun': self.jun,
            'jul': self.jul, 'aug': self.aug, 'sep': self.sep,
            'oct': self.oct, 'nov': self.nov, 'dec': self.dec,
        }
    
    @property
    def seasonal_values(self):
        """Return dictionary of seasonal values."""
        return {
            'winter': self.win,
            'spring': self.spr,
            'summer': self.sum,
            'autumn': self.aut,
            'annual': self.ann,
        }


class DataImportLog(models.Model):
    """Log of data import operations."""
    
    id: int  # Django auto-generated primary key
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    parameter = models.ForeignKey(Parameter, on_delete=models.SET_NULL, null=True, blank=True)
    region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    records_imported = models.IntegerField(default=0)
    records_updated = models.IntegerField(default=0)
    error_message = models.TextField(blank=True)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-started_at']
        
    def __str__(self):
        return f"Import {self.id} - {self.status} - {self.started_at}"
