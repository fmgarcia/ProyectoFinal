"""
API Flask para predicción de precios de viviendas en Boston
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

# Agregar el directorio backend al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_loader import leer_boston, get_dataset_statistics, get_correlation_matrix
from validator import validate_input_data, validate_model_type, validate_alpha_parameter, get_feature_info
from model_manager import ModelManager

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)  # Habilitar CORS para desarrollo

# Inicializar el gestor de modelos
model_manager = ModelManager(models_dir='../models')

# Variable global para almacenar el dataset
dataset_cache = None


def get_dataset():
    """Obtiene el dataset, cargándolo solo una vez"""
    global dataset_cache
    if dataset_cache is None:
        print("Cargando dataset de Boston Housing...")
        dataset_cache = leer_boston()
    return dataset_cache


@app.route('/')
def index():
    """Sirve el frontend"""
    static_folder = app.static_folder or '../frontend'
    return send_from_directory(static_folder, 'index.html')


@app.route('/api/health', methods=['GET'])
def health_check():
    """Endpoint para verificar que la API está funcionando"""
    return jsonify({
        'status': 'ok',
        'message': 'Boston Housing API está funcionando correctamente'
    })


@app.route('/api/models/status', methods=['GET'])
def models_status():
    """Verifica el estado de los modelos"""
    return jsonify({
        'models': model_manager.models_available(),
        'message': 'Estado de los modelos'
    })


@app.route('/api/data/load', methods=['POST'])
def load_data():
    """Carga el dataset de Boston Housing"""
    try:
        dataset = get_dataset()
        return jsonify({
            'status': 'success',
            'message': 'Dataset cargado exitosamente',
            'num_samples': len(dataset['df']),
            'num_features': len(dataset['features_names']),
            'features': dataset['features_names']
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/data/stats', methods=['GET'])
def get_stats():
    """Obtiene estadísticas descriptivas del dataset"""
    try:
        stats = get_dataset_statistics()
        return jsonify({
            'status': 'success',
            'statistics': stats
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/data/correlation', methods=['GET'])
def get_correlation():
    """Obtiene la matriz de correlación"""
    try:
        correlation = get_correlation_matrix()
        return jsonify({
            'status': 'success',
            'correlation': correlation
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/data/info', methods=['GET'])
def get_data_info():
    """Obtiene información sobre las características del dataset"""
    try:
        feature_info = get_feature_info()
        return jsonify({
            'status': 'success',
            'features': feature_info
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/train', methods=['POST'])
def train_models():
    """
    Entrena los modelos de Machine Learning.
    
    Body JSON (opcional):
        {
            "alpha_ridge": 1.0,
            "alpha_lasso": 1.0,
            "test_size": 0.2
        }
    """
    try:
        # Obtener parámetros del request
        data = request.get_json() or {}
        alpha_ridge = data.get('alpha_ridge', 1.0)
        alpha_lasso = data.get('alpha_lasso', 1.0)
        test_size = data.get('test_size', 0.2)
        
        # Validar alpha
        is_valid_ridge, error_ridge = validate_alpha_parameter(alpha_ridge)
        if not is_valid_ridge:
            return jsonify({
                'status': 'error',
                'message': f'Alpha Ridge inválido: {error_ridge}'
            }), 400
        
        is_valid_lasso, error_lasso = validate_alpha_parameter(alpha_lasso)
        if not is_valid_lasso:
            return jsonify({
                'status': 'error',
                'message': f'Alpha Lasso inválido: {error_lasso}'
            }), 400
        
        # Cargar dataset
        dataset = get_dataset()
        X = dataset['df'].iloc[:, :-1]  # Todas las columnas excepto PRICE
        y = dataset['df'].iloc[:, -1]   # Solo PRICE
        
        # Entrenar modelos
        training_info = model_manager.train_models(
            X, y,
            alpha_ridge=alpha_ridge,
            alpha_lasso=alpha_lasso,
            test_size=test_size
        )
        
        # Obtener evaluación de los modelos
        comparison = model_manager.compare_models()
        
        return jsonify({
            'status': 'success',
            'message': 'Modelos entrenados exitosamente',
            'training_info': training_info,
            'evaluation': comparison
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/models/load', methods=['POST'])
def load_models():
    """Carga modelos pre-entrenados desde disco"""
    try:
        load_status = model_manager.load_models()
        
        all_loaded = all(
            status == 'loaded' 
            for model, status in load_status.items() 
            if model in ['linear', 'ridge', 'lasso']
        )
        
        if all_loaded:
            return jsonify({
                'status': 'success',
                'message': 'Modelos cargados exitosamente',
                'load_status': load_status
            })
        else:
            return jsonify({
                'status': 'partial',
                'message': 'Algunos modelos no se pudieron cargar',
                'load_status': load_status
            }), 206
            
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Realiza una predicción de precio.
    
    Body JSON:
        {
            "model": "linear" | "ridge" | "lasso",
            "features": {
                "CRIM": 0.00632,
                "ZN": 18.0,
                ...
            }
        }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'status': 'error',
                'message': 'No se recibieron datos'
            }), 400
        
        # Validar modelo
        model_type = data.get('model', 'linear')
        is_valid_model, error_msg = validate_model_type(model_type)
        if not is_valid_model:
            return jsonify({
                'status': 'error',
                'message': error_msg
            }), 400
        
        # Validar características
        features = data.get('features', {})
        is_valid_input, errors = validate_input_data(features)
        if not is_valid_input:
            return jsonify({
                'status': 'error',
                'message': 'Datos de entrada inválidos',
                'errors': errors
            }), 400
        
        # Verificar que el modelo esté disponible
        if not model_manager.models_available()[model_type]:
            return jsonify({
                'status': 'error',
                'message': f'Modelo {model_type} no está disponible. Entrena o carga el modelo primero.'
            }), 400
        
        # Preparar features en el orden correcto
        dataset = get_dataset()
        features_ordered = [
            float(features[feat]) 
            for feat in dataset['features_names']
        ]
        
        # Realizar predicción
        prediction = model_manager.predict(model_type, features_ordered)
        
        return jsonify({
            'status': 'success',
            'prediction': prediction,
            'model_used': model_type,
            'input_features': features
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/evaluate/<model_type>', methods=['GET'])
def evaluate_model(model_type):
    """Evalúa un modelo específico"""
    try:
        # Validar modelo
        is_valid_model, error_msg = validate_model_type(model_type)
        if not is_valid_model:
            return jsonify({
                'status': 'error',
                'message': error_msg
            }), 400
        
        if not model_manager.models_available()[model_type]:
            return jsonify({
                'status': 'error',
                'message': f'Modelo {model_type} no está disponible'
            }), 400
        
        evaluation = model_manager.evaluate_model(model_type)
        
        return jsonify({
            'status': 'success',
            'model': model_type,
            'evaluation': evaluation
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/evaluate/compare', methods=['GET'])
def compare_models():
    """Compara todos los modelos disponibles"""
    try:
        comparison = model_manager.compare_models()
        
        if not comparison:
            return jsonify({
                'status': 'error',
                'message': 'No hay modelos disponibles para comparar'
            }), 400
        
        return jsonify({
            'status': 'success',
            'comparison': comparison
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/visualizations/coefficients', methods=['GET'])
def get_coefficients():
    """Obtiene los coeficientes de todos los modelos"""
    try:
        dataset = get_dataset()
        coefficients = {}
        
        for model_type in ['linear', 'ridge', 'lasso']:
            if model_manager.models_available()[model_type]:
                coef_data = model_manager.get_model_coefficients(model_type)
                coefficients[model_type] = {
                    'intercept': coef_data['intercept'],
                    'coefficients': coef_data['coefficients'],
                    'features': dataset['features_names']
                }
        
        return jsonify({
            'status': 'success',
            'coefficients': coefficients
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/visualizations/residuals/<model_type>', methods=['GET'])
def get_residuals(model_type):
    """Obtiene los residuos de un modelo para análisis"""
    try:
        is_valid_model, error_msg = validate_model_type(model_type)
        if not is_valid_model:
            return jsonify({
                'status': 'error',
                'message': error_msg
            }), 400
        
        if not model_manager.models_available()[model_type]:
            return jsonify({
                'status': 'error',
                'message': f'Modelo {model_type} no está disponible'
            }), 400
        
        residuals_data = model_manager.get_residuals(model_type)
        
        return jsonify({
            'status': 'success',
            'model': model_type,
            'data': residuals_data
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


if __name__ == '__main__':
    print("=" * 60)
    print("🏠 Boston Housing Price Prediction API")
    print("=" * 60)
    print("\nIntentando cargar modelos pre-entrenados...")
    
    # Intentar cargar modelos existentes al iniciar
    load_status = model_manager.load_models()
    models_loaded = sum(
        1 for model in ['linear', 'ridge', 'lasso'] 
        if load_status.get(model) == 'loaded'
    )
    
    if models_loaded > 0:
        print(f"✓ {models_loaded} modelo(s) cargado(s) exitosamente")
    else:
        print("⚠ No se encontraron modelos pre-entrenados")
        print("  Usa el endpoint /api/train para entrenar nuevos modelos")
    
    print("\n" + "=" * 60)
    print("Servidor iniciado en http://localhost:5000")
    print("API endpoints disponibles:")
    print("  - POST /api/train           - Entrenar modelos")
    print("  - POST /api/models/load     - Cargar modelos guardados")
    print("  - POST /api/predict         - Realizar predicción")
    print("  - GET  /api/data/stats      - Estadísticas del dataset")
    print("  - GET  /api/evaluate/compare - Comparar modelos")
    print("=" * 60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
