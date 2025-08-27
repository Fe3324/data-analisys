from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token
import tempfile
import os
import pandas as pd
from io import StringIO

from .models import Dataset, Dashboard, Widget, AnalysisResult
from .serializers import DatasetSerializer, DashboardSerializer, WidgetSerializer, AnalysisResultSerializer


class DatasetModelTest(TestCase):
    """Testes para o modelo Dataset"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Criar um arquivo CSV temporário para teste
        self.csv_content = "nome,idade,cidade\nJoão,25,São Paulo\nMaria,30,Rio de Janeiro"
        self.csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.csv_file.write(self.csv_content)
        self.csv_file.close()
        
    def tearDown(self):
        """Limpeza após os testes"""
        os.unlink(self.csv_file.name)
        
    def test_dataset_creation(self):
        """Testa a criação de um dataset"""
        dataset = Dataset.objects.create(
            name='Test Dataset',
            description='Dataset para testes',
            file=self.csv_file.name,
            user=self.user
        )
        
        self.assertEqual(dataset.name, 'Test Dataset')
        self.assertEqual(dataset.description, 'Dataset para testes')
        self.assertEqual(dataset.user, self.user)
        self.assertTrue(dataset.created_at)
        self.assertTrue(dataset.updated_at)
        
    def test_dataset_str_representation(self):
        """Testa a representação string do dataset"""
        dataset = Dataset.objects.create(
            name='Test Dataset',
            description='Dataset para testes',
            file=self.csv_file.name,
            user=self.user
        )
        
        self.assertEqual(str(dataset), 'Test Dataset')
        
    def test_dataset_file_upload_path(self):
        """Testa se o arquivo é salvo no caminho correto"""
        dataset = Dataset.objects.create(
            name='Test Dataset',
            description='Dataset para testes',
            file=self.csv_file.name,
            user=self.user
        )
        
        self.assertTrue(dataset.file.name.endswith('.csv'))


class DashboardModelTest(TestCase):
    """Testes para o modelo Dashboard"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
    def test_dashboard_creation(self):
        """Testa a criação de um dashboard"""
        dashboard = Dashboard.objects.create(
            name='Test Dashboard',
            description='Dashboard para testes',
            user=self.user
        )
        
        self.assertEqual(dashboard.name, 'Test Dashboard')
        self.assertEqual(dashboard.description, 'Dashboard para testes')
        self.assertEqual(dashboard.user, self.user)
        self.assertTrue(dashboard.created_at)
        self.assertTrue(dashboard.updated_at)
        
    def test_dashboard_str_representation(self):
        """Testa a representação string do dashboard"""
        dashboard = Dashboard.objects.create(
            name='Test Dashboard',
            description='Dashboard para testes',
            user=self.user
        )
        
        self.assertEqual(str(dashboard), 'Test Dashboard')


class WidgetModelTest(TestCase):
    """Testes para o modelo Widget"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.dashboard = Dashboard.objects.create(
            name='Test Dashboard',
            description='Dashboard para testes',
            user=self.user
        )
        
    def test_widget_creation(self):
        """Testa a criação de um widget"""
        widget = Widget.objects.create(
            name='Test Widget',
            widget_type='chart',
            configuration={'type': 'bar', 'data': 'test'},
            dashboard=self.dashboard
        )
        
        self.assertEqual(widget.name, 'Test Widget')
        self.assertEqual(widget.widget_type, 'chart')
        self.assertEqual(widget.configuration, {'type': 'bar', 'data': 'test'})
        self.assertEqual(widget.dashboard, self.dashboard)
        self.assertTrue(widget.created_at)
        self.assertTrue(widget.updated_at)
        
    def test_widget_str_representation(self):
        """Testa a representação string do widget"""
        widget = Widget.objects.create(
            name='Test Widget',
            widget_type='chart',
            configuration={'type': 'bar', 'data': 'test'},
            dashboard=self.dashboard
        )
        
        self.assertEqual(str(widget), 'Test Widget')


class AnalysisResultModelTest(TestCase):
    """Testes para o modelo AnalysisResult"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Criar um arquivo CSV temporário para teste
        self.csv_content = "nome,idade,cidade\nJoão,25,São Paulo\nMaria,30,Rio de Janeiro"
        self.csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.csv_file.write(self.csv_content)
        self.csv_file.close()
        
        self.dataset = Dataset.objects.create(
            name='Test Dataset',
            description='Dataset para testes',
            file=self.csv_file.name,
            user=self.user
        )
        
    def tearDown(self):
        """Limpeza após os testes"""
        os.unlink(self.csv_file.name)
        
    def test_analysis_result_creation(self):
        """Testa a criação de um resultado de análise"""
        result = AnalysisResult.objects.create(
            name='Test Analysis',
            analysis_type='descriptive',
            dataset=self.dataset,
            user=self.user,
            result_data={'mean': 27.5, 'std': 2.5}
        )
        
        self.assertEqual(result.name, 'Test Analysis')
        self.assertEqual(result.analysis_type, 'descriptive')
        self.assertEqual(result.dataset, self.dataset)
        self.assertEqual(result.user, self.user)
        self.assertEqual(result.result_data, {'mean': 27.5, 'std': 2.5})
        self.assertTrue(result.created_at)
        
    def test_analysis_result_str_representation(self):
        """Testa a representação string do resultado de análise"""
        result = AnalysisResult.objects.create(
            name='Test Analysis',
            analysis_type='descriptive',
            dataset=self.dataset,
            user=self.user,
            result_data={'mean': 27.5, 'std': 2.5}
        )
        
        self.assertEqual(str(result), 'Test Analysis')


