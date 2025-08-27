import React, { useState } from 'react';
import {
  Box,
  Typography,
  Card,
  CardContent,
  Grid,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  TextField,
  Chip,
  LinearProgress,
  Alert,
  Accordion,
  AccordionSummary,
  AccordionDetails,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
} from '@mui/material';
import {
  ExpandMore as ExpandMoreIcon,
  Analytics as AnalyticsIcon,
  TrendingUp as TrendingIcon,
  ShowChart as ChartIcon,
  DataUsage as DataIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import { getDatasets, analyzeDataset } from '../services/api';

function DataAnalysis() {
  const [selectedDataset, setSelectedDataset] = useState('');
  const [analysisTypes, setAnalysisTypes] = useState([]);
  const [analysisParams, setAnalysisParams] = useState({});
  const [analysisResults, setAnalysisResults] = useState(null);
  
  const queryClient = useQueryClient();
  
  const { data: datasets, isLoading: datasetsLoading } = useQuery('datasets', getDatasets);
  
  // Log temporário para debug
  console.log('DataAnalysis - datasets:', datasets);
  console.log('DataAnalysis - isLoading:', datasetsLoading);
  
  const analysisMutation = useMutation(analyzeDataset, {
    onSuccess: (data) => {
      setAnalysisResults(data);
      queryClient.invalidateQueries('analysis-results');
    },
    onError: (error) => {
      console.error('Erro na análise:', error);
    },
  });

  const handleAnalysisTypeChange = (event) => {
    const value = event.target.value;
    setAnalysisTypes(typeof value === 'string' ? value.split(',') : value);
    
    // Resetar parâmetros quando mudar o tipo de análise
    setAnalysisParams({});
  };

  const handleParamChange = (param, value) => {
    setAnalysisParams(prev => ({
      ...prev,
      [param]: value
    }));
  };

  const handleRunAnalysis = () => {
    if (!selectedDataset || analysisTypes.length === 0) {
      return;
    }

    const params = {
      dataset_id: selectedDataset,
      analysis_types: analysisTypes,
      ...analysisParams
    };

    analysisMutation.mutate(params);
  };

  const renderAnalysisTypeOptions = () => [
    { value: 'descriptive', label: 'Estatística Descritiva', icon: <DataIcon /> },
    { value: 'correlation', label: 'Análise de Correlação', icon: <TrendingIcon /> },
    { value: 'outliers', label: 'Detecção de Outliers', icon: <ChartIcon /> },
    { value: 'clustering', label: 'Análise de Clustering', icon: <AnalyticsIcon /> },
    { value: 'trend', label: 'Análise de Tendência', icon: <TrendingIcon /> },
  ];

  const renderParameterInputs = () => {
    const inputs = [];

    if (analysisTypes.includes('clustering')) {
      inputs.push(
        <Grid item xs={12} md={6} key="n_clusters">
          <TextField
            fullWidth
            label="Número de Clusters"
            type="number"
            value={analysisParams.n_clusters || 3}
            onChange={(e) => handleParamChange('n_clusters', parseInt(e.target.value))}
            inputProps={{ min: 2, max: 10 }}
          />
        </Grid>
      );
    }

    if (analysisTypes.includes('trend')) {
      inputs.push(
        <Grid item xs={12} md={6} key="date_column">
          <FormControl fullWidth>
            <InputLabel>Coluna de Data</InputLabel>
            <Select
              value={analysisParams.date_column || ''}
              label="Coluna de Data"
              onChange={(e) => handleParamChange('date_column', e.target.value)}
            >
                             {selectedDataset && datasets?.results && Array.isArray(datasets.results) ? datasets.results.find(ds => ds.id === selectedDataset)?.columns?.map((col) => (
                 <MenuItem key={col} value={col}>{col}</MenuItem>
               )) : (
                 <MenuItem disabled>Selecione um dataset primeiro</MenuItem>
               )}
            </Select>
          </FormControl>
        </Grid>
      );
    }

    return inputs;
  };

  const renderResults = () => {
    if (!analysisResults) return null;

    return (
      <Box sx={{ mt: 4 }}>
        <Typography variant="h5" gutterBottom>
          Resultados da Análise
        </Typography>
        
        {analysisTypes.map((type) => {
          const result = analysisResults[type];
          if (!result || result.error) return null;

          switch (type) {
            case 'descriptive':
              return (
                <Accordion key={type} defaultExpanded>
                  <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography variant="h6">Estatística Descritiva</Typography>
                  </AccordionSummary>
                  <AccordionDetails>
                    <Grid container spacing={2}>
                      <Grid item xs={12} md={6}>
                        <Typography variant="subtitle1" gutterBottom>
                          Informações Gerais
                        </Typography>
                        <TableContainer component={Paper} variant="outlined">
                          <Table size="small">
                            <TableBody>
                              <TableRow>
                                <TableCell>Total de Linhas</TableCell>
                                <TableCell>{result.total_rows}</TableCell>
                              </TableRow>
                              <TableRow>
                                <TableCell>Total de Colunas</TableCell>
                                <TableCell>{result.total_columns}</TableCell>
                              </TableRow>
                            </TableBody>
                          </Table>
                        </TableContainer>
                      </Grid>
                      <Grid item xs={12} md={6}>
                        <Typography variant="subtitle1" gutterBottom>
                          Valores Nulos
                        </Typography>
                        <TableContainer component={Paper} variant="outlined">
                          <Table size="small">
                            <TableHead>
                              <TableRow>
                                <TableCell>Coluna</TableCell>
                                <TableCell>% Nulos</TableCell>
                              </TableRow>
                            </TableHead>
                            <TableBody>
                              {Object.entries(result.null_percentages || {}).map(([col, percent]) => (
                                <TableRow key={col}>
                                  <TableCell>{col}</TableCell>
                                  <TableCell>{percent.toFixed(2)}%</TableCell>
                                </TableRow>
                              ))}
                            </TableBody>
                          </Table>
                        </TableContainer>
                      </Grid>
                    </Grid>
                  </AccordionDetails>
                </Accordion>
              );

            case 'correlation':
              return (
                <Accordion key={type}>
                  <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography variant="h6">Análise de Correlação</Typography>
                  </AccordionSummary>
                  <AccordionDetails>
                    <Typography variant="subtitle1" gutterBottom>
                      Correlações Fortes (|r| > 0.7)
                    </Typography>
                    <Grid container spacing={1}>
                      {result.strong_correlations?.map((corr, index) => (
                        <Grid item key={index}>
                          <Chip
                            label={`${corr.variable1} ↔ ${corr.variable2}: ${corr.correlation}`}
                            color={Math.abs(corr.correlation) > 0.8 ? 'error' : 'warning'}
                            variant="outlined"
                          />
                        </Grid>
                      ))}
                    </Grid>
                  </AccordionDetails>
                </Accordion>
              );

            case 'outliers':
              return (
                <Accordion key={type}>
                  <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography variant="h6">Detecção de Outliers</Typography>
                  </AccordionSummary>
                  <AccordionDetails>
                    <TableContainer component={Paper} variant="outlined">
                      <Table>
                        <TableHead>
                          <TableRow>
                            <TableCell>Coluna</TableCell>
                            <TableCell>Método</TableCell>
                            <TableCell>Outliers</TableCell>
                            <TableCell>%</TableCell>
                          </TableRow>
                        </TableHead>
                        <TableBody>
                          {Object.entries(result).map(([col, data]) => (
                            <TableRow key={col}>
                              <TableCell>{col}</TableCell>
                              <TableCell>{data.method}</TableCell>
                              <TableCell>{data.outliers_count}</TableCell>
                              <TableCell>{data.outliers_percentage}%</TableCell>
                            </TableRow>
                          ))}
                        </TableBody>
                      </Table>
                    </TableContainer>
                  </AccordionDetails>
                </Accordion>
              );

            case 'clustering':
              return (
                <Accordion key={type}>
                  <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography variant="h6">Análise de Clustering</Typography>
                  </AccordionSummary>
                  <AccordionDetails>
                    <Typography variant="body2" gutterBottom>
                      Número de clusters: {result.n_clusters}
                    </Typography>
                    <Typography variant="body2" gutterBottom>
                      Inércia: {result.inertia?.toFixed(2)}
                    </Typography>
                  </AccordionDetails>
                </Accordion>
              );

            case 'trend':
              return (
                <Accordion key={type}>
                  <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography variant="h6">Análise de Tendência</Typography>
                  </AccordionSummary>
                  <AccordionDetails>
                    <Typography variant="body2" gutterBottom>
                      Coluna de data: {result.date_column}
                    </Typography>
                    <Typography variant="body2" gutterBottom>
                      Período: {result.date_range?.start} a {result.date_range?.end}
                    </Typography>
                    {Object.entries(result.trends || {}).map(([col, trend]) => (
                      <Chip
                        key={col}
                        label={`${col}: ${trend.trend_direction} (${trend.trend_slope})`}
                        color={trend.trend_direction === 'crescente' ? 'success' : 'error'}
                        variant="outlined"
                        sx={{ m: 0.5 }}
                      />
                    ))}
                  </AccordionDetails>
                </Accordion>
              );

            default:
              return null;
          }
        })}
      </Box>
    );
  };

  if (datasetsLoading) {
    return <LinearProgress />;
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Análise de Dados
      </Typography>
      
      <Typography variant="body1" color="textSecondary" paragraph>
        Selecione um dataset e os tipos de análise que deseja realizar. 
        O sistema processará os dados e apresentará os resultados de forma clara e visual.
      </Typography>

      <Grid container spacing={3}>
        {/* Seleção de Dataset */}
        <Grid item xs={12} md={6}>
          <FormControl fullWidth>
            <InputLabel>Dataset</InputLabel>
            <Select
              value={selectedDataset}
              label="Dataset"
              onChange={(e) => setSelectedDataset(e.target.value)}
            >
                             {datasets?.results && Array.isArray(datasets.results) ? datasets.results.map((dataset) => (
                 <MenuItem key={dataset.id} value={dataset.id}>
                   {dataset.name} ({dataset.rows_count} linhas)
                 </MenuItem>
               )) : (
                 <MenuItem disabled>Nenhum dataset disponível</MenuItem>
               )}
            </Select>
          </FormControl>
        </Grid>

        {/* Tipos de Análise */}
        <Grid item xs={12} md={6}>
          <FormControl fullWidth>
            <InputLabel>Tipos de Análise</InputLabel>
            <Select
              multiple
              value={analysisTypes}
              label="Tipos de Análise"
              onChange={handleAnalysisTypeChange}
              renderValue={(selected) => (
                <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
                  {selected.map((value) => {
                    const option = renderAnalysisTypeOptions().find(opt => opt.value === value);
                    return (
                      <Chip 
                        key={value} 
                        label={option?.label} 
                        size="small"
                        icon={option?.icon}
                      />
                    );
                  })}
                </Box>
              )}
            >
              {renderAnalysisTypeOptions().map((option) => (
                <MenuItem key={option.value} value={option.value}>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                    {option.icon}
                    {option.label}
                  </Box>
                </MenuItem>
              ))}
            </Select>
          </FormControl>
        </Grid>

        {/* Parâmetros específicos */}
        {renderParameterInputs()}

        {/* Botão de execução */}
        <Grid item xs={12}>
          <Button
            variant="contained"
            size="large"
            onClick={handleRunAnalysis}
            disabled={!selectedDataset || analysisTypes.length === 0 || analysisMutation.isLoading}
            startIcon={<AnalyticsIcon />}
          >
            {analysisMutation.isLoading ? 'Executando Análise...' : 'Executar Análise'}
          </Button>
        </Grid>
      </Grid>

      {/* Progresso da análise */}
      {analysisMutation.isLoading && (
        <Box sx={{ mt: 3 }}>
          <Typography variant="body2" gutterBottom>
            Processando análise...
          </Typography>
          <LinearProgress />
        </Box>
      )}

      {/* Resultados */}
      {renderResults()}

      {/* Informações sobre os tipos de análise */}
      <Box sx={{ mt: 4 }}>
        <Typography variant="h6" gutterBottom>
          Sobre os Tipos de Análise
        </Typography>
        <Grid container spacing={2}>
          {renderAnalysisTypeOptions().map((option) => (
            <Grid item xs={12} md={6} key={option.value}>
              <Card variant="outlined">
                <CardContent>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
                    {option.icon}
                    <Typography variant="subtitle1">
                      {option.label}
                    </Typography>
                  </Box>
                  <Typography variant="body2" color="textSecondary">
                    {option.value === 'descriptive' && 'Estatísticas básicas como média, mediana, desvio padrão e distribuição dos dados.'}
                    {option.value === 'correlation' && 'Análise de correlação entre variáveis numéricas para identificar relacionamentos.'}
                    {option.value === 'outliers' && 'Detecção de valores atípicos usando métodos estatísticos como IQR.'}
                    {option.value === 'clustering' && 'Agrupamento de dados similares usando algoritmo K-means.'}
                    {option.value === 'trend' && 'Análise de tendências temporais em séries de dados.'}
                  </Typography>
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      </Box>
    </Box>
  );
}

export default DataAnalysis;
