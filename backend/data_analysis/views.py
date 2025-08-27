from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from dashboard_app.models import Dataset
from .services import DataAnalysisService
import pandas as pd
import json


class DataAnalysisViewSet(viewsets.ViewSet):
    """ViewSet para análise de dados"""
    permission_classes = []  # Será configurado dinamicamente
    
    def get_permissions(self):
        """Configura permissões baseado no banco de dados"""
        from django.db import connection
        
        # Se estiver usando SQLite, permitir acesso livre
        if 'sqlite3' in connection.settings_dict['ENGINE']:
            return []  # Sem restrições
        else:
            # Se estiver usando PostgreSQL, exigir autenticação
            return [permissions.IsAuthenticated()]
    
    def _get_dataset(self, dataset_id):
        """Retorna dataset baseado no banco de dados"""
        from django.db import connection
        if 'sqlite3' in connection.settings_dict['ENGINE']:
            return get_object_or_404(Dataset, id=dataset_id)
        else:
            return get_object_or_404(Dataset, id=dataset_id, owner=self.request.user)
    
    @action(detail=False, methods=['post'])
    def analyze_dataset(self, request):
        """Endpoint para análise completa de um dataset"""
        try:
            dataset_id = request.data.get('dataset_id')
            analysis_types = request.data.get('analysis_types', [])
            
            if not dataset_id:
                return Response(
                    {'error': 'dataset_id é obrigatório'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            dataset = self._get_dataset(dataset_id)
            
            # Carregar dados
            if dataset.file_path.endswith('.csv'):
                df = pd.read_csv(dataset.file_path)
            elif dataset.file_path.endswith('.xlsx'):
                df = pd.read_excel(dataset.file_path)
            else:
                return Response(
                    {'error': 'Formato de arquivo não suportado'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            results = {}
            
            # Análise descritiva (sempre incluída)
            results['descriptive'] = DataAnalysisService.descriptive_statistics(df)
            
            # Outras análises baseadas no request
            if 'correlation' in analysis_types:
                results['correlation'] = DataAnalysisService.correlation_analysis(df)
            
            if 'outliers' in analysis_types:
                results['outliers'] = DataAnalysisService.outlier_detection(df)
            
            if 'clustering' in analysis_types:
                n_clusters = request.data.get('n_clusters', 3)
                results['clustering'] = DataAnalysisService.clustering_analysis(df, n_clusters)
            
            if 'trend' in analysis_types:
                date_column = request.data.get('date_column')
                results['trend'] = DataAnalysisService.trend_analysis(df, date_column)
            
            if 'charts' in analysis_types:
                chart_type = request.data.get('chart_type', 'histogram')
                columns = request.data.get('columns')
                results['charts'] = DataAnalysisService.generate_charts(df, chart_type, columns)
            
            return Response(results)
            
        except Exception as e:
            return Response(
                {'error': f'Erro na análise: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def descriptive_statistics(self, request):
        """Endpoint para estatísticas descritivas"""
        try:
            dataset_id = request.data.get('dataset_id')
            if not dataset_id:
                return Response(
                    {'error': 'dataset_id é obrigatório'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            dataset = self._get_dataset(dataset_id)
            
            # Carregar dados
            if dataset.file_path.endswith('.csv'):
                df = pd.read_csv(dataset.file_path)
            elif dataset.file_path.endswith('.xlsx'):
                df = pd.read_excel(dataset.file_path)
            else:
                return Response(
                    {'error': 'Formato de arquivo não suportado'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            results = DataAnalysisService.descriptive_statistics(df)
            return Response(results)
            
        except Exception as e:
            return Response(
                {'error': f'Erro na análise: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def correlation_analysis(self, request):
        """Endpoint para análise de correlação"""
        try:
            dataset_id = request.data.get('dataset_id')
            if not dataset_id:
                return Response(
                    {'error': 'dataset_id é obrigatório'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            dataset = self._get_dataset(dataset_id)
            
            # Carregar dados
            if dataset.file_path.endswith('.csv'):
                df = pd.read_csv(dataset.file_path)
            elif dataset.file_path.endswith('.xlsx'):
                df = pd.read_excel(dataset.file_path)
            else:
                return Response(
                    {'error': 'Formato de arquivo não suportado'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            results = DataAnalysisService.correlation_analysis(df)
            return Response(results)
            
        except Exception as e:
            return Response(
                {'error': f'Erro na análise: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def outlier_detection(self, request):
        """Endpoint para detecção de outliers"""
        try:
            dataset_id = request.data.get('dataset_id')
            method = request.data.get('method', 'iqr')
            
            if not dataset_id:
                return Response(
                    {'error': 'dataset_id é obrigatório'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            dataset = self._get_dataset(dataset_id)
            
            # Carregar dados
            if dataset.file_path.endswith('.csv'):
                df = pd.read_csv(dataset.file_path)
            elif dataset.file_path.endswith('.xlsx'):
                df = pd.read_excel(dataset.file_path)
            else:
                return Response(
                    {'error': 'Formato de arquivo não suportado'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            results = DataAnalysisService.outlier_detection(df, method)
            return Response(results)
            
        except Exception as e:
            return Response(
                {'error': f'Erro na análise: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def clustering_analysis(self, request):
        """Endpoint para análise de clustering"""
        try:
            dataset_id = request.data.get('dataset_id')
            n_clusters = request.data.get('n_clusters', 3)
            
            if not dataset_id:
                return Response(
                    {'error': 'dataset_id é obrigatório'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            dataset = self._get_dataset(dataset_id)
            
            # Carregar dados
            if dataset.file_path.endswith('.csv'):
                df = pd.read_csv(dataset.file_path)
            elif dataset.file_path.endswith('.xlsx'):
                df = pd.read_excel(dataset.file_path)
            else:
                return Response(
                    {'error': 'Formato de arquivo não suportado'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            results = DataAnalysisService.clustering_analysis(df, n_clusters)
            return Response(results)
            
        except Exception as e:
            return Response(
                {'error': f'Erro na análise: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def trend_analysis(self, request):
        """Endpoint para análise de tendências"""
        try:
            dataset_id = request.data.get('dataset_id')
            date_column = request.data.get('date_column')
            
            if not dataset_id:
                return Response(
                    {'error': 'dataset_id é obrigatório'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if not date_column:
                return Response(
                    {'error': 'date_column é obrigatório para análise de tendência'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            dataset = self._get_dataset(dataset_id)
            
            # Carregar dados
            if dataset.file_path.endswith('.csv'):
                df = pd.read_csv(dataset.file_path)
            elif dataset.file_path.endswith('.xlsx'):
                df = pd.read_excel(dataset.file_path)
            else:
                return Response(
                    {'error': 'Formato de arquivo não suportado'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            results = DataAnalysisService.trend_analysis(df, date_column)
            return Response(results)
            
        except Exception as e:
            return Response(
                {'error': f'Erro na análise: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def generate_charts(self, request):
        """Endpoint para geração de gráficos"""
        try:
            dataset_id = request.data.get('dataset_id')
            chart_type = request.data.get('chart_type', 'histogram')
            columns = request.data.get('columns', [])
            
            if not dataset_id:
                return Response(
                    {'error': 'dataset_id é obrigatório'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            dataset = self._get_dataset(dataset_id)
            
            # Carregar dados
            if dataset.file_path.endswith('.csv'):
                df = pd.read_csv(dataset.file_path)
            elif dataset.file_path.endswith('.xlsx'):
                df = pd.read_excel(dataset.file_path)
            else:
                return Response(
                    {'error': 'Formato de arquivo não suportado'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            results = DataAnalysisService.generate_charts(df, chart_type, columns)
            return Response(results)
            
        except Exception as e:
            return Response(
                {'error': f'Erro na análise: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
