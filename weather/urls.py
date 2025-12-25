"""
API URL configuration for weather app.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    RegionViewSet, ParameterViewSet, WeatherDataViewSet, DataImportLogViewSet
)

router = DefaultRouter()
router.register(r'regions', RegionViewSet, basename='region')
router.register(r'parameters', ParameterViewSet, basename='parameter')
router.register(r'weather-data', WeatherDataViewSet, basename='weatherdata')
router.register(r'import-logs', DataImportLogViewSet, basename='importlog')

urlpatterns = [
    path('', include(router.urls)),
]
