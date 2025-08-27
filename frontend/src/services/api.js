import axios from 'axios';

// Configuração base do axios
const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor para adicionar token de autenticação
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Interceptor para tratamento de erros
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('isAuthenticated');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Serviços de Datasets
export const getDatasets = async () => {
  const response = await api.get('/datasets/');
  return response.data;
};

export const getDataset = async (id) => {
  const response = await api.get(`/datasets/${id}/`);
  return response.data;
};

export const uploadDataset = async (formData) => {
  const response = await api.post('/datasets/upload/', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

export const deleteDataset = async (id) => {
  const response = await api.delete(`/datasets/${id}/`);
  return response.data;
};

export const previewDataset = async (id) => {
  const response = await api.get(`/datasets/${id}/preview/`);
  return response.data;
};

// Serviços de Dashboards
export const getDashboards = async () => {
  const response = await api.get('/dashboards/');
  return response.data;
};

export const getDashboard = async (id) => {
  const response = await api.get(`/dashboards/${id}/`);
  return response.data;
};

export const createDashboard = async (dashboardData) => {
  const response = await api.post('/dashboards/', dashboardData);
  return response.data;
};

export const updateDashboard = async (id, dashboardData) => {
  const response = await api.put(`/dashboards/${id}/`, dashboardData);
  return response.data;
};

export const deleteDashboard = async (id) => {
  const response = await api.delete(`/dashboards/${id}/`);
  return response.data;
};

// Serviços de Widgets
export const getWidgets = async () => {
  const response = await api.get('/widgets/');
  return response.data;
};

export const getWidget = async (id) => {
  const response = await api.get(`/widgets/${id}/`);
  return response.data;
};

export const createWidget = async (widgetData) => {
  const response = await api.post('/widgets/', widgetData);
  return response.data;
};

export const updateWidget = async (id, widgetData) => {
  const response = await api.put(`/widgets/${id}/`, widgetData);
  return response.data;
};

export const deleteWidget = async (id) => {
  const response = await api.delete(`/widgets/${id}/`);
  return response.data;
};

// Serviços de Análise de Dados
export const analyzeDataset = async (analysisData) => {
  const response = await api.post('/analysis/analyze_dataset/', analysisData);
  return response.data;
};

export const getDescriptiveStatistics = async (datasetId) => {
  const response = await api.post('/analysis/descriptive_statistics/', {
    dataset_id: datasetId,
  });
  return response.data;
};

export const getCorrelationAnalysis = async (datasetId) => {
  const response = await api.post('/analysis/correlation_analysis/', {
    dataset_id: datasetId,
  });
  return response.data;
};

export const getOutlierDetection = async (datasetId, method = 'iqr') => {
  const response = await api.post('/analysis/outlier_detection/', {
    dataset_id: datasetId,
    method,
  });
  return response.data;
};

export const getClusteringAnalysis = async (datasetId, nClusters = 3) => {
  const response = await api.post('/analysis/clustering_analysis/', {
    dataset_id: datasetId,
    n_clusters: nClusters,
  });
  return response.data;
};

export const getTrendAnalysis = async (datasetId, dateColumn) => {
  const response = await api.post('/analysis/trend_analysis/', {
    dataset_id: datasetId,
    date_column: dateColumn,
  });
  return response.data;
};

export const generateCharts = async (datasetId, chartType = 'histogram', columns = null) => {
  const response = await api.post('/analysis/generate_charts/', {
    dataset_id: datasetId,
    chart_type: chartType,
    columns,
  });
  return response.data;
};

// Serviços de Resultados de Análise
export const getAnalysisResults = async () => {
  const response = await api.get('/analysis-results/');
  return response.data;
};

export const getAnalysisResult = async (id) => {
  const response = await api.get(`/analysis-results/${id}/`);
  return response.data;
};

export const createAnalysisResult = async (resultData) => {
  const response = await api.post('/analysis-results/', resultData);
  return response.data;
};

export const deleteAnalysisResult = async (id) => {
  const response = await api.delete(`/analysis-results/${id}/`);
  return response.data;
};

// Serviços de Autenticação
export const login = async (credentials) => {
  const response = await api.post('/auth/login/', credentials);
  return response.data;
};

export const logout = async () => {
  const response = await api.post('/auth/logout/');
  return response.data;
};

export const getCurrentUser = async () => {
  const response = await api.get('/auth/user/');
  return response.data;
};

// Função para verificar se o usuário está autenticado
export const isAuthenticated = () => {
  return localStorage.getItem('isAuthenticated') === 'true';
};

// Função para fazer logout
export const logoutUser = () => {
  localStorage.removeItem('token');
  localStorage.removeItem('isAuthenticated');
  window.location.href = '/login';
};

export default api;
