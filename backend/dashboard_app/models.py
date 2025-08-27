from django.db import models
from django.contrib.auth.models import User
import json


class Dataset(models.Model):
    """Modelo para armazenar informações sobre datasets"""
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file_path = models.CharField(max_length=500)
    file_size = models.BigIntegerField()
    file_type = models.CharField(max_length=50)
    columns = models.JSONField(default=list)
    rows_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name


class Dashboard(models.Model):
    """Modelo para armazenar configurações de dashboards"""
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    layout = models.JSONField(default=dict)
    widgets = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    is_public = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name


class Widget(models.Model):
    """Modelo para armazenar configurações de widgets"""
    WIDGET_TYPES = [
        ('chart', 'Gráfico'),
        ('table', 'Tabela'),
        ('metric', 'Métrica'),
        ('filter', 'Filtro'),
    ]
    
    name = models.CharField(max_length=200)
    widget_type = models.CharField(max_length=20, choices=WIDGET_TYPES)
    configuration = models.JSONField(default=dict)
    data_source = models.ForeignKey(Dataset, on_delete=models.CASCADE, null=True, blank=True)
    dashboard = models.ForeignKey(Dashboard, on_delete=models.CASCADE, related_name='dashboard_widgets')
    position = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.get_widget_type_display()}"


class AnalysisResult(models.Model):
    """Modelo para armazenar resultados de análises"""
    ANALYSIS_TYPES = [
        ('descriptive', 'Estatística Descritiva'),
        ('correlation', 'Correlação'),
        ('trend', 'Tendência'),
        ('outlier', 'Detecção de Outliers'),
        ('clustering', 'Clustering'),
    ]
    
    name = models.CharField(max_length=200)
    analysis_type = models.CharField(max_length=20, choices=ANALYSIS_TYPES)
    dataset = models.ForeignKey(Dataset, on_delete=models.CASCADE)
    parameters = models.JSONField(default=dict)
    results = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.name} - {self.get_analysis_type_display()}"
