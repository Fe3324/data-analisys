import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from 'react-query';
import { BrowserRouter } from 'react-router-dom';
import Dashboard from '../pages/Dashboard';

// Mock do react-query
jest.mock('react-query', () => ({
  ...jest.requireActual('react-query'),
  useQuery: jest.fn(),
}));

// Mock dos componentes de gráfico
jest.mock('recharts', () => ({
  LineChart: ({ children }) => <div data-testid="line-chart">{children}</div>,
  Line: () => <div data-testid="line">Line</div>,
  XAxis: () => <div data-testid="x-axis">XAxis</div>,
  YAxis: () => <div data-testid="y-axis">YAxis</div>,
  CartesianGrid: () => <div data-testid="cartesian-grid">CartesianGrid</div>,
  Tooltip: () => <div data-testid="tooltip">Tooltip</div>,
  PieChart: ({ children }) => <div data-testid="pie-chart">{children}</div>,
  Pie: () => <div data-testid="pie">Pie</div>,
  Cell: () => <div data-testid="cell">Cell</div>,
  BarChart: ({ children }) => <div data-testid="bar-chart">{children}</div>,
  Bar: () => <div data-testid="bar">Bar</div>,
}));

// Mock do Material-UI
jest.mock('@mui/material', () => ({
  ...jest.requireActual('@mui/material'),
  Card: ({ children, ...props }) => <div data-testid="card" {...props}>{children}</div>,
  CardContent: ({ children }) => <div data-testid="card-content">{children}</div>,
  Typography: ({ children, variant, ...props }) => (
    <div data-testid={`typography-${variant}`} {...props}>{children}</div>
  ),
  Grid: ({ children, ...props }) => <div data-testid="grid" {...props}>{children}</div>,
  List: ({ children }) => <ul data-testid="list">{children}</ul>,
  ListItem: ({ children }) => <li data-testid="list-item">{children}</li>,
  ListItemText: ({ primary, secondary }) => (
    <div data-testid="list-item-text">
      <span data-testid="primary">{primary}</span>
      <span data-testid="secondary">{secondary}</span>
    </div>
  ),
}));

// Mock do serviço de API
jest.mock('../services/api', () => ({
  getDatasets: jest.fn(),
  getDashboards: jest.fn(),
  getWidgets: jest.fn(),
}));

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: false,
    },
  },
});

const renderWithProviders = (component) => {
  return render(
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        {component}
      </BrowserRouter>
    </QueryClientProvider>
  );
};

describe('Dashboard Component', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders dashboard title', () => {
    renderWithProviders(<Dashboard />);
    expect(screen.getByTestId('typography-h4')).toBeInTheDocument();
  });

  test('renders statistics cards', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se os cards de estatísticas estão sendo renderizados
    const cards = screen.getAllByTestId('card');
    expect(cards.length).toBeGreaterThan(0);
  });

  test('renders charts section', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se os gráficos estão sendo renderizados
    expect(screen.getByTestId('line-chart')).toBeInTheDocument();
    expect(screen.getByTestId('pie-chart')).toBeInTheDocument();
    expect(screen.getByTestId('bar-chart')).toBeInTheDocument();
  });

  test('renders recent datasets section', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se a seção de datasets recentes está sendo renderizada
    expect(screen.getByTestId('typography-h6')).toBeInTheDocument();
  });

  test('displays loading state', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se o estado de carregamento está sendo exibido
    expect(screen.getByTestId('typography-body1')).toBeInTheDocument();
  });

  test('renders all chart types', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se todos os tipos de gráfico estão sendo renderizados
    expect(screen.getByTestId('line-chart')).toBeInTheDocument();
    expect(screen.getByTestId('pie-chart')).toBeInTheDocument();
    expect(screen.getByTestId('bar-chart')).toBeInTheDocument();
  });

  test('has proper grid layout', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se o layout de grid está sendo usado
    const grids = screen.getAllByTestId('grid');
    expect(grids.length).toBeGreaterThan(0);
  });

  test('displays chart titles', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se os títulos dos gráficos estão sendo exibidos
    const typographies = screen.getAllByTestId('typography-h6');
    expect(typographies.length).toBeGreaterThan(0);
  });

  test('renders list components', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se os componentes de lista estão sendo renderizados
    expect(screen.getByTestId('list')).toBeInTheDocument();
  });

  test('has responsive design elements', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se os elementos responsivos estão presentes
    const grids = screen.getAllByTestId('grid');
    expect(grids.length).toBeGreaterThan(0);
  });

  test('displays proper content structure', () => {
    renderWithProviders(<Dashboard />);
    
    // Verificar se a estrutura de conteúdo está correta
    expect(screen.getByTestId('card-content')).toBeInTheDocument();
  });
});
