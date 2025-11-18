# 🏠 Predicción de Precios de Viviendas - Boston Housing

Sistema completo de Machine Learning para predecir precios de viviendas en Boston utilizando modelos de Regresión Lineal, Ridge y Lasso. Incluye una interfaz web interactiva desarrollada con Flask, Tailwind CSS y Chart.js.

## 📋 Características

### Backend (Flask API)
- ✅ API REST completa con múltiples endpoints
- ✅ Entrenamiento de 3 modelos: Linear Regression, Ridge y Lasso
- ✅ Carga de modelos pre-entrenados (persistencia con joblib)
- ✅ Validación robusta de datos de entrada
- ✅ Cálculo de métricas: MSE, RMSE, MAE, R², MAPE
- ✅ Análisis de residuos y coeficientes
- ✅ Matriz de correlación del dataset

### Frontend (HTML + Tailwind CSS + JavaScript)
- ✅ Interfaz moderna y responsive
- ✅ Formulario de predicción con 13 características
- ✅ Selector de modelo (Linear, Ridge, Lasso)
- ✅ Visualizaciones interactivas con Chart.js
- ✅ Comparación de modelos en tiempo real
- ✅ Análisis de residuos gráfico
- ✅ Sistema de notificaciones

## 🚀 Instalación

### 1. Clonar o Navegar al Proyecto

```bash
cd ProyectoFinal
```

### 2. Crear Entorno Virtual (Recomendado)

```powershell
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Si tienes problemas de permisos, ejecuta:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

## 📂 Estructura del Proyecto

```
ProyectoFinal/
├── backend/
│   ├── app.py                 # API Flask principal
│   ├── data_loader.py         # Carga del dataset de Boston
│   ├── model_manager.py       # Gestión de modelos ML
│   └── validator.py           # Validación de datos
├── frontend/
│   ├── index.html             # Interfaz web
│   └── app.js                 # Lógica JavaScript
├── models/                    # Modelos entrenados (generados automáticamente)
│   ├── linear_model.pkl
│   ├── ridge_model.pkl
│   ├── lasso_model.pkl
│   └── training_data.pkl
├── data/                      # Datos del proyecto
├── viviendas boston.ipynb     # Notebook original de análisis
├── requirements.txt           # Dependencias Python
└── README.md                  # Este archivo
```

## 🎯 Uso

### 1. Iniciar el Servidor

```bash
cd backend
python app.py
```

El servidor se iniciará en: **http://localhost:5000**

Verás un mensaje similar a:
```
🏠 Boston Housing Price Prediction API
============================================================
Intentando cargar modelos pre-entrenados...
⚠ No se encontraron modelos pre-entrenados
  Usa el endpoint /api/train para entrenar nuevos modelos
