# 🔌 EJEMPLOS DE USO DE LA API

## Ejemplos con Python (requests)

```python
import requests
import json

BASE_URL = "http://localhost:5000"

# 1. Health Check
response = requests.get(f"{BASE_URL}/api/health")
print(response.json())
# Output: {'status': 'ok', 'message': '...'}

# 2. Cargar Dataset
response = requests.post(f"{BASE_URL}/api/data/load")
print(response.json())

# 3. Entrenar Modelos
data = {
    "alpha_ridge": 1.0,
    "alpha_lasso": 1.0,
    "test_size": 0.2
}
response = requests.post(f"{BASE_URL}/api/train", json=data)
print(response.json())

# 4. Hacer Predicción
prediction_data = {
    "model": "linear",
    "features": {
        "CRIM": 0.00632,
        "ZN": 18.0,
        "INDUS": 2.31,
        "CHAS": 0,
        "NOX": 0.538,
        "RM": 6.575,
        "AGE": 65.2,
        "DIS": 4.09,
        "RAD": 1,
        "TAX": 296,
        "PTRATIO": 15.3,
        "B": 396.9,
        "LSTAT": 4.98
    }
}
response = requests.post(f"{BASE_URL}/api/predict", json=prediction_data)
result = response.json()
print(f"Precio predicho: ${result['prediction'] * 1000:.2f}")

# 5. Comparar Modelos
response = requests.get(f"{BASE_URL}/api/evaluate/compare")
comparison = response.json()
for model, metrics in comparison['comparison'].items():
    print(f"{model}: R² = {metrics['test']['r2']:.4f}")

# 6. Obtener Coeficientes
response = requests.get(f"{BASE_URL}/api/visualizations/coefficients")
coefficients = response.json()
print(coefficients)
```

## Ejemplos con JavaScript (fetch)

```javascript
const BASE_URL = 'http://localhost:5000';

// 1. Health Check
async function healthCheck() {
    const response = await fetch(`${BASE_URL}/api/health`);
    const data = await response.json();
    console.log(data);
}

// 2. Entrenar Modelos
async function trainModels() {
    const response = await fetch(`${BASE_URL}/api/train`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            alpha_ridge: 1.0,
            alpha_lasso: 1.0,
            test_size: 0.2
        })
    });
    const result = await response.json();
    console.log(result);
}

// 3. Hacer Predicción
async function makePrediction() {
    const response = await fetch(`${BASE_URL}/api/predict`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            model: 'ridge',
            features: {
                CRIM: 0.00632,
                ZN: 18.0,
                INDUS: 2.31,
                CHAS: 0,
                NOX: 0.538,
                RM: 6.575,
                AGE: 65.2,
                DIS: 4.09,
                RAD: 1,
                TAX: 296,
                PTRATIO: 15.3,
                B: 396.9,
                LSTAT: 4.98
            }
        })
    });
    const result = await response.json();
    console.log(`Precio: $${result.prediction * 1000}`);
}

// 4. Comparar Modelos
async function compareModels() {
    const response = await fetch(`${BASE_URL}/api/evaluate/compare`);
    const data = await response.json();
    
    for (const [model, metrics] of Object.entries(data.comparison)) {
        console.log(`${model}: R² = ${metrics.test.r2.toFixed(4)}`);
    }
}

// 5. Obtener Residuos
async function getResiduals(modelType) {
    const response = await fetch(
        `${BASE_URL}/api/visualizations/residuals/${modelType}`
    );
    const data = await response.json();
    console.log(data);
}
```

## Ejemplos con cURL

```bash
# 1. Health Check
curl http://localhost:5000/api/health

# 2. Cargar Dataset
curl -X POST http://localhost:5000/api/data/load

# 3. Entrenar Modelos
curl -X POST http://localhost:5000/api/train \
  -H "Content-Type: application/json" \
  -d '{
    "alpha_ridge": 1.0,
    "alpha_lasso": 1.0,
    "test_size": 0.2
  }'

# 4. Hacer Predicción
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "model": "linear",
    "features": {
      "CRIM": 0.00632,
      "ZN": 18.0,
      "INDUS": 2.31,
      "CHAS": 0,
      "NOX": 0.538,
      "RM": 6.575,
      "AGE": 65.2,
      "DIS": 4.09,
      "RAD": 1,
      "TAX": 296,
      "PTRATIO": 15.3,
      "B": 396.9,
      "LSTAT": 4.98
    }
  }'

# 5. Estado de Modelos
curl http://localhost:5000/api/models/status

# 6. Comparar Modelos
curl http://localhost:5000/api/evaluate/compare

# 7. Obtener Coeficientes
curl http://localhost:5000/api/visualizations/coefficients

# 8. Obtener Residuos
curl http://localhost:5000/api/visualizations/residuals/linear
```

## Respuestas Típicas de la API

