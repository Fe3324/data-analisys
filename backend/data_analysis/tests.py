from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
import tempfile
import os
import pandas as pd
import numpy as np
import json

from dashboard_app.models import Dataset
from .models import AnalysisResult
from .services import DataAnalysisService


class DataAnalysisServiceTest(TestCase):
    """Testes para o serviço de análise de dados"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Criar dados de teste
        self.test_data = pd.DataFrame({
            'idade': [25, 30, 35, 40, 45, 50, 55, 60],
            'salario': [3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000],
            'cidade': ['SP', 'RJ', 'SP', 'BH', 'SP', 'RJ', 'BH', 'SP'],
            'departamento': ['TI', 'RH', 'TI', 'Vendas', 'TI', 'RH', 'Vendas', 'TI']
        })
        
        # Criar um arquivo CSV temporário para teste
        self.csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.test_data.to_csv(self.csv_file.name, index=False)
        self.csv_file.close()
        
        self.dataset = Dataset.objects.create(
            name='Test Dataset',
            description='Dataset para testes de análise',
            file=self.csv_file.name,
            user=self.user
        )
        
    def tearDown(self):
        """Limpeza após os testes"""
        os.unlink(self.csv_file.name)
        
    def test_descriptive_statistics(self):
        """Testa estatísticas descritivas"""
        result = DataAnalysisService.descriptive_statistics(self.test_data)
        
        # Verificar se o resultado contém as estatísticas esperadas
        self.assertIn('idade', result)
        self.assertIn('salario', result)
        
        # Verificar valores específicos
        self.assertEqual(result['idade']['count'], 8)
        self.assertEqual(result['idade']['mean'], 42.5)
        self.assertEqual(result['idade']['std'], 12.5)
        
        self.assertEqual(result['salario']['count'], 8)
        self.assertEqual(result['salario']['mean'], 6500.0)
        
    def test_correlation_analysis(self):
        """Testa análise de correlação"""
        result = DataAnalysisService.correlation_analysis(self.test_data)
        
        # Verificar se o resultado é uma matriz de correlação
        self.assertIsInstance(result, dict)
        self.assertIn('correlation_matrix', result)
        
        # Verificar se a correlação entre idade e salário é positiva
        corr_matrix = result['correlation_matrix']
        self.assertGreater(corr_matrix['idade']['salario'], 0.8)  # Deve ser alta correlação
        
    def test_outlier_detection(self):
        """Testa detecção de outliers"""
        # Adicionar alguns outliers ao dataset
        outlier_data = self.test_data.copy()
        outlier_data.loc[len(outlier_data)] = [100, 50000, 'SP', 'TI']  # Outlier extremo
        
        result = DataAnalysisService.outlier_detection(outlier_data)
        
        self.assertIn('outliers', result)
        self.assertIn('outlier_indices', result)
        
        # Verificar se o outlier foi detectado
        self.assertGreater(len(result['outlier_indices']), 0)
        
    def test_clustering_analysis(self):
        """Testa análise de clustering"""
        # Usar apenas colunas numéricas para clustering
        numeric_data = self.test_data[['idade', 'salario']]
        
        result = DataAnalysisService.clustering_analysis(numeric_data, n_clusters=3)
        
        self.assertIn('cluster_labels', result)
        self.assertIn('cluster_centers', result)
        self.assertIn('silhouette_score', result)
        
        # Verificar se o número de clusters está correto
        unique_labels = set(result['cluster_labels'])
        self.assertEqual(len(unique_labels), 3)
        
    def test_trend_analysis(self):
        """Testa análise de tendências"""
        # Criar dados com tendência temporal
        trend_data = pd.DataFrame({
            'mes': range(1, 13),
            'vendas': [100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320]
        })
        
        result = DataAnalysisService.trend_analysis(trend_data, 'mes', 'vendas')
        
        self.assertIn('trend_direction', result)
        self.assertIn('trend_strength', result)
        self.assertIn('slope', result)
        self.assertIn('r_squared', result)
        
        # Verificar se a tendência é crescente
        self.assertEqual(result['trend_direction'], 'crescente')
        self.assertGreater(result['trend_strength'], 0.9)  # Deve ser forte
        
    def test_chart_generation(self):
        """Testa geração de gráficos"""
        # Testar gráfico de barras
        bar_chart = DataAnalysisService.generate_bar_chart(
            self.test_data, 
            'cidade', 
            'idade',
            title='Idade Média por Cidade'
        )
        
        self.assertIsInstance(bar_chart, dict)
        self.assertIn('data', bar_chart)
        self.assertIn('layout', bar_chart)
        
        # Testar gráfico de pizza
        pie_chart = DataAnalysisService.generate_pie_chart(
            self.test_data, 
            'departamento',
            title='Distribuição por Departamento'
        )
        
        self.assertIsInstance(pie_chart, dict)
        self.assertIn('data', bar_chart)
        self.assertIn('layout', bar_chart)
        
        # Testar gráfico de linha
        line_chart = DataAnalysisService.generate_line_chart(
            self.test_data, 
            'idade', 
            'salario',
            title='Salário vs Idade'
        )
        
        self.assertIsInstance(line_chart, dict)
        self.assertIn('data', line_chart)
        self.assertIn('layout', line_chart)
        
    def test_empty_dataframe_handling(self):
        """Testa como o serviço lida com DataFrames vazios"""
        empty_df = pd.DataFrame()
        
        # Todas as análises devem retornar erro ou resultado vazio
        with self.assertRaises(Exception):
            DataAnalysisService.descriptive_statistics(empty_df)
            
    def test_missing_values_handling(self):
        """Testa como o serviço lida com valores ausentes"""
        # Criar dados com valores ausentes
        data_with_nulls = self.test_data.copy()
        data_with_nulls.loc[0, 'idade'] = np.nan
        data_with_nulls.loc[1, 'salario'] = np.nan
        
        # As análises devem lidar com valores ausentes
        result = DataAnalysisService.descriptive_statistics(data_with_nulls)
        
        # Verificar se ainda funciona
        self.assertIn('idade', result)
        self.assertIn('salario', result)
        
    def test_single_column_data(self):
        """Testa análises com apenas uma coluna"""
        single_column_data = self.test_data[['idade']]
        
        # Estatísticas descritivas devem funcionar
        result = DataAnalysisService.descriptive_statistics(single_column_data)
        self.assertIn('idade', result)
        
        # Correlação deve retornar erro ou resultado vazio
        with self.assertRaises(Exception):
            DataAnalysisService.correlation_analysis(single_column_data)


class DataAnalysisViewSetTest(APITestCase):
    """Testes para o DataAnalysisViewSet"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
        # Criar dados de teste
        self.test_data = pd.DataFrame({
            'idade': [25, 30, 35, 40, 45, 50, 55, 60],
            'salario': [3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000],
            'cidade': ['SP', 'RJ', 'SP', 'BH', 'SP', 'RJ', 'BH', 'SP']
        })
        
        # Criar um arquivo CSV temporário para teste
        self.csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.test_data.to_csv(self.csv_file.name, index=False)
        self.csv_file.close()
        
        self.dataset = Dataset.objects.create(
            name='Test Dataset',
            description='Dataset para testes de análise',
            file=self.csv_file.name,
            user=self.user
        )
        
    def tearDown(self):
        """Limpeza após os testes"""
        os.unlink(self.csv_file.name)
        
    def test_descriptive_statistics_endpoint(self):
        """Testa o endpoint de estatísticas descritivas"""
        url = reverse('dataanalysis-descriptive-statistics')
        data = {
            'dataset_id': self.dataset.id
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Verificar se o resultado contém as estatísticas esperadas
        result = response.data
        self.assertIn('idade', result)
        self.assertIn('salario', result)
        
    def test_correlation_analysis_endpoint(self):
        """Testa o endpoint de análise de correlação"""
        url = reverse('dataanalysis-correlation-analysis')
        data = {
            'dataset_id': self.dataset.id
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        result = response.data
        self.assertIn('correlation_matrix', result)
        
    def test_outlier_detection_endpoint(self):
        """Testa o endpoint de detecção de outliers"""
        url = reverse('dataanalysis-outlier-detection')
        data = {
            'dataset_id': self.dataset.id
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        result = response.data
        self.assertIn('outliers', result)
        
    def test_clustering_analysis_endpoint(self):
        """Testa o endpoint de análise de clustering"""
        url = reverse('dataanalysis-clustering-analysis')
        data = {
            'dataset_id': self.dataset.id,
            'n_clusters': 3
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        result = response.data
        self.assertIn('cluster_labels', result)
        
    def test_trend_analysis_endpoint(self):
        """Testa o endpoint de análise de tendências"""
        url = reverse('dataanalysis-trend-analysis')
        data = {
            'dataset_id': self.dataset.id,
            'x_column': 'idade',
            'y_column': 'salario'
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        result = response.data
        self.assertIn('trend_direction', result)
        
    def test_chart_generation_endpoints(self):
        """Testa os endpoints de geração de gráficos"""
        # Gráfico de barras
        url = reverse('dataanalysis-bar-chart')
        data = {
            'dataset_id': self.dataset.id,
            'x_column': 'cidade',
            'y_column': 'idade',
            'title': 'Idade Média por Cidade'
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        result = response.data
        self.assertIn('data', result)
        self.assertIn('layout', result)
        
        # Gráfico de pizza
        url = reverse('dataanalysis-pie-chart')
        data = {
            'dataset_id': self.dataset.id,
            'column': 'cidade',
            'title': 'Distribuição por Cidade'
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Gráfico de linha
        url = reverse('dataanalysis-line-chart')
        data = {
            'dataset_id': self.dataset.id,
            'x_column': 'idade',
            'y_column': 'salario',
            'title': 'Salário vs Idade'
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_invalid_dataset_id(self):
        """Testa resposta com dataset_id inválido"""
        url = reverse('dataanalysis-descriptive-statistics')
        data = {
            'dataset_id': 99999  # ID que não existe
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        
    def test_missing_required_parameters(self):
        """Testa resposta com parâmetros obrigatórios ausentes"""
        url = reverse('dataanalysis-descriptive-statistics')
        data = {}  # Sem dataset_id
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
    def test_unauthorized_access(self):
        """Testa acesso sem autenticação"""
        self.client.force_authenticate(user=None)
        
        url = reverse('dataanalysis-descriptive-statistics')
        data = {
            'dataset_id': self.dataset.id
        }
        
        response = self.client.post(url, data)
        self.assertIn(response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN])
        
    def test_custom_analysis_parameters(self):
        """Testa análises com parâmetros customizados"""
        # Clustering com número diferente de clusters
        url = reverse('dataanalysis-clustering-analysis')
        data = {
            'dataset_id': self.dataset.id,
            'n_clusters': 2
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        result = response.data
        unique_labels = set(result['cluster_labels'])
        self.assertEqual(len(unique_labels), 2)
        
    def test_analysis_result_storage(self):
        """Testa se os resultados das análises são salvos no banco"""
        initial_count = AnalysisResult.objects.count()
        
        url = reverse('dataanalysis-descriptive-statistics')
        data = {
            'dataset_id': self.dataset.id
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Verificar se um novo resultado foi criado
        final_count = AnalysisResult.objects.count()
        self.assertEqual(final_count, initial_count + 1)
        
        # Verificar se o resultado foi salvo corretamente
        latest_result = AnalysisResult.objects.latest('created_at')
        self.assertEqual(latest_result.analysis_type, 'descriptive')
        self.assertEqual(latest_result.dataset, self.dataset)
        self.assertEqual(latest_result.user, self.user)


class DataAnalysisIntegrationTest(APITestCase):
    """Testes de integração para análise de dados"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
        # Criar dados mais complexos para testes de integração
        np.random.seed(42)  # Para resultados consistentes
        
        self.complex_data = pd.DataFrame({
            'data': pd.date_range('2023-01-01', periods=100, freq='D'),
            'vendas': np.random.normal(1000, 200, 100),
            'temperatura': np.random.normal(25, 5, 100),
            'umidade': np.random.normal(60, 15, 100),
            'categoria': np.random.choice(['A', 'B', 'C'], 100)
        })
        
        # Criar um arquivo CSV temporário para teste
        self.csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.complex_data.to_csv(self.csv_file.name, index=False)
        self.csv_file.close()
        
        self.dataset = Dataset.objects.create(
            name='Complex Test Dataset',
            description='Dataset complexo para testes de integração',
            file=self.csv_file.name,
            user=self.user
        )
        
    def tearDown(self):
        """Limpeza após os testes"""
        os.unlink(self.csv_file.name)
        
    def test_full_analysis_workflow(self):
        """Testa um fluxo completo de análise"""
        # 1. Estatísticas descritivas
        url = reverse('dataanalysis-descriptive-statistics')
        data = {'dataset_id': self.dataset.id}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # 2. Análise de correlação
        url = reverse('dataanalysis-correlation-analysis')
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # 3. Detecção de outliers
        url = reverse('dataanalysis-outlier-detection')
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # 4. Clustering
        url = reverse('dataanalysis-clustering-analysis')
        data = {'dataset_id': self.dataset.id, 'n_clusters': 3}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # 5. Análise de tendências
        url = reverse('dataanalysis-trend-analysis')
        data = {
            'dataset_id': self.dataset.id,
            'x_column': 'data',
            'y_column': 'vendas'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # 6. Geração de gráficos
        url = reverse('dataanalysis-bar-chart')
        data = {
            'dataset_id': self.dataset.id,
            'x_column': 'categoria',
            'y_column': 'vendas',
            'title': 'Vendas por Categoria'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Verificar se todos os resultados foram salvos
        self.assertEqual(AnalysisResult.objects.count(), 6)
        
    def test_large_dataset_handling(self):
        """Testa como o sistema lida com datasets grandes"""
        # Criar um dataset maior
        large_data = pd.DataFrame({
            'coluna_' + str(i): np.random.randn(1000) for i in range(10)
        })
        
        large_csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        large_data.to_csv(large_csv_file.name, index=False)
        large_csv_file.close()
        
        try:
            large_dataset = Dataset.objects.create(
                name='Large Test Dataset',
                description='Dataset grande para testes de performance',
                file=large_csv_file.name,
                user=self.user
            )
            
            # Testar análise em dataset grande
            url = reverse('dataanalysis-descriptive-statistics')
            data = {'dataset_id': large_dataset.id}
            
            response = self.client.post(url, data)
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            
            # Verificar se a análise foi bem-sucedida
            result = response.data
            self.assertIsInstance(result, dict)
            
        finally:
            os.unlink(large_csv_file.name)
            
    def test_error_handling(self):
        """Testa como o sistema lida com erros"""
        # Testar com colunas que não existem
        url = reverse('dataanalysis-trend-analysis')
        data = {
            'dataset_id': self.dataset.id,
            'x_column': 'coluna_inexistente',
            'y_column': 'vendas'
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
        # Testar com parâmetros inválidos
        url = reverse('dataanalysis-clustering-analysis')
        data = {
            'dataset_id': self.dataset.id,
            'n_clusters': 0  # Número inválido de clusters
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