============================================================
Servidor iniciado en http://localhost:5000
```

### 2. Abrir la Interfaz Web

Abre tu navegador y visita: **http://localhost:5000**

### 3. Flujo de Trabajo

#### Opción A: Entrenar Modelos Nuevos

1. Ve a la pestaña **"Entrenamiento"**
2. Ajusta los parámetros (opcional):
   - **Alpha Ridge**: Regularización L2 (default: 1.0)
   - **Alpha Lasso**: Regularización L1 (default: 1.0)
   - **Tamaño del Test**: Porcentaje para validación (default: 20%)
3. Haz clic en **"Entrenar Modelos"**
4. Espera unos segundos mientras se entrenan los 3 modelos
5. Los modelos se guardarán automáticamente en la carpeta `models/`

#### Opción B: Cargar Modelos Pre-entrenados

1. Ve a la pestaña **"Entrenamiento"**
2. Haz clic en **"Cargar Modelos Guardados"**
3. El sistema cargará los modelos desde `models/`

#### Realizar Predicciones

1. Ve a la pestaña **"Predicción"**
2. Completa el formulario con las 13 características:
   - **CRIM**: Tasa de criminalidad (0-100)
   - **ZN**: Proporción de tierra residencial (0-100)
   - **INDUS**: Acres de negocio no minorista (0-30)
   - **CHAS**: Límite con río Charles (0 o 1)
   - **NOX**: Concentración de NOx (0.3-1.0)
   - **RM**: Número promedio de habitaciones (3-10)
   - **AGE**: % construidas antes de 1940 (0-100)
   - **DIS**: Distancia a centros de empleo (1-15)
   - **RAD**: Accesibilidad a autopistas (1-24)
   - **TAX**: Impuesto por $10,000 (150-800)
   - **PTRATIO**: Ratio alumno-profesor (10-25)
   - **B**: Índice población afroamericana (0-400)
   - **LSTAT**: % bajo estatus socioeconómico (1-40)
3. Selecciona el modelo (Linear, Ridge o Lasso)
4. Haz clic en **"Predecir Precio"**
5. El precio predicho aparecerá en el panel derecho

**Tip**: Usa el botón **"Datos de Ejemplo"** para cargar valores de prueba.

#### Visualizar Análisis

**Pestaña "Visualizaciones"**:
- **Matriz de Correlación**: Correlaciones de características con PRICE
- **Coeficientes**: Comparación de coeficientes entre modelos
- **Análisis de Residuos**: Gráfico scatter de residuos

**Pestaña "Evaluación"**:
- Comparación completa de los 3 modelos
- Métricas: MSE, RMSE, MAE, R², MAPE
- Gráfico comparativo de métricas

## 🔌 API Endpoints

### Gestión de Datos
- `GET /api/health` - Verificar estado de la API
- `POST /api/data/load` - Cargar dataset de Boston
- `GET /api/data/stats` - Estadísticas descriptivas
- `GET /api/data/correlation` - Matriz de correlación
- `GET /api/data/info` - Información sobre características

### Gestión de Modelos
- `GET /api/models/status` - Estado de los modelos
- `POST /api/train` - Entrenar modelos nuevos
- `POST /api/models/load` - Cargar modelos guardados

### Predicción
- `POST /api/predict` - Realizar predicción
  ```json
  {
    "model": "linear",
    "features": {
      "CRIM": 0.00632,
      "ZN": 18.0,
      ...
    }
  }
  ```

### Evaluación
- `GET /api/evaluate/<model_type>` - Evaluar un modelo específico
- `GET /api/evaluate/compare` - Comparar todos los modelos

### Visualizaciones
- `GET /api/visualizations/coefficients` - Coeficientes de modelos
- `GET /api/visualizations/residuals/<model_type>` - Residuos

## 📊 Modelos Implementados

### 1. Linear Regression (Regresión Lineal)
- Modelo base sin regularización
- Mejor precisión pura
- Puede sufrir de sobreajuste

### 2. Ridge Regression
- Regularización L2 (penalización de coeficientes grandes)
- Mejor para manejar multicolinealidad
- Más estable y robusto

### 3. Lasso Regression
- Regularización L1 (puede reducir coeficientes a 0)
- Realiza selección automática de características
- Ideal para reducir dimensionalidad

## 🎨 Tecnologías Utilizadas

### Backend
- **Flask**: Framework web
- **Flask-CORS**: Manejo de CORS
- **Scikit-learn**: Modelos de Machine Learning
- **Pandas**: Manipulación de datos
- **NumPy**: Operaciones numéricas
- **Joblib**: Persistencia de modelos
- **Statsmodels**: Análisis estadístico

### Frontend
- **HTML5**: Estructura
- **Tailwind CSS**: Estilos modernos
- **JavaScript**: Lógica del cliente
- **Chart.js**: Visualizaciones interactivas
- **Font Awesome**: Iconos

## 📈 Métricas de Evaluación

- **MSE** (Mean Squared Error): Error cuadrático medio
- **RMSE** (Root MSE): Raíz del error cuadrático medio
- **MAE** (Mean Absolute Error): Error absoluto medio
- **R²** (R-squared): Coeficiente de determinación (0-1, mayor es mejor)
- **MAPE** (Mean Absolute Percentage Error): Error porcentual

## 🔒 Validaciones Implementadas

El sistema valida automáticamente:
- ✅ Tipos de datos (numéricos)
- ✅ Rangos válidos para cada característica
- ✅ Características requeridas completas
- ✅ Parámetros de entrenamiento válidos
- ✅ Disponibilidad de modelos

## 🐛 Troubleshooting

### Error: "Modelo no disponible"
**Solución**: Ve a la pestaña "Entrenamiento" y entrena o carga los modelos.

### Error de CORS en el navegador
**Solución**: Asegúrate de que Flask-CORS esté instalado correctamente.

### Error al cargar el dataset
**Solución**: Verifica tu conexión a internet (el dataset se descarga desde la URL de CMU).

### Error de permisos al activar venv
**Solución**: 
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 📝 Ejemplo de Predicción

### Datos de Entrada (Ejemplo)
```json
{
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
```

### Respuesta
```json
{
  "status": "success",
  "prediction": 30.12,
  "model_used": "linear",
  "input_features": {...}
}
```

**Interpretación**: El precio predicho es $30,120 (30.12 mil dólares).

## 🎓 Características del Dataset

El dataset de Boston Housing contiene información sobre viviendas en Boston:
- **506 muestras** en total
- **13 características** predictoras
- **1 variable objetivo** (PRICE - precio en miles de dólares)

### Características Principales
- Variables demográficas (LSTAT, B)
- Características de ubicación (DIS, RAD)
- Calidad ambiental (NOX, CRIM)
- Características de vivienda (RM, AGE)
- Servicios públicos (PTRATIO, TAX)

## 📞 Soporte

Para problemas o preguntas:
1. Revisa la consola del servidor para mensajes de error detallados
2. Verifica que todas las dependencias estén instaladas
3. Asegúrate de que el puerto 5000 no esté en uso

## 🔄 Actualizaciones Futuras

Posibles mejoras:
- [ ] Autenticación de usuarios
- [ ] Historial de predicciones
- [ ] Exportación de reportes en PDF
- [ ] Más modelos (Random Forest, XGBoost)
- [ ] Optimización de hiperparámetros
- [ ] Despliegue en la nube

---

**Desarrollado como parte del Proyecto Final - Desarrollo de IA**  
*2025 - EOI*
