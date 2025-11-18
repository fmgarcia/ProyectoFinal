"""
Módulo para validar datos de entrada del usuario
"""
from typing import Dict, List, Tuple


# Rangos válidos basados en las estadísticas del dataset Boston
FEATURE_RANGES = {
    'CRIM': {'min': 0.0, 'max': 100.0, 'description': 'Tasa de criminalidad per cápita'},
    'ZN': {'min': 0.0, 'max': 100.0, 'description': 'Proporción de tierra residencial'},
    'INDUS': {'min': 0.0, 'max': 30.0, 'description': 'Proporción de acres de negocio no minorista'},
    'CHAS': {'min': 0, 'max': 1, 'description': 'Variable dummy del río Charles (0 o 1)'},
    'NOX': {'min': 0.3, 'max': 1.0, 'description': 'Concentración de óxidos de nitrógeno'},
    'RM': {'min': 3.0, 'max': 10.0, 'description': 'Número promedio de habitaciones'},
    'AGE': {'min': 0.0, 'max': 100.0, 'description': 'Proporción de unidades construidas antes de 1940'},
    'DIS': {'min': 1.0, 'max': 15.0, 'description': 'Distancia a centros de empleo'},
    'RAD': {'min': 1, 'max': 24, 'description': 'Índice de accesibilidad a autopistas'},
    'TAX': {'min': 150, 'max': 800, 'description': 'Tasa de impuesto a la propiedad'},
    'PTRATIO': {'min': 10.0, 'max': 25.0, 'description': 'Ratio alumno-profesor'},
    'B': {'min': 0.0, 'max': 400.0, 'description': 'Proporción de población afroamericana'},
    'LSTAT': {'min': 1.0, 'max': 40.0, 'description': 'Porcentaje de población con bajo estatus'},
}


def validate_input_data(data: Dict) -> Tuple[bool, List[str]]:
    """
    Valida los datos de entrada para predicción.
    
    Args:
        data: Diccionario con las 13 características
        
    Returns:
        Tuple[bool, List[str]]: (es_válido, lista_de_errores)
    """
    errors = []
    required_features = list(FEATURE_RANGES.keys())
    
    # Verificar que todas las características estén presentes
    for feature in required_features:
        if feature not in data:
            errors.append(f"Falta la característica requerida: {feature}")
    
    # Validar tipos y rangos
    for feature, value in data.items():
        if feature not in FEATURE_RANGES:
            errors.append(f"Característica desconocida: {feature}")
            continue
        
        # Validar tipo numérico
        try:
            numeric_value = float(value)
        except (ValueError, TypeError):
            errors.append(f"{feature}: debe ser un valor numérico, recibido '{value}'")
            continue
        
        # Validar rango
        range_info = FEATURE_RANGES[feature]
        if numeric_value < range_info['min'] or numeric_value > range_info['max']:
            errors.append(
                f"{feature}: valor {numeric_value} fuera de rango "
                f"[{range_info['min']}, {range_info['max']}]. "
                f"{range_info['description']}"
            )
        
        # Validación especial para CHAS (debe ser 0 o 1)
        if feature == 'CHAS' and numeric_value not in [0, 1]:
            errors.append(f"CHAS debe ser exactamente 0 o 1, recibido {numeric_value}")
    
    is_valid = len(errors) == 0
    return is_valid, errors


def get_feature_info() -> Dict:
    """
    Retorna información sobre las características esperadas.
    
    Returns:
        Dict: Información de cada característica con rangos y descripciones
    """
    return FEATURE_RANGES


def validate_model_type(model_type: str) -> Tuple[bool, str]:
    """
    Valida el tipo de modelo solicitado.
    
    Args:
        model_type: Tipo de modelo ('linear', 'ridge', 'lasso')
        
    Returns:
        Tuple[bool, str]: (es_válido, mensaje_error)
    """
    valid_models = ['linear', 'ridge', 'lasso']
    
    if model_type not in valid_models:
        return False, f"Modelo '{model_type}' no válido. Opciones: {', '.join(valid_models)}"
    
    return True, ""


def validate_alpha_parameter(alpha: float) -> Tuple[bool, str]:
    """
    Valida el parámetro alpha para modelos Ridge/Lasso.
    
    Args:
        alpha: Parámetro de regularización
        
    Returns:
        Tuple[bool, str]: (es_válido, mensaje_error)
    """
    try:
        alpha_value = float(alpha)
        if alpha_value <= 0:
            return False, "Alpha debe ser un valor positivo"
        if alpha_value > 100:
            return False, "Alpha debe ser menor o igual a 100"
        return True, ""
    except (ValueError, TypeError):
        return False, f"Alpha debe ser un número, recibido '{alpha}'"
