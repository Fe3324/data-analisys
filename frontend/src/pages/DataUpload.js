import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import {
  Box,
  Typography,
  Card,
  CardContent,
  Button,
  TextField,
  Grid,
  Chip,
  LinearProgress,
  Alert,
  Paper,
} from '@mui/material';
import {
  CloudUpload as UploadIcon,
  Description as FileIcon,
  CheckCircle as SuccessIcon,
  Error as ErrorIcon,
} from '@mui/icons-material';
import { useMutation, useQueryClient } from 'react-query';
import { uploadDataset } from '../services/api';

function DataUpload() {
  const [files, setFiles] = useState([]);
  const [datasetName, setDatasetName] = useState('');
  const [datasetDescription, setDatasetDescription] = useState('');
  const [uploadStatus, setUploadStatus] = useState({});
  
  const queryClient = useQueryClient();
  
  const uploadMutation = useMutation(uploadDataset, {
    onSuccess: () => {
      queryClient.invalidateQueries('datasets');
      setUploadStatus({ type: 'success', message: 'Dataset carregado com sucesso!' });
      setFiles([]);
      setDatasetName('');
      setDatasetDescription('');
    },
    onError: (error) => {
      setUploadStatus({ 
        type: 'error', 
        message: `Erro no upload: ${error.response?.data?.error || error.message}` 
      });
    },
  });

  const onDrop = useCallback((acceptedFiles) => {
    setFiles(acceptedFiles);
    if (acceptedFiles.length > 0 && !datasetName) {
      setDatasetName(acceptedFiles[0].name.replace(/\.[^/.]+$/, ''));
    }
  }, [datasetName]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'text/csv': ['.csv'],
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
      'application/vnd.ms-excel': ['.xls'],
    },
    multiple: false,
  });

  const handleUpload = async () => {
    if (files.length === 0 || !datasetName.trim()) {
      setUploadStatus({ 
        type: 'error', 
        message: 'Por favor, selecione um arquivo e forneça um nome para o dataset.' 
      });
      return;
    }

    const formData = new FormData();
    formData.append('file', files[0]);
    formData.append('name', datasetName);
    if (datasetDescription.trim()) {
      formData.append('description', datasetDescription);
    }

    uploadMutation.mutate(formData);
  };

  const formatFileSize = (bytes) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  const getFileIcon = (fileName) => {
    if (fileName.endsWith('.csv')) return '📊';
    if (fileName.endsWith('.xlsx') || fileName.endsWith('.xls')) return '📈';
    return '📄';
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Upload de Dados
      </Typography>
      
      <Typography variant="body1" color="textSecondary" paragraph>
        Faça upload de arquivos CSV ou Excel para análise. Os arquivos serão processados e 
        estarão disponíveis para criação de dashboards e análises.
      </Typography>

      {/* Área de Drop */}
      <Paper
        {...getRootProps()}
        sx={{
          border: '2px dashed',
          borderColor: isDragActive ? 'primary.main' : 'grey.300',
          borderRadius: 2,
          p: 4,
          textAlign: 'center',
          cursor: 'pointer',
          backgroundColor: isDragActive ? 'action.hover' : 'background.paper',
          transition: 'all 0.2s ease',
          '&:hover': {
            borderColor: 'primary.main',
            backgroundColor: 'action.hover',
          },
        }}
      >
        <input {...getInputProps()} />
        <UploadIcon sx={{ fontSize: 48, color: 'primary.main', mb: 2 }} />
        <Typography variant="h6" gutterBottom>
          {isDragActive ? 'Solte o arquivo aqui' : 'Arraste e solte arquivos aqui'}
        </Typography>
        <Typography variant="body2" color="textSecondary">
          ou clique para selecionar arquivos
        </Typography>
        <Typography variant="caption" display="block" sx={{ mt: 1 }}>
          Formatos suportados: CSV, Excel (.xlsx, .xls)
        </Typography>
      </Paper>

      {/* Arquivos selecionados */}
      {files.length > 0 && (
        <Box sx={{ mt: 3 }}>
          <Typography variant="h6" gutterBottom>
            Arquivo Selecionado
          </Typography>
          <Card>
            <CardContent>
              <Grid container spacing={2} alignItems="center">
                <Grid item>
                  <Typography variant="h3">
                    {getFileIcon(files[0].name)}
                  </Typography>
                </Grid>
                <Grid item xs>
                  <Typography variant="h6">
                    {files[0].name}
                  </Typography>
                  <Typography variant="body2" color="textSecondary">
                    {formatFileSize(files[0].size)}
                  </Typography>
                </Grid>
                <Grid item>
                  <Chip 
                    label={files[0].name.split('.').pop().toUpperCase()} 
                    color="primary" 
                    variant="outlined" 
                  />
                </Grid>
              </Grid>
            </CardContent>
          </Card>
        </Box>
      )}

      {/* Formulário de informações */}
      {files.length > 0 && (
        <Box sx={{ mt: 3 }}>
          <Typography variant="h6" gutterBottom>
            Informações do Dataset
          </Typography>
          <Grid container spacing={3}>
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                label="Nome do Dataset"
                value={datasetName}
                onChange={(e) => setDatasetName(e.target.value)}
                placeholder="Digite um nome descritivo"
                required
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                label="Descrição (opcional)"
                value={datasetDescription}
                onChange={(e) => setDatasetDescription(e.target.value)}
                placeholder="Descreva o conteúdo do dataset"
                multiline
                rows={2}
              />
            </Grid>
          </Grid>
        </Box>
      )}

      {/* Botão de upload */}
      {files.length > 0 && (
        <Box sx={{ mt: 3, display: 'flex', gap: 2 }}>
          <Button
            variant="contained"
            size="large"
            onClick={handleUpload}
            disabled={uploadMutation.isLoading || !datasetName.trim()}
            startIcon={<UploadIcon />}
          >
            {uploadMutation.isLoading ? 'Fazendo Upload...' : 'Fazer Upload'}
          </Button>
          
          <Button
            variant="outlined"
            onClick={() => {
              setFiles([]);
              setDatasetName('');
              setDatasetDescription('');
              setUploadStatus({});
            }}
          >
            Limpar
          </Button>
        </Box>
      )}

      {/* Progresso do upload */}
      {uploadMutation.isLoading && (
        <Box sx={{ mt: 3 }}>
          <Typography variant="body2" gutterBottom>
            Processando arquivo...
          </Typography>
          <LinearProgress />
        </Box>
      )}

      {/* Status do upload */}
      {uploadStatus.type && (
        <Box sx={{ mt: 3 }}>
          <Alert 
            severity={uploadStatus.type} 
            icon={uploadStatus.type === 'success' ? <SuccessIcon /> : <ErrorIcon />}
            onClose={() => setUploadStatus({})}
          >
            {uploadStatus.message}
          </Alert>
        </Box>
      )}

      {/* Dicas */}
      <Box sx={{ mt: 4 }}>
        <Typography variant="h6" gutterBottom>
          Dicas para Upload
        </Typography>
        <Grid container spacing={2}>
          <Grid item xs={12} md={6}>
            <Card variant="outlined">
              <CardContent>
                <Typography variant="subtitle1" gutterBottom>
                  📊 Formato CSV
                </Typography>
                <Typography variant="body2" color="textSecondary">
                  Use vírgulas como separadores e certifique-se de que a primeira linha 
                  contenha os nomes das colunas.
                </Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={6}>
            <Card variant="outlined">
              <CardContent>
                <Typography variant="subtitle1" gutterBottom>
                  📈 Formato Excel
                </Typography>
                <Typography variant="body2" color="textSecondary">
                  Suporta arquivos .xlsx e .xls. A primeira linha deve conter os 
                  cabeçalhos das colunas.
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      </Box>
    </Box>
  );
}

export default DataUpload;
