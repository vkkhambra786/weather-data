"""
Django admin configuration for weather models.
"""

from django.contrib import admin
from .models import Region, Parameter, WeatherData, DataImportLog


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ['code', 'name']
    search_fields = ['code', 'name']
    ordering = ['name']


@admin.register(Parameter)
class ParameterAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'unit']
    search_fields = ['code', 'name']
    list_filter = ['unit']
    ordering = ['name']


@admin.register(WeatherData)
class WeatherDataAdmin(admin.ModelAdmin):
    list_display = ['year', 'region', 'parameter', 'ann', 'is_provisional', 'updated_at']
    list_filter = ['region', 'parameter', 'is_provisional', 'year']
    search_fields = ['region__name', 'parameter__name']
    date_hierarchy = 'updated_at'
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('region', 'parameter', 'year', 'is_provisional')
        }),
        ('Monthly Data', {
            'fields': (
                ('jan', 'feb', 'mar'),
                ('apr', 'may', 'jun'),
                ('jul', 'aug', 'sep'),
                ('oct', 'nov', 'dec'),
            )
        }),
        ('Seasonal Data', {
            'fields': (
                ('win', 'spr'),
                ('sum', 'aut'),
                'ann',
            )
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(DataImportLog)
class DataImportLogAdmin(admin.ModelAdmin):
    list_display = ['id', 'parameter', 'region', 'status', 'records_imported', 'started_at', 'completed_at']
    list_filter = ['status', 'parameter', 'region']
    search_fields = ['parameter__name', 'region__name', 'error_message']
    readonly_fields = ['started_at']
    date_hierarchy = 'started_at'
    
    fieldsets = (
        ('Import Details', {
            'fields': ('parameter', 'region', 'status')
        }),
        ('Results', {
            'fields': ('records_imported', 'records_updated', 'error_message')
        }),
        ('Timestamps', {
            'fields': ('started_at', 'completed_at')
        }),
    )
