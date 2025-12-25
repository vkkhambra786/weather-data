"""
API views for weather data.
"""

from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg, Min, Max, Count
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from .models import Region, Parameter, WeatherData, DataImportLog
from .serializers import (
    RegionSerializer, ParameterSerializer, WeatherDataSerializer,
    WeatherDataDetailSerializer, DataImportLogSerializer, WeatherStatsSerializer
)


@extend_schema_view(
    list=extend_schema(description="List all regions"),
    retrieve=extend_schema(description="Get a specific region"),
)
class RegionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for regions.
    Provides list and detail views of available regions.
    """
    queryset = Region.objects.all()
    serializer_class = RegionSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['code', 'name']
    ordering_fields = ['name', 'code']


@extend_schema_view(
    list=extend_schema(description="List all weather parameters"),
    retrieve=extend_schema(description="Get a specific parameter"),
)
class ParameterViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for weather parameters.
    Provides list and detail views of available weather parameters.
    """
    queryset = Parameter.objects.all()
    serializer_class = ParameterSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['code', 'name']
    ordering_fields = ['name', 'code']


@extend_schema_view(
    list=extend_schema(
        description="List weather data with filtering options",
        parameters=[
            OpenApiParameter('region', OpenApiTypes.INT, description='Filter by region ID'),
            OpenApiParameter('parameter', OpenApiTypes.INT, description='Filter by parameter ID'),
            OpenApiParameter('year', OpenApiTypes.INT, description='Filter by year'),
            OpenApiParameter('year_min', OpenApiTypes.INT, description='Minimum year'),
            OpenApiParameter('year_max', OpenApiTypes.INT, description='Maximum year'),
        ]
    ),
    retrieve=extend_schema(description="Get detailed weather data for a specific record"),
)
class WeatherDataViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for weather data.
    
    Provides comprehensive filtering options:
    - Filter by region, parameter, year
    - Search across region and parameter names
    - Order by various fields
    """
    queryset = WeatherData.objects.select_related('region', 'parameter').all()
    serializer_class = WeatherDataSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['region', 'parameter', 'year', 'is_provisional']
    search_fields = ['region__name', 'parameter__name']
    ordering_fields = ['year', 'region__name', 'parameter__name', 'updated_at']
    ordering = ['-year']
    
    def get_serializer_class(self):
        """Use detailed serializer for retrieve action."""
        if self.action == 'retrieve':
            return WeatherDataDetailSerializer
        return WeatherDataSerializer
    
    def get_queryset(self):
        """Apply additional filters from query parameters."""
        queryset = super().get_queryset()
        
        # Year range filtering
        year_min = self.request.query_params.get('year_min')
        year_max = self.request.query_params.get('year_max')
        
        if year_min:
            queryset = queryset.filter(year__gte=year_min)
        if year_max:
            queryset = queryset.filter(year__lte=year_max)
        
        return queryset
    
    @extend_schema(
        description="Get statistical summary of weather data",
        parameters=[
            OpenApiParameter('region', OpenApiTypes.INT, description='Filter by region ID'),
            OpenApiParameter('parameter', OpenApiTypes.INT, description='Filter by parameter ID'),
            OpenApiParameter('year_min', OpenApiTypes.INT, description='Minimum year'),
            OpenApiParameter('year_max', OpenApiTypes.INT, description='Maximum year'),
        ],
        responses={200: WeatherStatsSerializer(many=True)}
    )
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Get statistical summary of weather data.
        Returns averages, min, max values grouped by region and parameter.
        """
        queryset = self.filter_queryset(self.get_queryset())
        
        # Group by region and parameter
        stats = queryset.values(
            'region__code', 'region__name',
            'parameter__code', 'parameter__name'
        ).annotate(
            count=Count('id'),
            year_start=Min('year'),
            year_end=Max('year'),
            annual_avg=Avg('ann'),
            annual_min=Min('ann'),
            annual_max=Max('ann'),
        )
        
        # Format results
        results = []
        for stat in stats:
            results.append({
                'region': stat['region__name'],
                'parameter': stat['parameter__name'],
                'year_start': stat['year_start'],
                'year_end': stat['year_end'],
                'count': stat['count'],
                'annual_avg': round(stat['annual_avg'], 2) if stat['annual_avg'] else None,
                'annual_min': stat['annual_min'],
                'annual_max': stat['annual_max'],
            })
        
        serializer = WeatherStatsSerializer(results, many=True)
        return Response(serializer.data)
    
    @extend_schema(
        description="Get time series data for a specific region and parameter",
        parameters=[
            OpenApiParameter('region', OpenApiTypes.INT, description='Region ID', required=True),
            OpenApiParameter('parameter', OpenApiTypes.INT, description='Parameter ID', required=True),
            OpenApiParameter('year_min', OpenApiTypes.INT, description='Minimum year'),
            OpenApiParameter('year_max', OpenApiTypes.INT, description='Maximum year'),
        ]
    )
    @action(detail=False, methods=['get'])
    def timeseries(self, request):
        """
        Get time series data for visualization.
        Returns data optimized for charting libraries.
        """
        region_id = request.query_params.get('region')
        parameter_id = request.query_params.get('parameter')
        
        if not region_id or not parameter_id:
            return Response(
                {'error': 'Both region and parameter are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        queryset = self.filter_queryset(self.get_queryset())
        queryset = queryset.filter(
            region_id=region_id,
            parameter_id=parameter_id
        ).order_by('year')
        
        # Format for chart.js / plotly
        data = {
            'labels': [item.year for item in queryset],
            'datasets': {
                'annual': [item.ann for item in queryset],
                'winter': [item.win for item in queryset],
                'spring': [item.spr for item in queryset],
                'summer': [item.sum for item in queryset],
                'autumn': [item.aut for item in queryset],
            }
        }
        
        return Response(data)


@extend_schema_view(
    list=extend_schema(description="List data import logs"),
    retrieve=extend_schema(description="Get details of a specific import"),
)
class DataImportLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for data import logs.
    Provides information about data import operations.
    """
    queryset = DataImportLog.objects.select_related('parameter', 'region').all()
    serializer_class = DataImportLogSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'parameter', 'region']
    ordering_fields = ['started_at', 'completed_at']
    ordering = ['-started_at']
