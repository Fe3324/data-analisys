from django.db import models
from django.contrib.auth.models import User

class AnalysisRequest(models.Model):
    """Modelo para armazenar solicitações de análise"""
    dataset = models.ForeignKey('dashboard_app.Dataset', on_delete=models.CASCADE)
    analysis_type = models.CharField(max_length=50)  # 'descriptive', 'correlation', etc.
    parameters = models.JSONField(default=dict)  # Parâmetros da análise
    status = models.CharField(max_length=20, default='pending')  # 'pending', 'processing', 'completed', 'failed'
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='analysis_requests')

    def __str__(self):
        return f"{self.analysis_type} - {self.dataset.name}"

class AnalysisResult(models.Model):
    """Modelo para armazenar resultados de análise"""
    request = models.ForeignKey(AnalysisRequest, on_delete=models.CASCADE)
    result_data = models.JSONField()  # Dados do resultado
    charts = models.JSONField(default=list)  # Configurações dos gráficos
    insights = models.TextField(blank=True)  # Insights da análise
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='analysis_results')

    def __str__(self):
        return f"Resultado: {self.request.analysis_type} - {self.request.dataset.name}"
