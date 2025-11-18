# 🚀 GUÍA RÁPIDA DE INICIO

## Inicio Rápido (3 pasos)

### 1️⃣ Instalar Dependencias
```powershell
# Crear y activar entorno virtual
python -m venv venv
.\venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r requirements.txt
```

### 2️⃣ Iniciar Servidor
```powershell
# Opción A: Usando el script automático
.\start.ps1

# Opción B: Manual
cd backend
python app.py
```

### 3️⃣ Abrir en el Navegador
```
http://localhost:5000
```

## 📋 Flujo de Uso

1. **Entrenar Modelos** (primera vez):
   - Ve a la pestaña "Entrenamiento"
   - Clic en "Entrenar Modelos"
   - Espera 10-15 segundos

2. **Hacer Predicción**:
   - Ve a la pestaña "Predicción"
   - Clic en "Datos de Ejemplo" (opcional)
   - Clic en "Predecir Precio"

3. **Ver Análisis**:
   - Pestaña "Visualizaciones" → Gráficos
   - Pestaña "Evaluación" → Comparar modelos

## 🔧 Solución de Problemas

### Error: "Modelo no disponible"
→ Entrena los modelos primero (pestaña Entrenamiento)

### Error de permisos en PowerShell
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Puerto 5000 ocupado
→ Cambia el puerto en `backend/app.py` línea final: `app.run(port=5001)`

## 📊 Características del Sistema

✅ 3 modelos de Machine Learning (Linear, Ridge, Lasso)  
✅ Entrenamiento bajo demanda o carga de modelos guardados  
✅ Validación automática de datos  
✅ Visualizaciones interactivas  
✅ Comparación de modelos  
✅ Análisis de residuos  
✅ Interfaz responsive moderna  

## 📁 Archivos Principales

```
backend/
  ├── app.py              → API Flask principal
  ├── data_loader.py      → Carga del dataset
  ├── model_manager.py    → Gestión de modelos ML
  └── validator.py        → Validación de datos

frontend/
  ├── index.html          → Interfaz web
  └── app.js              → Lógica JavaScript

models/                   → Modelos guardados (auto-generado)
```

## 🎯 Endpoints API Principales

- `POST /api/train` → Entrenar modelos
- `POST /api/predict` → Hacer predicción
- `GET /api/evaluate/compare` → Comparar modelos
- `GET /api/data/correlation` → Matriz de correlación

---

**¿Necesitas ayuda? Consulta el README.md completo**
