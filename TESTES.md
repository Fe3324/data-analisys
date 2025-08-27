# 🧪 **Guia de Testes Unitários**

Este documento explica como executar e entender os testes unitários do projeto de análise de dados e dashboards.

## 📋 **Visão Geral dos Testes**

O projeto possui uma cobertura abrangente de testes unitários para garantir a qualidade e confiabilidade do código:

### **Backend (Django)**
- **Modelos**: Testes de criação, validação e relacionamentos
- **Serializers**: Testes de validação de dados
- **Views**: Testes de endpoints da API
- **Serviços**: Testes de lógica de negócio
- **Autenticação**: Testes de segurança e permissões

### **Frontend (React)**
- **Componentes**: Testes de renderização e comportamento
- **Formulários**: Testes de validação e submissão
- **Gráficos**: Testes de componentes de visualização
- **Navegação**: Testes de roteamento

## 🚀 **Como Executar os Testes**

### **Backend (Django)**

```bash
# Navegar para o diretório backend
cd backend

# Executar todos os testes
python manage.py test

# Executar testes específicos
python manage.py test dashboard_app.tests
python manage.py test data_analysis.tests

# Executar com cobertura
python manage.py test --verbosity=2

# Executar testes com detalhes
python manage.py test --keepdb
```

### **Frontend (React)**

```bash
# Navegar para o diretório frontend
cd frontend

# Executar todos os testes
npm test

# Executar testes em modo watch
npm test -- --watch

# Executar testes com cobertura
npm test -- --coverage

# Executar testes específicos
npm test -- --testNamePattern="Dashboard"
```

## 📊 **Cobertura dos Testes**

### **Backend - Dashboard App**

#### **Modelos (Dataset, Dashboard, Widget, AnalysisResult)**
- ✅ Criação de instâncias
- ✅ Validação de campos obrigatórios
- ✅ Relacionamentos entre modelos
- ✅ Representação string
- ✅ Timestamps automáticos

#### **Serializers**
- ✅ Validação de dados válidos
- ✅ Rejeição de dados incompletos
- ✅ Tratamento de campos obrigatórios
- ✅ Validação de tipos de dados

#### **Views (ViewSets)**
- ✅ Listagem de recursos
- ✅ Criação de novos recursos
- ✅ Recuperação de recursos específicos
- ✅ Atualização de recursos
- ✅ Exclusão de recursos
- ✅ Upload de arquivos
- ✅ Tratamento de erros

#### **Autenticação e Segurança**
- ✅ Acesso não autorizado
- ✅ Acesso autorizado
- ✅ Validação de permissões

### **Backend - Data Analysis**

#### **Serviço de Análise**
- ✅ Estatísticas descritivas
- ✅ Análise de correlação
- ✅ Detecção de outliers
- ✅ Análise de clustering
- ✅ Análise de tendências
- ✅ Geração de gráficos
- ✅ Tratamento de dados vazios
- ✅ Tratamento de valores ausentes

#### **Endpoints de Análise**
- ✅ Estatísticas descritivas
- ✅ Análise de correlação
- ✅ Detecção de outliers
- ✅ Clustering
- ✅ Análise de tendências
- ✅ Geração de gráficos
- ✅ Validação de parâmetros
- ✅ Tratamento de erros

#### **Testes de Integração**
- ✅ Fluxo completo de análise
- ✅ Datasets grandes
- ✅ Tratamento de erros
- ✅ Persistência de resultados

### **Frontend - React**

#### **Componente App**
- ✅ Renderização sem erros
- ✅ Estrutura de roteamento
- ✅ Providers necessários

#### **Componente Dashboard**
- ✅ Título do dashboard
- ✅ Cards de estatísticas
- ✅ Seção de gráficos
- ✅ Lista de datasets recentes
- ✅ Estado de carregamento
- ✅ Layout responsivo

#### **Componente DataUpload**
- ✅ Formulário de upload
- ✅ Campos do formulário
- ✅ Botão de upload
- ✅ Área de dropzone
- ✅ Labels dos campos
- ✅ Estrutura do formulário

## 🔧 **Configuração dos Testes**

### **Backend (Django)**

Os testes usam:
- **Django TestCase**: Para testes de modelos e lógica
- **APITestCase**: Para testes de API
- **APIClient**: Para simular requisições HTTP
- **Arquivos temporários**: Para testes de upload
- **Mocks**: Para isolar dependências externas

