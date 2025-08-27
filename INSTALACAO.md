# Guia de Instalação e Configuração

## Pré-requisitos

- Python 3.8 ou superior
- Node.js 16 ou superior
- npm ou yarn
- Git

## 🎯 **Sistema Automático de Banco de Dados**

### **✨ Funcionalidade Inteligente**
O projeto agora detecta automaticamente qual banco usar:

- **🟢 PostgreSQL configurado** → Usa PostgreSQL (recomendado para produção)
- **🟡 Sem configuração** → Usa SQLite automaticamente (desenvolvimento)
- **🔴 PostgreSQL falha** → Fallback automático para SQLite

### **📋 Como Funciona**
1. **Sem arquivo .env** → SQLite (funciona imediatamente)
2. **Com arquivo .env** → Tenta PostgreSQL, se falhar usa SQLite
3. **Zero configuração** → Projeto funciona "out of the box"

### **🚀 Vantagens**
- ✅ **Funciona imediatamente** sem configuração
- ✅ **Upgrade automático** para PostgreSQL quando configurado
- ✅ **Fallback inteligente** em caso de problemas
- ✅ **Desenvolvimento rápido** com SQLite
- ✅ **Produção robusta** com PostgreSQL

## Instalação Passo a Passo

### 1. Clone do Repositório

```bash
git clone <url-do-repositorio>
cd phyton
```

### 2. Configuração do Backend (Django)

#### 2.1 Criar ambiente virtual

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

#### 2.2 Instalar dependências

```bash
pip install -r ../requirements.txt
```

#### 2.3 Configurar variáveis de ambiente

Copie o arquivo `env_example.txt` para `.env` e configure:

```bash
cp env_example.txt .env
# Edite o arquivo .env com suas configurações
```

#### 2.4 Executar migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

#### 2.5 Criar superusuário (opcional)

```bash
python manage.py createsuperuser
```

#### 2.6 Executar o servidor

```bash
python manage.py runserver
```

O backend estará disponível em: http://localhost:8000

### 3. Configuração do Frontend (React)

#### 3.1 Instalar dependências

```bash
cd ../frontend
npm install
```

#### 3.2 Executar o servidor de desenvolvimento

```bash
npm start
```

O frontend estará disponível em: http://localhost:3000

### 4. Configuração do Banco de Dados (Opcional)

**💡 O sistema funciona automaticamente com SQLite!**

Por padrão, o sistema usa SQLite e funciona imediatamente. Para usar PostgreSQL (recomendado para produção):

#### 4.1 Instalar PostgreSQL

- **Windows**: Baixe do site oficial
- **Linux**: `sudo apt-get install postgresql postgresql-contrib`
- **Mac**: `brew install postgresql`

#### 4.2 Configurar no Django

**Opção A: Usar arquivo de exemplo (Recomendado)**

```bash
# Copiar o arquivo de exemplo
cp env_postgresql_exemplo.txt .env

# Editar o arquivo .env com suas configurações reais
# O sistema detectará automaticamente e usará PostgreSQL
```

**Opção B: Configuração manual**

Edite `backend/dashboard_project/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'dashboard_db',
        'USER': 'dashboard_user',
        'PASSWORD': 'dashboard_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 5. Configuração do Redis (Opcional)

Para funcionalidades de cache e tarefas assíncronas:

#### 5.1 Instalar Redis

- **Windows**: Use WSL ou Docker
- **Linux**: `sudo apt-get install redis-server`
- **Mac**: `brew install redis`

#### 5.2 Configurar no Django

Edite `backend/dashboard_project/settings.py`:

```python
CELERY_BROKER_URL = 'redis://localhost:6379/0'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'
```

### 6. Usando Docker (Alternativa)

Se preferir usar Docker:

```bash
# Construir e executar todos os serviços
docker-compose up --build

# Executar em background
docker-compose up -d

# Parar serviços
docker-compose down
```

## Estrutura do Projeto

```
phyton/
├── backend/                 # Aplicação Django
│   ├── dashboard_project/   # Configurações do projeto
│   ├── dashboard_app/       # App principal
│   ├── data_analysis/       # App de análise
│   └── manage.py
├── frontend/                # Aplicação React
│   ├── src/
│   │   ├── components/      # Componentes reutilizáveis
│   │   ├── pages/          # Páginas da aplicação
│   │   └── services/       # Serviços de API
│   └── package.json
├── data/                    # Arquivos de dados
├── notebooks/               # Jupyter notebooks
└── docs/                    # Documentação
```

## Funcionalidades Principais

### Backend (Django)
- **API REST** para gerenciamento de datasets
- **Upload de arquivos** (CSV, Excel)
- **Análise de dados** com pandas e scikit-learn
- **Geração de gráficos** com plotly
- **Sistema de usuários** e autenticação
- **Tarefas assíncronas** com Celery

### Frontend (React)
- **Dashboard interativo** com gráficos
- **Upload de dados** com drag & drop
- **Análise de dados** em tempo real
- **Interface responsiva** com Material-UI
- **Gráficos interativos** com Recharts

## Primeiros Passos

1. **Acesse o sistema**: http://localhost:3000
2. **Faça login**: Use admin/admin (demo)
3. **Faça upload de dados**: Use arquivos CSV ou Excel
4. **Explore as análises**: Teste diferentes tipos de análise
5. **Crie dashboards**: Personalize visualizações

## Exemplo de Uso

### Upload de Dataset

1. Vá para "Upload de Dados"
2. Arraste um arquivo CSV ou Excel
3. Preencha nome e descrição
4. Clique em "Fazer Upload"

### Análise de Dados

1. Vá para "Análise de Dados"
2. Selecione um dataset
3. Escolha os tipos de análise
4. Configure parâmetros
5. Execute a análise
6. Visualize os resultados

### Dashboard

1. O dashboard principal mostra estatísticas
2. Gráficos são atualizados automaticamente
3. Use filtros para explorar dados
4. Exporte resultados quando necessário

## Solução de Problemas

### Erro de Dependências Python

```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Erro de Dependências Node.js

```bash
rm -rf node_modules package-lock.json
npm install
```

### Erro de Banco de Dados

```bash
python manage.py makemigrations
python manage.py migrate
```

### Erro de CORS

Verifique se o frontend está rodando na porta 3000 e se as configurações CORS estão corretas no Django.

### Erro de Upload

Verifique se o diretório `media/` existe e tem permissões de escrita.

## Configuração de Produção

### Django

1. Configure `DEBUG=False`
2. Use variáveis de ambiente para configurações sensíveis
3. Configure um servidor WSGI (Gunicorn)
4. Use um servidor web (Nginx)

### React

1. Execute `npm run build`
2. Sirva os arquivos estáticos
3. Configure proxy reverso se necessário

### Banco de Dados

1. Use PostgreSQL em produção
2. Configure backups automáticos
3. Monitore performance

## Suporte

Para dúvidas ou problemas:

1. Verifique a documentação
2. Consulte os logs do sistema
3. Abra uma issue no repositório
4. Entre em contato com a equipe

## Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para detalhes.
