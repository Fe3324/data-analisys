from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.contrib.auth.models import User
from .models import Dataset, Dashboard, Widget, AnalysisResult
from .serializers import (
    DatasetSerializer, DashboardSerializer, WidgetSerializer, 
    AnalysisResultSerializer, DatasetUploadSerializer, AnalysisRequestSerializer
)
import os
import pandas as pd
from django.conf import settings


class DatasetViewSet(viewsets.ModelViewSet):
    """ViewSet para gerenciar datasets"""
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer
    permission_classes = []  # Será configurado dinamicamente
    parser_classes = [MultiPartParser, FormParser]
    
    def get_permissions(self):
        """Configura permissões baseado no banco de dados"""
        from django.db import connection
        
        # Se estiver usando SQLite, permitir acesso livre
        if 'sqlite3' in connection.settings_dict['ENGINE']:
            return []  # Sem restrições
        else:
            # Se estiver usando PostgreSQL, exigir autenticação
            return [permissions.IsAuthenticated()]
    
    def perform_create(self, serializer):
        """Salva o dataset com usuário apropriado"""
        from django.db import connection
        
        # Se estiver usando SQLite e não houver usuário autenticado
        if 'sqlite3' in connection.settings_dict['ENGINE'] and not self.request.user.is_authenticated:
            # Criar ou obter usuário padrão para desenvolvimento
            from django.contrib.auth.models import User
            user, created = User.objects.get_or_create(
                username='dev_user',
                defaults={
                    'email': 'dev@example.com',
                    'first_name': 'Desenvolvimento',
                    'last_name': 'Usuário'
                }
            )
            serializer.save(owner=user)
        else:
            # Usar usuário autenticado (PostgreSQL)
            serializer.save(owner=self.request.user)
    
    def get_queryset(self):
        """Retorna queryset baseado no banco de dados"""
        from django.db import connection
        
        # Se estiver usando SQLite, mostrar todos os datasets
        if 'sqlite3' in connection.settings_dict['ENGINE']:
            return Dataset.objects.all()
        else:
            # Se estiver usando PostgreSQL, filtrar por usuário
            return Dataset.objects.filter(owner=self.request.user)
    
    def _get_owner_for_upload(self):
        """Retorna o usuário apropriado para upload baseado no banco de dados"""
        from django.db import connection
        
        # Se estiver usando SQLite e não houver usuário autenticado
        if 'sqlite3' in connection.settings_dict['ENGINE'] and not self.request.user.is_authenticated:
            # Criar ou obter usuário padrão para desenvolvimento
            from django.contrib.auth.models import User
            user, created = User.objects.get_or_create(
                username='dev_user',
                defaults={
                    'email': 'dev@example.com',
                    'first_name': 'Desenvolvimento',
                    'last_name': 'Usuário'
                }
            )
            return user
        else:
            # Usar usuário autenticado (PostgreSQL)
            return self.request.user
    
    @action(detail=False, methods=['post'])
    def upload(self, request):
        """Endpoint para upload de arquivos de dados"""
        serializer = DatasetUploadSerializer(data=request.data)
        if serializer.is_valid():
            file_obj = request.FILES['file']
            name = serializer.validated_data['name']
            description = serializer.validated_data.get('description', '')
            
            # Criar diretório para dados se não existir
            data_dir = os.path.join(settings.MEDIA_ROOT, 'datasets')
            os.makedirs(data_dir, exist_ok=True)
            
            # Salvar arquivo
            file_path = os.path.join(data_dir, file_obj.name)
            with open(file_path, 'wb+') as destination:
                for chunk in file_obj.chunks():
                    destination.write(chunk)
            
            # Analisar arquivo com pandas
            try:
                if file_obj.name.endswith('.csv'):
                    df = pd.read_csv(file_path)
                elif file_obj.name.endswith('.xlsx'):
                    df = pd.read_excel(file_path)
                else:
                    return Response(
                        {'error': 'Formato de arquivo não suportado. Use CSV ou Excel.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                
                # Criar dataset
                dataset = Dataset.objects.create(
                    name=name,
                    description=description,
                    file_path=file_path,
                    file_size=file_obj.size,
                    file_type=file_obj.name.split('.')[-1],
                    columns=list(df.columns),
                    rows_count=len(df),
                    owner=self._get_owner_for_upload()
                )
                
                return Response(
                    DatasetSerializer(dataset).data,
                    status=status.HTTP_201_CREATED
                )
                
            except Exception as e:
                # Remover arquivo se houver erro
                if os.path.exists(file_path):
                    os.remove(file_path)
                return Response(
                    {'error': f'Erro ao processar arquivo: {str(e)}'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def preview(self, request, pk=None):
        """Endpoint para visualizar primeiras linhas do dataset"""
        try:
            dataset = self.get_object()
            if dataset.file_path.endswith('.csv'):
                df = pd.read_csv(dataset.file_path)
            elif dataset.file_path.endswith('.xlsx'):
                df = pd.read_excel(dataset.file_path)
            else:
                return Response(
                    {'error': 'Formato não suportado'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Retornar primeiras 10 linhas
            preview_data = df.head(10).to_dict('records')
            return Response({
                'columns': dataset.columns,
                'total_rows': dataset.rows_count,
                'preview': preview_data
            })
            
        except Exception as e:
            return Response(
                {'error': f'Erro ao ler dataset: {str(e)}'},
                status=status.HTTP_400_BAD_REQUEST
            )


class DashboardViewSet(viewsets.ModelViewSet):
    """ViewSet para gerenciar dashboards"""
    queryset = Dashboard.objects.all()
    serializer_class = DashboardSerializer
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
    
    def perform_create(self, serializer):
        """Salva o dashboard com usuário apropriado"""
        from django.db import connection
        
        # Se estiver usando SQLite e não houver usuário autenticado
        if 'sqlite3' in connection.settings_dict['ENGINE'] and not self.request.user.is_authenticated:
            # Criar ou obter usuário padrão para desenvolvimento
            from django.contrib.auth.models import User
            user, created = User.objects.get_or_create(
                username='dev_user',
                defaults={
                    'email': 'dev@example.com',
                    'first_name': 'Desenvolvimento',
                    'last_name': 'Usuário'
                }
            )
            serializer.save(owner=user)
        else:
            # Usar usuário autenticado (PostgreSQL)
            serializer.save(owner=self.request.user)
    
    def get_queryset(self):
        """Retorna queryset baseado no banco de dados"""
        from django.db import connection
        
        # Se estiver usando SQLite, mostrar todos os dashboards
        if 'sqlite3' in connection.settings_dict['ENGINE']:
            return Dashboard.objects.all()
        else:
            # Se estiver usando PostgreSQL, filtrar por usuário
            return Dashboard.objects.filter(owner=self.request.user)


class WidgetViewSet(viewsets.ModelViewSet):
    """ViewSet para gerenciar widgets"""
    queryset = Widget.objects.all()
    serializer_class = WidgetSerializer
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
    
    def get_queryset(self):
        """Retorna queryset baseado no banco de dados"""
        from django.db import connection
        
        # Se estiver usando SQLite, mostrar todos os widgets
        if 'sqlite3' in connection.settings_dict['ENGINE']:
            return Widget.objects.all()
        else:
            # Se estiver usando PostgreSQL, filtrar por usuário
            return Widget.objects.filter(dashboard__owner=self.request.user)


class AnalysisResultViewSet(viewsets.ModelViewSet):
    """ViewSet para gerenciar resultados de análise"""
    queryset = AnalysisResult.objects.all()
    serializer_class = AnalysisResultSerializer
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
    
    def perform_create(self, serializer):
        """Salva o resultado com usuário apropriado"""
        from django.db import connection
        
        # Se estiver usando SQLite e não houver usuário autenticado
        if 'sqlite3' in connection.settings_dict['ENGINE'] and not self.request.user.is_authenticated:
            # Criar ou obter usuário padrão para desenvolvimento
            user, created = User.objects.get_or_create(
                username='dev_user',
                defaults={
                    'email': 'dev@example.com',
                    'first_name': 'Desenvolvimento',
                    'last_name': 'Usuário'
                }
            )
            serializer.save(owner=user)
        else:
            # Usar usuário autenticado (PostgreSQL)
            serializer.save(owner=self.request.user)
    
    def get_queryset(self):
        """Retorna queryset baseado no banco de dados"""
        from django.db import connection
        
        # Se estiver usando SQLite, mostrar todos os resultados
        if 'sqlite3' in connection.settings_dict['ENGINE']:
            return AnalysisResult.objects.all()
        else:
            # Se estiver usando PostgreSQL, filtrar por usuário
            return AnalysisResult.objects.filter(owner=self.request.user)