class DatasetSerializerTest(TestCase):
    """Testes para o serializer DatasetSerializer"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Criar um arquivo CSV temporário para teste
        self.csv_content = "nome,idade,cidade\nJoão,25,São Paulo\nMaria,30,Rio de Janeiro"
        self.csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.csv_file.write(self.csv_content)
        self.csv_file.close()
        
    def tearDown(self):
        """Limpeza após os testes"""
        os.unlink(self.csv_file.name)
        
    def test_dataset_serializer_valid_data(self):
        """Testa se o serializer aceita dados válidos"""
        data = {
            'name': 'Test Dataset',
            'description': 'Dataset para testes',
            'file': self.csv_file.name
        }
        
        serializer = DatasetSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
    def test_dataset_serializer_missing_required_fields(self):
        """Testa se o serializer rejeita dados incompletos"""
        data = {
            'description': 'Dataset para testes'
            # name e file estão faltando
        }
        
        serializer = DatasetSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)
        self.assertIn('file', serializer.errors)


class DashboardSerializerTest(TestCase):
    """Testes para o serializer DashboardSerializer"""
    
    def test_dashboard_serializer_valid_data(self):
        """Testa se o serializer aceita dados válidos"""
        data = {
            'name': 'Test Dashboard',
            'description': 'Dashboard para testes'
        }
        
        serializer = DashboardSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
    def test_dashboard_serializer_missing_required_fields(self):
        """Testa se o serializer rejeita dados incompletos"""
        data = {
            'description': 'Dashboard para testes'
            # name está faltando
        }
        
        serializer = DashboardSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)


class WidgetSerializerTest(TestCase):
    """Testes para o serializer WidgetSerializer"""
    
    def test_widget_serializer_valid_data(self):
        """Testa se o serializer aceita dados válidos"""
        data = {
            'name': 'Test Widget',
            'widget_type': 'chart',
            'configuration': {'type': 'bar', 'data': 'test'}
        }
        
        serializer = WidgetSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
    def test_widget_serializer_missing_required_fields(self):
        """Testa se o serializer rejeita dados incompletos"""
        data = {
            'widget_type': 'chart'
            # name está faltando
        }
        
        serializer = WidgetSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)


class AnalysisResultSerializerTest(TestCase):
    """Testes para o serializer AnalysisResultSerializer"""
    
    def test_analysis_result_serializer_valid_data(self):
        """Testa se o serializer aceita dados válidos"""
        data = {
            'name': 'Test Analysis',
            'analysis_type': 'descriptive',
            'result_data': {'mean': 27.5, 'std': 2.5}
        }
        
        serializer = AnalysisResultSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
    def test_analysis_result_serializer_missing_required_fields(self):
        """Testa se o serializer rejeita dados incompletos"""
        data = {
            'analysis_type': 'descriptive'
            # name está faltando
        }
        
        serializer = AnalysisResultSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)


class DatasetViewSetTest(APITestCase):
    """Testes para o DatasetViewSet"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
        # Criar um arquivo CSV temporário para teste
        self.csv_content = "nome,idade,cidade\nJoão,25,São Paulo\nMaria,30,Rio de Janeiro"
        self.csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.csv_file.write(self.csv_content)
        self.csv_file.close()
        
    def tearDown(self):
        """Limpeza após os testes"""
        os.unlink(self.csv_file.name)
        
    def test_list_datasets(self):
        """Testa a listagem de datasets"""
        # Criar alguns datasets
        Dataset.objects.create(
            name='Dataset 1',
            description='Primeiro dataset',
            file=self.csv_file.name,
            user=self.user
        )
        Dataset.objects.create(
            name='Dataset 2',
            description='Segundo dataset',
            file=self.csv_file.name,
            user=self.user
        )
        
        url = reverse('dataset-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
        
    def test_create_dataset(self):
        """Testa a criação de um dataset"""
        url = reverse('dataset-list')
        data = {
            'name': 'Novo Dataset',
            'description': 'Dataset criado via API',
            'file': self.csv_file.name
        }
        
        response = self.client.post(url, data, format='multipart')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Dataset.objects.count(), 1)
        self.assertEqual(Dataset.objects.first().name, 'Novo Dataset')
        
    def test_retrieve_dataset(self):
        """Testa a recuperação de um dataset específico"""
        dataset = Dataset.objects.create(
            name='Dataset para Teste',
            description='Dataset para recuperação',
            file=self.csv_file.name,
            user=self.user
        )
        
        url = reverse('dataset-detail', args=[dataset.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Dataset para Teste')
        
    def test_update_dataset(self):
        """Testa a atualização de um dataset"""
        dataset = Dataset.objects.create(
            name='Dataset Original',
            description='Descrição original',
            file=self.csv_file.name,
            user=self.user
        )
        
        url = reverse('dataset-detail', args=[dataset.id])
        data = {
            'name': 'Dataset Atualizado',
            'description': 'Descrição atualizada'
        }
        
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        dataset.refresh_from_db()
        self.assertEqual(dataset.name, 'Dataset Atualizado')
        self.assertEqual(dataset.description, 'Descrição atualizada')
        
    def test_delete_dataset(self):
        """Testa a exclusão de um dataset"""
        dataset = Dataset.objects.create(
            name='Dataset para Excluir',
            description='Dataset que será excluído',
            file=self.csv_file.name,
            user=self.user
        )
        
        url = reverse('dataset-detail', args=[dataset.id])
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Dataset.objects.count(), 0)


class DashboardViewSetTest(APITestCase):
    """Testes para o DashboardViewSet"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
    def test_list_dashboards(self):
        """Testa a listagem de dashboards"""
        # Criar alguns dashboards
        Dashboard.objects.create(
            name='Dashboard 1',
            description='Primeiro dashboard',
            user=self.user
        )
        Dashboard.objects.create(
            name='Dashboard 2',
            description='Segundo dashboard',
            user=self.user
        )
        
        url = reverse('dashboard-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
        
    def test_create_dashboard(self):
        """Testa a criação de um dashboard"""
        url = reverse('dashboard-list')
        data = {
            'name': 'Novo Dashboard',
            'description': 'Dashboard criado via API'
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Dashboard.objects.count(), 1)
        self.assertEqual(Dashboard.objects.first().name, 'Novo Dashboard')


class WidgetViewSetTest(APITestCase):
    """Testes para o WidgetViewSet"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.dashboard = Dashboard.objects.create(
            name='Test Dashboard',
            description='Dashboard para testes',
            user=self.user
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
    def test_list_widgets(self):
        """Testa a listagem de widgets"""
        # Criar alguns widgets
        Widget.objects.create(
            name='Widget 1',
            widget_type='chart',
            configuration={'type': 'bar'},
            dashboard=self.dashboard
        )
        Widget.objects.create(
            name='Widget 2',
            widget_type='table',
            configuration={'type': 'data'},
            dashboard=self.dashboard
        )
        
        url = reverse('widget-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
        
    def test_create_widget(self):
        """Testa a criação de um widget"""
        url = reverse('widget-list')
        data = {
            'name': 'Novo Widget',
            'widget_type': 'chart',
            'configuration': {'type': 'line', 'data': 'test'},
            'dashboard': self.dashboard.id
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Widget.objects.count(), 1)
        self.assertEqual(Widget.objects.first().name, 'Novo Widget')


class AnalysisResultViewSetTest(APITestCase):
    """Testes para o AnalysisResultViewSet"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Criar um arquivo CSV temporário para teste
        self.csv_content = "nome,idade,cidade\nJoão,25,São Paulo\nMaria,30,Rio de Janeiro"
        self.csv_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.csv_file.write(self.csv_content)
        self.csv_file.close()
        
        self.dataset = Dataset.objects.create(
            name='Test Dataset',
            description='Dataset para testes',
            file=self.csv_file.name,
            user=self.user
        )
        
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
    def tearDown(self):
        """Limpeza após os testes"""
        os.unlink(self.csv_file.name)
        
    def test_list_analysis_results(self):
        """Testa a listagem de resultados de análise"""
        # Criar alguns resultados
        AnalysisResult.objects.create(
            name='Análise 1',
            analysis_type='descriptive',
            dataset=self.dataset,
            user=self.user,
            result_data={'mean': 25}
        )
        AnalysisResult.objects.create(
            name='Análise 2',
            analysis_type='correlation',
            dataset=self.dataset,
            user=self.user,
            result_data={'correlation': 0.8}
        )
        
        url = reverse('analysisresult-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
        
    def test_create_analysis_result(self):
        """Testa a criação de um resultado de análise"""
        url = reverse('analysisresult-list')
        data = {
            'name': 'Nova Análise',
            'analysis_type': 'descriptive',
            'dataset': self.dataset.id,
            'result_data': {'mean': 27.5, 'std': 2.5}
        }
        
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(AnalysisResult.objects.count(), 1)
        self.assertEqual(AnalysisResult.objects.first().name, 'Nova Análise')


class AuthenticationTest(APITestCase):
    """Testes de autenticação"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client = APIClient()
        
    def test_unauthenticated_access(self):
        """Testa acesso sem autenticação"""
        url = reverse('dataset-list')
        response = self.client.get(url)
        
        # Deve retornar 401 (não autorizado) ou 403 (proibido)
        self.assertIn(response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN])
        
    def test_authenticated_access(self):
        """Testa acesso com autenticação"""
        self.client.force_authenticate(user=self.user)
        url = reverse('dataset-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class FileUploadTest(APITestCase):
    """Testes específicos para upload de arquivos"""
    
    def setUp(self):
        """Configuração inicial para os testes"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
    def test_csv_file_upload(self):
        """Testa upload de arquivo CSV"""
        # Criar conteúdo CSV
        csv_content = "nome,idade,cidade\nJoão,25,São Paulo\nMaria,30,Rio de Janeiro"
        
        # Criar arquivo temporário
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as temp_file:
            temp_file.write(csv_content)
            temp_file_path = temp_file.name
        
        try:
            with open(temp_file_path, 'rb') as file:
                data = {
                    'name': 'Dataset CSV',
                    'description': 'Dataset de teste CSV',
                    'file': file
                }
                
                url = reverse('dataset-list')
                response = self.client.post(url, data, format='multipart')
                
                self.assertEqual(response.status_code, status.HTTP_201_CREATED)
                self.assertEqual(Dataset.objects.count(), 1)
                
                dataset = Dataset.objects.first()
                self.assertEqual(dataset.name, 'Dataset CSV')
                self.assertTrue(dataset.file.name.endswith('.csv'))
                
        finally:
            # Limpeza
            os.unlink(temp_file_path)
            
    def test_invalid_file_upload(self):
        """Testa upload de arquivo inválido"""
        # Criar arquivo de texto simples (não CSV)
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as temp_file:
            temp_file.write("Este não é um arquivo CSV válido")
            temp_file_path = temp_file.name
        
        try:
            with open(temp_file_path, 'rb') as file:
                data = {
                    'name': 'Dataset Inválido',
                    'description': 'Dataset com arquivo inválido',
                    'file': file
                }
                
                url = reverse('dataset-list')
                response = self.client.post(url, data, format='multipart')
                
                # Deve aceitar o arquivo, mas pode validar o conteúdo depois
                self.assertEqual(response.status_code, status.HTTP_201_CREATED)
                
        finally:
            # Limpeza
            os.unlink(temp_file_path)