### POST /api/predict
```json
{
  "status": "success",
  "prediction": 30.12,
  "model_used": "linear",
  "input_features": {
    "CRIM": 0.00632,
    "ZN": 18.0,
    ...
  }
}
```

### GET /api/evaluate/compare
```json
{
  "status": "success",
  "comparison": {
    "linear": {
      "train": {
        "mse": 21.89,
        "rmse": 4.68,
        "mae": 3.27,
        "r2": 0.74,
        "mape": 18.45
      },
      "test": {
        "mse": 24.29,
        "rmse": 4.93,
        "mae": 3.34,
        "r2": 0.71,
        "mape": 19.82
      }
    },
    "ridge": {...},
    "lasso": {...}
  }
}
```

### POST /api/train
```json
{
  "status": "success",
  "message": "Modelos entrenados exitosamente",
  "training_info": {
    "status": "success",
    "timestamp": "20250118_143025",
    "train_size": 404,
    "test_size": 102,
    "alpha_ridge": 1.0,
    "alpha_lasso": 1.0
  },
  "evaluation": {
    "linear": {...},
    "ridge": {...},
    "lasso": {...}
  }
}
```

## Manejo de Errores

### Error: Modelo no disponible
```json
{
  "status": "error",
  "message": "Modelo linear no está disponible. Entrena o carga el modelo primero."
}
```

### Error: Validación de datos
```json
{
  "status": "error",
  "message": "Datos de entrada inválidos",
  "errors": [
    "CRIM: valor 150 fuera de rango [0.0, 100.0]. Tasa de criminalidad per cápita",
    "RM: debe ser un valor numérico, recibido 'abc'"
  ]
}
```

### Error: Falta característica
```json
{
  "status": "error",
  "message": "Datos de entrada inválidos",
  "errors": [
    "Falta la característica requerida: LSTAT"
  ]
}
```

## Scripts Automatizados

### Script de Predicción Masiva (Python)

```python
import requests
import pandas as pd

BASE_URL = "http://localhost:5000"

# Datos de prueba
test_cases = [
    {
        "CRIM": 0.00632, "ZN": 18.0, "INDUS": 2.31,
        "CHAS": 0, "NOX": 0.538, "RM": 6.575,
        "AGE": 65.2, "DIS": 4.09, "RAD": 1,
        "TAX": 296, "PTRATIO": 15.3, "B": 396.9,
        "LSTAT": 4.98
    },
    # Agregar más casos...
]

results = []
for i, features in enumerate(test_cases):
    response = requests.post(
        f"{BASE_URL}/api/predict",
        json={"model": "linear", "features": features}
    )
    result = response.json()
    results.append({
        "case": i + 1,
        "prediction": result['prediction'],
        **features
    })

# Crear DataFrame y guardar
df = pd.DataFrame(results)
df.to_csv('predictions.csv', index=False)
print(f"Predicciones guardadas en predictions.csv")
```

### Script de Comparación de Modelos (Python)

```python
import requests
import matplotlib.pyplot as plt

BASE_URL = "http://localhost:5000"

# Obtener comparación
response = requests.get(f"{BASE_URL}/api/evaluate/compare")
comparison = response.json()['comparison']

# Extraer métricas
models = list(comparison.keys())
r2_scores = [comparison[m]['test']['r2'] for m in models]
rmse_scores = [comparison[m]['test']['rmse'] for m in models]

# Crear gráfico
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.bar(models, r2_scores, color='skyblue')
ax1.set_ylabel('R² Score')
ax1.set_title('R² por Modelo')
ax1.set_ylim(0, 1)

ax2.bar(models, rmse_scores, color='salmon')
ax2.set_ylabel('RMSE')
ax2.set_title('RMSE por Modelo')

plt.tight_layout()
plt.savefig('model_comparison.png')
print("Gráfico guardado en model_comparison.png")
```

## Integración con Otras Aplicaciones

### Excel VBA Example
```vba
Sub PredictHousePrice()
    Dim http As Object
    Set http = CreateObject("MSXML2.XMLHTTP")
    
    Dim url As String
    url = "http://localhost:5000/api/predict"
    
    Dim jsonData As String
    jsonData = "{""model"": ""linear"", ""features"": {...}}"
    
    http.Open "POST", url, False
    http.setRequestHeader "Content-Type", "application/json"
    http.send jsonData
    
    MsgBox http.responseText
End Sub
```

### Power BI (M Query)
```m
let
    url = "http://localhost:5000/api/predict",
    body = "{""model"": ""linear"", ""features"": {...}}",
    response = Json.Document(
        Web.Contents(url, [
            Headers=[#"Content-Type"="application/json"],
            Content=Text.ToBinary(body)
        ])
    )
in
    response
```

---

**Nota**: Estos ejemplos asumen que el servidor está corriendo en localhost:5000.  
Para uso en producción, cambia el BASE_URL a tu dominio real.
