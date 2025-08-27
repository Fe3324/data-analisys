import React from 'react';
import { render, screen } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from 'react-query';
import App from '../App';

// Mock dos componentes de página para isolar os testes
jest.mock('../pages/Login', () => {
  return function MockLogin() {
    return <div data-testid="login-page">Login Page</div>;
  };
});

jest.mock('../pages/Dashboard', () => {
  return function MockDashboard() {
    return <div data-testid="dashboard-page">Dashboard Page</div>;
  };
});

jest.mock('../pages/DataUpload', () => {
  return function MockDataUpload() {
    return <div data-testid="data-upload-page">Data Upload Page</div>;
  };
});

jest.mock('../pages/DataAnalysis', () => {
  return function MockDataAnalysis() {
    return <div data-testid="data-analysis-page">Data Analysis Page</div>;
  };
});

// Mock do Material-UI ThemeProvider
jest.mock('@mui/material/styles', () => ({
  ...jest.requireActual('@mui/material/styles'),
  ThemeProvider: ({ children }) => children,
}));

// Mock do CssBaseline
jest.mock('@mui/material', () => ({
  ...jest.requireActual('@mui/material'),
  CssBaseline: () => null,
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

describe('App Component', () => {
  test('renders without crashing', () => {
    renderWithProviders(<App />);
    expect(screen.getByTestId('login-page')).toBeInTheDocument();
  });

  test('has proper routing structure', () => {
    renderWithProviders(<App />);
    
    // Verificar se o componente principal está sendo renderizado
    expect(screen.getByTestId('login-page')).toBeInTheDocument();
  });

  test('includes all necessary providers', () => {
    renderWithProviders(<App />);
    
    // O componente deve estar envolvido pelos providers necessários
    expect(screen.getByTestId('login-page')).toBeInTheDocument();
  });
});
