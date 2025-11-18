"""
Módulo para cargar y preparar el dataset de Boston Housing
"""
import numpy as np
import pandas as pd


def leer_boston():
    """
    Descarga y procesa el dataset de Boston Housing desde la URL oficial.
    
    Returns:
        dict: Diccionario con 'data' (características), 'target' (precios), 
              'features_names' (nombres de características) y 'df' (DataFrame completo)
    """
    url = "https://lib.stat.cmu.edu/datasets/boston"
    df = pd.read_csv(url, sep="\s+", skiprows=22, header=None)
    
    # Combinar filas pares e impares para formar el dataset completo
    data = np.hstack([df.values[::2, :], df.values[1::2, :2]])
    target = df.values[1::2, 2]
    
    features_names = [
        'CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 
        'AGE', 'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT'
    ]
    
    # Crear DataFrame completo
    complete_df = pd.DataFrame(
        np.append(data, target.reshape(-1, 1), axis=1),
        columns=features_names + ['PRICE']
    )
    
    return {
        "data": data,
        "target": target,
        "features_names": features_names,
        "df": complete_df
    }


def get_dataset_statistics():
    """
    Obtiene estadísticas descriptivas del dataset para validación.
    
    Returns:
        dict: Estadísticas min, max, mean, std por característica
    """
    boston_data = leer_boston()
    df = boston_data['df']
    
    stats = {}
    for column in df.columns:
        stats[column] = {
            'min': float(df[column].min()),
            'max': float(df[column].max()),
            'mean': float(df[column].mean()),
            'std': float(df[column].std()),
            'median': float(df[column].median())
        }
    
    return stats


def get_correlation_matrix():
    """
    Calcula la matriz de correlación del dataset.
    
    Returns:
        dict: Matriz de correlación en formato JSON-serializable
    """
    boston_data = leer_boston()
    df = boston_data['df']
    
    corr_matrix = df.corr().round(2)
    
    return {
        'columns': corr_matrix.columns.tolist(),
        'data': corr_matrix.values.tolist()
    }
