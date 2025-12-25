"""
Serializers for weather API.
"""

from rest_framework import serializers
from .models import Region, Parameter, WeatherData, DataImportLog


class RegionSerializer(serializers.ModelSerializer):
    """Serializer for Region model."""
    
    class Meta:
        model = Region
        fields = ['id', 'code', 'name', 'description']


class ParameterSerializer(serializers.ModelSerializer):
    """Serializer for Parameter model."""
    
    class Meta:
        model = Parameter
        fields = ['id', 'code', 'name', 'description', 'unit']


class WeatherDataSerializer(serializers.ModelSerializer):
    """Serializer for WeatherData model."""
    
    region_name = serializers.CharField(source='region.name', read_only=True)
    region_code = serializers.CharField(source='region.code', read_only=True)
    parameter_name = serializers.CharField(source='parameter.name', read_only=True)
    parameter_code = serializers.CharField(source='parameter.code', read_only=True)
    parameter_unit = serializers.CharField(source='parameter.unit', read_only=True)
    
    class Meta:
        model = WeatherData
        fields = [
            'id', 'region', 'region_name', 'region_code',
            'parameter', 'parameter_name', 'parameter_code', 'parameter_unit',
            'year',
            'jan', 'feb', 'mar', 'apr', 'may', 'jun',
            'jul', 'aug', 'sep', 'oct', 'nov', 'dec',
            'win', 'spr', 'sum', 'aut', 'ann',
            'is_provisional', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class WeatherDataDetailSerializer(WeatherDataSerializer):
    """Detailed serializer with nested region and parameter."""
    
    region = RegionSerializer(read_only=True)
    parameter = ParameterSerializer(read_only=True)
    monthly_values = serializers.ReadOnlyField()
    seasonal_values = serializers.ReadOnlyField()
    
    class Meta(WeatherDataSerializer.Meta):
        fields = WeatherDataSerializer.Meta.fields + ['monthly_values', 'seasonal_values']


class DataImportLogSerializer(serializers.ModelSerializer):
    """Serializer for DataImportLog model."""
    
    parameter_name = serializers.CharField(source='parameter.name', read_only=True)
    region_name = serializers.CharField(source='region.name', read_only=True)
    duration = serializers.SerializerMethodField()
    
    class Meta:
        model = DataImportLog
        fields = [
            'id', 'parameter', 'parameter_name', 'region', 'region_name',
            'status', 'records_imported', 'records_updated', 'error_message',
            'started_at', 'completed_at', 'duration'
        ]
    
    def get_duration(self, obj):
        """Calculate duration of import."""
        if obj.completed_at and obj.started_at:
            delta = obj.completed_at - obj.started_at
            return delta.total_seconds()
        return None


class WeatherStatsSerializer(serializers.Serializer):
    """Serializer for weather statistics."""
    
    parameter = serializers.CharField()
    region = serializers.CharField()
    year_start = serializers.IntegerField()
    year_end = serializers.IntegerField()
    count = serializers.IntegerField()
    
    # Annual statistics
    annual_avg = serializers.FloatField(allow_null=True)
    annual_min = serializers.FloatField(allow_null=True)
    annual_max = serializers.FloatField(allow_null=True)
    
    # Monthly statistics (optional, can be included based on request)
    monthly_stats = serializers.DictField(required=False)
