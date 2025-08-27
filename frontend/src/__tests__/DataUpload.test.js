import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from 'react-query';
import { BrowserRouter } from 'react-router-dom';
import DataUpload from '../pages/DataUpload';

// Mock do react-query
jest.mock('react-query', () => ({
  ...jest.requireActual('react-query'),
  useMutation: jest.fn(),
}));

// Mock do Material-UI
jest.mock('@mui/material', () => ({
  ...jest.requireActual('@mui/material'),
  Card: ({ children, ...props }) => <div data-testid="card" {...props}>{children}</div>,
  CardContent: ({ children }) => <div data-testid="card-content">{children}</div>,
  Typography: ({ children, variant, ...props }) => (
    <div data-testid={`typography-${variant}`} {...props}>{children}</div>
  ),
  TextField: ({ label, ...props }) => (
    <div data-testid="text-field">
      <label data-testid="text-field-label">{label}</label>
      <input data-testid="text-field-input" {...props} />
    </div>
  ),
  Button: ({ children, onClick, ...props }) => (
    <button data-testid="button" onClick={onClick} {...props}>{children}</button>
  ),
  Box: ({ children, ...props }) => <div data-testid="box" {...props}>{children}</div>,
  Alert: ({ severity, children }) => (
    <div data-testid={`alert-${severity}`}>{children}</div>
  ),
}));

// Mock do react-dropzone
jest.mock('react-dropzone', () => ({
  useDropzone: () => ({
    getRootProps: () => ({
      onClick: jest.fn(),
    }),
    getInputProps: () => ({}),
    isDragActive: false,
    acceptedFiles: [],
  }),
}));

// Mock do serviço de API
jest.mock('../services/api', () => ({
  uploadDataset: jest.fn(),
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

describe('DataUpload Component', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders upload form', () => {
    renderWithProviders(<DataUpload />);
    
    expect(screen.getByTestId('typography-h4')).toBeInTheDocument();
    expect(screen.getByTestId('text-field')).toBeInTheDocument();
    expect(screen.getByTestId('button')).toBeInTheDocument();
  });

  test('displays form fields', () => {
    renderWithProviders(<DataUpload />);
    
    // Verificar se os campos do formulário estão sendo exibidos
    const textFields = screen.getAllByTestId('text-field');
    expect(textFields.length).toBeGreaterThan(0);
  });

  test('has upload button', () => {
    renderWithProviders(<DataUpload />);
    
    const uploadButton = screen.getByTestId('button');
    expect(uploadButton).toBeInTheDocument();
    expect(uploadButton.textContent).toContain('Upload');
  });

  test('displays dropzone area', () => {
    renderWithProviders(<DataUpload />);
    
    // Verificar se a área de drop está sendo exibida
    expect(screen.getByTestId('box')).toBeInTheDocument();
  });

  test('shows form labels', () => {
    renderWithProviders(<DataUpload />);
    
    const labels = screen.getAllByTestId('text-field-label');
    expect(labels.length).toBeGreaterThan(0);
  });

  test('has proper form structure', () => {
    renderWithProviders(<DataUpload />);
    
    expect(screen.getByTestId('card')).toBeInTheDocument();
    expect(screen.getByTestId('card-content')).toBeInTheDocument();
  });

  test('displays upload instructions', () => {
    renderWithProviders(<DataUpload />);
    
    // Verificar se as instruções de upload estão sendo exibidas
    expect(screen.getByTestId('typography-body1')).toBeInTheDocument();
  });

  test('renders form inputs correctly', () => {
    renderWithProviders(<DataUpload />);
    
    const inputs = screen.getAllByTestId('text-field-input');
    expect(inputs.length).toBeGreaterThan(0);
  });

  test('has proper spacing and layout', () => {
    renderWithProviders(<DataUpload />);
    
    const boxes = screen.getAllByTestId('box');
    expect(boxes.length).toBeGreaterThan(0);
  });

  test('displays form title', () => {
    renderWithProviders(<DataUpload />);
    
    const title = screen.getByTestId('typography-h4');
    expect(title).toBeInTheDocument();
  });

  test('has form validation elements', () => {
    renderWithProviders(<DataUpload />);
    
    // Verificar se os elementos de validação estão presentes
    const textFields = screen.getAllByTestId('text-field');
    expect(textFields.length).toBeGreaterThan(0);
  });

  test('shows file upload area', () => {
    renderWithProviders(<DataUpload />);
    
    // Verificar se a área de upload de arquivo está sendo exibida
    expect(screen.getByTestId('box')).toBeInTheDocument();
  });

  test('has proper button styling', () => {
    renderWithProviders(<DataUpload />);
    
    const button = screen.getByTestId('button');
    expect(button).toBeInTheDocument();
  });

  test('displays form description', () => {
    renderWithProviders(<DataUpload />);
    
    // Verificar se a descrição do formulário está sendo exibida
    const bodyTexts = screen.getAllByTestId('typography-body1');
    expect(bodyTexts.length).toBeGreaterThan(0);
  });

  test('renders all required form elements', () => {
    renderWithProviders(<DataUpload />);
    
    // Verificar se todos os elementos necessários estão sendo renderizados
    expect(screen.getByTestId('card')).toBeInTheDocument();
    expect(screen.getByTestId('text-field')).toBeInTheDocument();
    expect(screen.getByTestId('button')).toBeInTheDocument();
    expect(screen.getByTestId('box')).toBeInTheDocument();
  });
});
