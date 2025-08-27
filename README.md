# Projeto de Análise de Dados e Dashboards

## Descrição
Sistema completo para análise de dados e criação de dashboards interativos usando Django (backend) e React (frontend).

## Estrutura do Projeto
```
phyton/
├── backend/          # Aplicação Django
├── frontend/         # Aplicação React
├── data/            # Dados e datasets
├── notebooks/       # Jupyter notebooks para análise
└── docs/           # Documentação
```

## Tecnologias Utilizadas
- **Backend**: Django 4.2, Django REST Framework
- **Frontend**: React 18, Chart.js, Material-UI
- **Análise de Dados**: Pandas, NumPy, Matplotlib, Seaborn, Plotly
- **Machine Learning**: Scikit-learn
- **Banco de Dados**: PostgreSQL
- **Cache**: Redis
- **Tarefas Assíncronas**: Celery

## Instalação e Configuração

### Backend (Django)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
pip install -r ../requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend (React)
```bash
cd frontend
npm install
npm start
```

## Funcionalidades
- Upload e processamento de dados
- Análise estatística automática
- Criação de dashboards personalizados
- Visualizações interativas
- Relatórios automatizados
- API REST para integração
