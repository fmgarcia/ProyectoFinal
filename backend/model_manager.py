"""
Módulo para entrenar, guardar y cargar modelos de Machine Learning
"""
import os
import joblib
import numpy as np
from typing import Optional, Dict, Tuple, Any, Union
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.model_selection import train_test_split
from sklearn import metrics
from datetime import datetime


class ModelManager:
    """Gestor de modelos de Machine Learning para predicción de precios"""
    
    def __init__(self, models_dir: str = 'models'):
        self.models_dir = models_dir
        self.models: Dict[str, Optional[Union[LinearRegression, Ridge, Lasso]]] = {
            'linear': None,
            'ridge': None,
            'lasso': None
        }
        self.training_data: Optional[Tuple[Any, Any]] = None
        self.test_data: Optional[Tuple[Any, Any]] = None
        
        # Crear directorio de modelos si no existe
        os.makedirs(self.models_dir, exist_ok=True)
    
    def train_models(self, X, y, alpha_ridge=1.0, alpha_lasso=1.0, test_size=0.2, random_state=42):
        """
        Entrena los tres modelos (Linear, Ridge, Lasso).
        
        Args:
            X: Características (DataFrame o array)
            y: Variable objetivo (Series o array)
            alpha_ridge: Parámetro alpha para Ridge
            alpha_lasso: Parámetro alpha para Lasso
            test_size: Proporción del conjunto de test
            random_state: Semilla para reproducibilidad
            
        Returns:
            dict: Información del entrenamiento
        """
        # Dividir datos
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )
        
        # Guardar datos para evaluación posterior
        self.training_data = (X_train, y_train)
        self.test_data = (X_test, y_test)
        
        # Entrenar Linear Regression
        print("Entrenando Linear Regression...")
        self.models['linear'] = LinearRegression()
        self.models['linear'].fit(X_train, y_train)
        
        # Entrenar Ridge
        print(f"Entrenando Ridge (alpha={alpha_ridge})...")
        self.models['ridge'] = Ridge(alpha=alpha_ridge)
        self.models['ridge'].fit(X_train, y_train)
        
        # Entrenar Lasso
        print(f"Entrenando Lasso (alpha={alpha_lasso})...")
        self.models['lasso'] = Lasso(alpha=alpha_lasso)
        self.models['lasso'].fit(X_train, y_train)
        
        # Guardar modelos
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.save_models(timestamp)
        
        return {
            'status': 'success',
            'timestamp': timestamp,
            'train_size': len(X_train),
            'test_size': len(X_test),
            'alpha_ridge': alpha_ridge,
            'alpha_lasso': alpha_lasso
        }
    
    def save_models(self, timestamp=None):
        """
        Guarda los modelos entrenados en disco.
        
        Args:
            timestamp: Marca de tiempo para identificar el guardado
        """
        if timestamp is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        for model_name, model in self.models.items():
            if model is not None:
                filepath = os.path.join(self.models_dir, f'{model_name}_model.pkl')
                joblib.dump(model, filepath)
                print(f"Modelo {model_name} guardado en {filepath}")
        
        # Guardar también datos de entrenamiento y test
        if self.training_data is not None and self.test_data is not None:
            data_filepath = os.path.join(self.models_dir, 'training_data.pkl')
            joblib.dump({
                'training': self.training_data,
                'test': self.test_data
            }, data_filepath)
    
    def load_models(self):
        """
        Carga modelos pre-entrenados desde disco.
        
        Returns:
            dict: Estado de carga de cada modelo
        """
        load_status = {}
        
        for model_name in ['linear', 'ridge', 'lasso']:
            filepath = os.path.join(self.models_dir, f'{model_name}_model.pkl')
            
            if os.path.exists(filepath):
                try:
                    self.models[model_name] = joblib.load(filepath)
                    load_status[model_name] = 'loaded'
                    print(f"Modelo {model_name} cargado exitosamente")
                except Exception as e:
                    load_status[model_name] = f'error: {str(e)}'
                    print(f"Error cargando modelo {model_name}: {e}")
            else:
                load_status[model_name] = 'not_found'
                print(f"Modelo {model_name} no encontrado en {filepath}")
        
        # Intentar cargar datos de entrenamiento
        data_filepath = os.path.join(self.models_dir, 'training_data.pkl')
        if os.path.exists(data_filepath):
            try:
                data = joblib.load(data_filepath)
                self.training_data = data['training']
                self.test_data = data['test']
                load_status['training_data'] = 'loaded'
            except Exception as e:
                load_status['training_data'] = f'error: {str(e)}'
        
        return load_status
    
    def predict(self, model_type, features):
        """
        Realiza predicción con el modelo especificado.
        
        Args:
            model_type: Tipo de modelo ('linear', 'ridge', 'lasso')
            features: Array o lista con las 13 características
            
        Returns:
            float: Precio predicho
        """
        if model_type not in self.models:
            raise ValueError(f"Modelo {model_type} no válido")
        
        model = self.models[model_type]
        if model is None:
            raise ValueError(f"Modelo {model_type} no está entrenado o cargado")
        
        # Convertir features a array 2D si es necesario
        features_array = np.array(features).reshape(1, -1)
        
        prediction = model.predict(features_array)
        return float(prediction[0])
    
    def evaluate_model(self, model_type):
        """
        Evalúa el modelo en los conjuntos de entrenamiento y test.
        
        Args:
            model_type: Tipo de modelo ('linear', 'ridge', 'lasso')
            
        Returns:
            dict: Métricas de evaluación
        """
        if self.training_data is None or self.test_data is None:
            raise ValueError("No hay datos de entrenamiento/test disponibles")
        
        model = self.models[model_type]
        if model is None:
            raise ValueError(f"Modelo {model_type} no está entrenado o cargado")
        
        X_train, y_train = self.training_data
        X_test, y_test = self.test_data
        
        # Predicciones
        y_train_pred = model.predict(X_train)
        y_test_pred = model.predict(X_test)
        
        # Calcular métricas
        metrics_dict = {
            'train': {
                'mse': float(metrics.mean_squared_error(y_train, y_train_pred)),
                'rmse': float(np.sqrt(metrics.mean_squared_error(y_train, y_train_pred))),
                'mae': float(metrics.mean_absolute_error(y_train, y_train_pred)),
                'r2': float(metrics.r2_score(y_train, y_train_pred)),
                'mape': float(np.mean(np.abs((y_train - y_train_pred) / y_train)) * 100)
            },
            'test': {
                'mse': float(metrics.mean_squared_error(y_test, y_test_pred)),
                'rmse': float(np.sqrt(metrics.mean_squared_error(y_test, y_test_pred))),
                'mae': float(metrics.mean_absolute_error(y_test, y_test_pred)),
                'r2': float(metrics.r2_score(y_test, y_test_pred)),
                'mape': float(np.mean(np.abs((y_test - y_test_pred) / y_test)) * 100)
            }
        }
        
        return metrics_dict
    
    def compare_models(self):
        """
        Compara todos los modelos entrenados.
        
        Returns:
            dict: Comparación de métricas entre modelos
        """
        comparison = {}
        
        for model_name in ['linear', 'ridge', 'lasso']:
            if self.models[model_name] is not None:
                try:
                    comparison[model_name] = self.evaluate_model(model_name)
                except Exception as e:
                    comparison[model_name] = {'error': str(e)}
        
        return comparison
    
    def get_model_coefficients(self, model_type):
        """
        Obtiene los coeficientes del modelo.
        
        Args:
            model_type: Tipo de modelo
            
        Returns:
            dict: Intercepto y coeficientes
        """
        model = self.models[model_type]
        if model is None:
            raise ValueError(f"Modelo {model_type} no está disponible")
        
        return {
            'intercept': float(model.intercept_),
            'coefficients': model.coef_.tolist()
        }
    
    def get_residuals(self, model_type: str) -> Dict[str, Any]:
        """
        Calcula los residuos del modelo.
        
        Args:
            model_type: Tipo de modelo
            
        Returns:
            dict: Residuos de entrenamiento y test
        """
        if self.test_data is None:
            raise ValueError("No hay datos de test disponibles")
        
        model = self.models[model_type]
        if model is None:
            raise ValueError(f"Modelo {model_type} no está disponible")
        
        X_test, y_test = self.test_data
        
        y_pred = model.predict(X_test)
        residuals = y_test - y_pred
        
        return {
            'predictions': y_pred.tolist(),
            'actuals': y_test.tolist() if hasattr(y_test, 'tolist') else list(y_test),
            'residuals': residuals.tolist()
        }
    
    def models_available(self):
        """
        Verifica qué modelos están disponibles.
        
        Returns:
            dict: Estado de cada modelo
        """
        return {
            model_name: model is not None
            for model_name, model in self.models.items()
        }