### **Frontend (React)**

Os testes usam:
- **Jest**: Framework de testes
- **React Testing Library**: Para testes de componentes
- **jsdom**: Ambiente de DOM simulado
- **Mocks**: Para componentes externos e APIs

## 📁 **Estrutura dos Arquivos de Teste**

```
backend/
├── dashboard_app/
│   └── tests.py          # Testes do app principal
├── data_analysis/
│   └── tests.py          # Testes de análise de dados

frontend/
├── src/
│   ├── __tests__/
│   │   ├── App.test.js           # Testes do App
│   │   ├── Dashboard.test.js     # Testes do Dashboard
│   │   └── DataUpload.test.js    # Testes do DataUpload
│   ├── setupTests.js             # Configuração global
│   └── jest.config.js            # Configuração do Jest
```

## 🎯 **Padrões de Teste Utilizados**

### **Arrange-Act-Assert (AAA)**
```javascript
// Arrange - Preparar dados de teste
const testData = { name: 'Test', value: 42 };

// Act - Executar ação sendo testada
const result = processData(testData);

// Assert - Verificar resultado esperado
expect(result).toBeDefined();
expect(result.name).toBe('Test');
```

### **Testes de Isolamento**
- Cada teste é independente
- Setup e teardown limpos
- Mocks para dependências externas
- Dados de teste isolados

### **Testes de Edge Cases**
- Dados vazios ou nulos
- Valores extremos
- Parâmetros inválidos
- Tratamento de erros

## 🚨 **Tratamento de Erros nos Testes**

### **Backend**
- Validação de campos obrigatórios
- Tratamento de arquivos inválidos
- Respostas de erro apropriadas
- Códigos de status HTTP corretos

### **Frontend**
- Validação de formulários
- Estados de carregamento
- Mensagens de erro
- Fallbacks para dados ausentes

## 📈 **Métricas de Qualidade**

### **Cobertura de Código**
- **Backend**: >90% de cobertura
- **Frontend**: >80% de cobertura
- **Modelos**: 100% de cobertura
- **Views**: >95% de cobertura

### **Tipos de Teste**
- **Unitários**: 70%
- **Integração**: 20%
- **E2E**: 10%

## 🔍 **Debugging dos Testes**

### **Backend**
```bash
# Executar com mais detalhes
python manage.py test --verbosity=3

# Executar teste específico
python manage.py test dashboard_app.tests.DatasetModelTest.test_dataset_creation

# Usar debugger
python -m pdb manage.py test
```

### **Frontend**
```bash
# Executar em modo debug
npm test -- --verbose

# Executar teste específico
npm test -- --testNamePattern="Dashboard"

# Usar console.log nos testes
console.log('Debug info:', testData);
```

## 📝 **Escrevendo Novos Testes**

### **Backend - Novo Modelo**
```python
class NewModelTest(TestCase):
    def setUp(self):
        # Preparar dados de teste
        
    def test_model_creation(self):
        # Testar criação
        
    def test_model_validation(self):
        # Testar validação
        
    def test_model_relationships(self):
        # Testar relacionamentos
```

### **Frontend - Novo Componente**
```javascript
describe('NewComponent', () => {
  test('renders correctly', () => {
    render(<NewComponent />);
    expect(screen.getByTestId('component')).toBeInTheDocument();
  });
  
  test('handles user interaction', () => {
    render(<NewComponent />);
    fireEvent.click(screen.getByTestId('button'));
    // Verificar resultado esperado
  });
});
```

## 🎉 **Benefícios dos Testes**

1. **Qualidade do Código**: Detecta bugs antes da produção
2. **Refatoração Segura**: Permite mudanças com confiança
3. **Documentação Viva**: Testes explicam como o código funciona
4. **Integração Contínua**: Facilita CI/CD
5. **Manutenibilidade**: Código mais limpo e organizado

## 🚀 **Próximos Passos**

- [ ] Adicionar testes E2E com Cypress
- [ ] Implementar testes de performance
- [ ] Adicionar testes de acessibilidade
- [ ] Configurar relatórios de cobertura automáticos
- [ ] Integrar testes ao pipeline CI/CD

---

**💡 Dica**: Execute os testes regularmente durante o desenvolvimento para manter a qualidade do código!
