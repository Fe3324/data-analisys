import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO
import base64
import json


class DataAnalysisService:
    """Serviço para análise de dados"""
    
    @staticmethod
    def descriptive_statistics(df):
        """Calcula estatísticas descritivas básicas"""
        try:
            # Estatísticas numéricas
            numeric_stats = df.describe()
            
            # Informações sobre tipos de dados
            data_types = df.dtypes.to_dict()
            
            # Contagem de valores únicos
            unique_counts = df.nunique().to_dict()
            
            # Valores nulos
            null_counts = df.isnull().sum().to_dict()
            
            # Valores nulos em porcentagem
            null_percentages = (df.isnull().sum() / len(df) * 100).to_dict()
            
            return {
                'numeric_statistics': numeric_stats.to_dict(),
                'data_types': {str(k): str(v) for k, v in data_types.items()},
                'unique_counts': unique_counts,
                'null_counts': null_counts,
                'null_percentages': null_percentages,
                'total_rows': len(df),
                'total_columns': len(df.columns)
            }
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def correlation_analysis(df):
        """Analisa correlações entre variáveis numéricas"""
        try:
            # Selecionar apenas colunas numéricas
            numeric_df = df.select_dtypes(include=[np.number])
            
            if len(numeric_df.columns) < 2:
                return {'error': 'Pelo menos 2 colunas numéricas são necessárias para análise de correlação'}
            
            # Calcular matriz de correlação
            correlation_matrix = numeric_df.corr()
            
            # Encontrar correlações mais fortes
            strong_correlations = []
            for i in range(len(correlation_matrix.columns)):
                for j in range(i+1, len(correlation_matrix.columns)):
                    corr_value = correlation_matrix.iloc[i, j]
                    if abs(corr_value) > 0.7:  # Correlação forte
                        strong_correlations.append({
                            'variable1': correlation_matrix.columns[i],
                            'variable2': correlation_matrix.columns[j],
                            'correlation': round(corr_value, 3)
                        })
            
            return {
                'correlation_matrix': correlation_matrix.to_dict(),
                'strong_correlations': strong_correlations,
                'numeric_columns': list(numeric_df.columns)
            }
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def outlier_detection(df, method='iqr'):
        """Detecta outliers usando diferentes métodos"""
        try:
            numeric_df = df.select_dtypes(include=[np.number])
            outliers = {}
            
            for column in numeric_df.columns:
                if method == 'iqr':
                    Q1 = numeric_df[column].quantile(0.25)
                    Q3 = numeric_df[column].quantile(0.75)
                    IQR = Q3 - Q1
                    lower_bound = Q1 - 1.5 * IQR
                    upper_bound = Q3 + 1.5 * IQR
                    
                    outliers_count = len(numeric_df[(numeric_df[column] < lower_bound) | 
                                                   (numeric_df[column] > upper_bound)])
                    
                    outliers[column] = {
                        'method': 'IQR',
                        'outliers_count': outliers_count,
                        'outliers_percentage': round(outliers_count / len(numeric_df) * 100, 2),
                        'bounds': {'lower': lower_bound, 'upper': upper_bound}
                    }
            
            return outliers
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def clustering_analysis(df, n_clusters=3):
        """Realiza análise de clustering"""
        try:
            numeric_df = df.select_dtypes(include=[np.number])
            
            if len(numeric_df.columns) < 2:
                return {'error': 'Pelo menos 2 colunas numéricas são necessárias para clustering'}
            
            # Normalizar dados
            scaler = StandardScaler()
            scaled_data = scaler.fit_transform(numeric_df)
            
            # Aplicar K-means
            kmeans = KMeans(n_clusters=n_clusters, random_state=42)
            clusters = kmeans.fit_predict(scaled_data)
            
            # Adicionar clusters ao dataframe
            df_with_clusters = numeric_df.copy()
            df_with_clusters['cluster'] = clusters
            
            # Estatísticas por cluster
            cluster_stats = df_with_clusters.groupby('cluster').agg(['mean', 'count']).round(3)
            
            # PCA para visualização (se houver mais de 2 dimensões)
            if len(numeric_df.columns) > 2:
                pca = PCA(n_components=2)
                pca_data = pca.fit_transform(scaled_data)
                pca_df = pd.DataFrame(pca_data, columns=['PC1', 'PC2'])
                pca_df['cluster'] = clusters
            else:
                pca_df = None
            
            return {
                'cluster_assignments': clusters.tolist(),
                'cluster_statistics': cluster_stats.to_dict(),
                'pca_data': pca_df.to_dict('records') if pca_df is not None else None,
                'inertia': kmeans.inertia_,
                'n_clusters': n_clusters
            }
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def trend_analysis(df, date_column=None):
        """Analisa tendências temporais"""
        try:
            if date_column and date_column in df.columns:
                # Converter para datetime
                df[date_column] = pd.to_datetime(df[date_column])
                df_sorted = df.sort_values(date_column)
                
                # Análise de tendência por colunas numéricas
                numeric_columns = df_sorted.select_dtypes(include=[np.number]).columns
                trends = {}
                
                for col in numeric_columns:
                    if col != date_column:
                        # Calcular tendência linear
                        x = np.arange(len(df_sorted))
                        y = df_sorted[col].values
                        
                        # Remover valores nulos
                        mask = ~np.isnan(y)
                        if np.sum(mask) > 1:
                            x_clean = x[mask]
                            y_clean = y[mask]
                            
                            # Ajuste linear
                            coeffs = np.polyfit(x_clean, y_clean, 1)
                            trend_slope = coeffs[0]
                            
                            trends[col] = {
                                'trend_slope': round(trend_slope, 4),
                                'trend_direction': 'crescente' if trend_slope > 0 else 'decrescente' if trend_slope < 0 else 'estável',
                                'data_points': len(y_clean)
                            }
                
                return {
                    'date_column': date_column,
                    'trends': trends,
                    'date_range': {
                        'start': df_sorted[date_column].min().strftime('%Y-%m-%d'),
                        'end': df_sorted[date_column].max().strftime('%Y-%m-%d')
                    }
                }
            else:
                return {'error': 'Coluna de data não especificada ou não encontrada'}
                
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def generate_charts(df, chart_type='histogram', columns=None):
        """Gera gráficos para visualização"""
        try:
            if columns is None:
                columns = df.select_dtypes(include=[np.number]).columns[:3]  # Primeiras 3 colunas numéricas
            
            charts = {}
            
            for col in columns:
                if col in df.columns:
                    if chart_type == 'histogram':
                        fig = px.histogram(df, x=col, title=f'Histograma - {col}')
                    elif chart_type == 'box':
                        fig = px.box(df, y=col, title=f'Box Plot - {col}')
                    elif chart_type == 'scatter' and len(columns) >= 2:
                        fig = px.scatter(df, x=columns[0], y=col, title=f'Scatter Plot - {columns[0]} vs {col}')
                    else:
                        continue
                    
                    # Converter para HTML
                    chart_html = fig.to_html(include_plotlyjs=False, full_html=False)
                    charts[col] = chart_html
            
            return charts
        except Exception as e:
            return {'error': str(e)}
