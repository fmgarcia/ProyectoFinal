// Configuración de la API
const API_URL = 'http://localhost:5000';

// Variables globales para los gráficos
let correlationChart = null;
let coefficientsChart = null;
let residualsChart = null;
let metricsChart = null;

// Inicialización
document.addEventListener('DOMContentLoaded', () => {
    checkModelsStatus();
    loadDataStats();
});

// ===== TAB MANAGEMENT =====
function switchTab(tabName) {
    // Ocultar todos los tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.add('hidden');
    });
    
    // Mostrar el tab seleccionado
    document.getElementById(`${tabName}Tab`).classList.remove('hidden');
    
    // Actualizar botones
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.classList.remove('active', 'border-blue-600', 'text-blue-600');
        btn.classList.add('border-transparent', 'text-gray-500');
    });
    
    const activeButton = document.querySelector(`[data-tab="${tabName}"]`);
    activeButton.classList.add('active', 'border-blue-600', 'text-blue-600');
    activeButton.classList.remove('border-transparent', 'text-gray-500');
}

// ===== NOTIFICATION SYSTEM =====
function showNotification(message, type = 'info') {
    const statusBar = document.getElementById('statusBar');
    const icons = {
        success: 'fa-check-circle',
        error: 'fa-exclamation-circle',
        warning: 'fa-exclamation-triangle',
        info: 'fa-info-circle'
    };
    const colors = {
        success: 'bg-green-100 border-green-500 text-green-700',
        error: 'bg-red-100 border-red-500 text-red-700',
        warning: 'bg-yellow-100 border-yellow-500 text-yellow-700',
        info: 'bg-blue-100 border-blue-500 text-blue-700'
    };
    
    statusBar.innerHTML = `
        <div class="${colors[type]} border-l-4 p-4 rounded shadow-md">
            <div class="flex items-center">
                <i class="fas ${icons[type]} mr-3 text-xl"></i>
                <p class="font-medium">${message}</p>
            </div>
        </div>
    `;
    
    setTimeout(() => {
        statusBar.innerHTML = '';
    }, 5000);
}

// ===== API CALLS =====
async function apiCall(endpoint, method = 'GET', data = null) {
    try {
        const options = {
            method,
            headers: {
                'Content-Type': 'application/json'
            }
        };
        
        if (data && method !== 'GET') {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(`${API_URL}${endpoint}`, options);
        const result = await response.json();
        
        if (!response.ok) {
            throw new Error(result.message || 'Error en la solicitud');
        }
        
        return result;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// ===== MODEL STATUS =====
async function checkModelsStatus() {
    try {
        const result = await apiCall('/api/models/status');
        const models = result.models;
        
        let statusHtml = '<div class="bg-white rounded-lg shadow-md p-4 mb-4"><h3 class="font-bold mb-2">Estado de los Modelos:</h3><div class="flex gap-4">';
        
        for (const [model, available] of Object.entries(models)) {
            const icon = available ? 'fa-check-circle text-green-600' : 'fa-times-circle text-red-600';
            const status = available ? 'Disponible' : 'No disponible';
            statusHtml += `
                <div class="flex items-center gap-2">
                    <i class="fas ${icon}"></i>
                    <span class="capitalize font-medium">${model}:</span>
                    <span class="text-sm text-gray-600">${status}</span>
                </div>
            `;
        }
        
        statusHtml += '</div></div>';
        
        const allAvailable = Object.values(models).every(v => v);
        if (!allAvailable) {
            statusHtml += `
                <div class="bg-yellow-100 border-l-4 border-yellow-500 text-yellow-700 p-4 rounded shadow-md">
                    <p class="font-medium">⚠ Algunos modelos no están disponibles. Ve a la pestaña "Entrenamiento" para entrenar o cargar modelos.</p>
                </div>
            `;
        }
        
        document.getElementById('statusBar').innerHTML = statusHtml;
    } catch (error) {
        console.error('Error checking models status:', error);
    }
}

async function loadDataStats() {
    try {
        await apiCall('/api/data/load', 'POST');
    } catch (error) {
        console.error('Error loading data:', error);
    }
}

// ===== PREDICTION =====
function getFormData() {
    const form = document.getElementById('predictionForm');
    const formData = new FormData(form);
    const data = {};
    
    for (const [key, value] of formData.entries()) {
        data[key] = parseFloat(value);
    }
    
    return data;
}

async function makePrediction() {
    try {
        const features = getFormData();
        const modelType = document.getElementById('modelSelect').value;
        
        // Validar que todos los campos estén llenos
        const requiredFields = ['CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 'AGE', 'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT'];
        const missingFields = requiredFields.filter(field => features[field] === undefined || isNaN(features[field]));
        
        if (missingFields.length > 0) {
            showNotification(`Por favor, completa todos los campos. Faltan: ${missingFields.join(', ')}`, 'warning');
            return;
        }
        
        showNotification('Realizando predicción...', 'info');
        
        const result = await apiCall('/api/predict', 'POST', {
            model: modelType,
            features: features
        });
        
        displayPrediction(result);
        showNotification('¡Predicción realizada exitosamente!', 'success');
        
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
        document.getElementById('predictionResult').innerHTML = `
            <div class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
                <p class="font-bold">Error</p>
                <p class="text-sm">${error.message}</p>
            </div>
        `;
    }
}

function displayPrediction(result) {
    const price = result.prediction;
    const model = result.model_used;
    
    const resultDiv = document.getElementById('predictionResult');
    resultDiv.innerHTML = `
        <div class="text-center">
            <i class="fas fa-home text-blue-600 text-5xl mb-4"></i>
            <h3 class="text-xl font-bold text-gray-700 mb-2">Precio Predicho</h3>
            <div class="bg-gradient-to-r from-blue-500 to-blue-600 text-white rounded-lg p-6 mb-4">
                <p class="text-4xl font-bold">$${(price * 1000).toLocaleString('es-ES', {maximumFractionDigits: 0})}</p>
                <p class="text-sm mt-2 opacity-90">${price.toFixed(2)} mil dólares</p>
            </div>
            <div class="text-left bg-gray-50 rounded-lg p-4">
                <p class="text-sm text-gray-600 mb-1">
                    <i class="fas fa-robot mr-2"></i><strong>Modelo utilizado:</strong> 
                    <span class="capitalize">${model}</span>
                </p>
                <p class="text-xs text-gray-500 mt-2">
                    <i class="fas fa-info-circle mr-1"></i>
                    Esta predicción se basa en las características proporcionadas y el modelo entrenado.
                </p>
            </div>
        </div>
    `;
}

function loadSampleData() {
    // Datos de ejemplo del dataset de Boston
    const sampleData = {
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
    };
    
    const form = document.getElementById('predictionForm');
    for (const [key, value] of Object.entries(sampleData)) {
        const input = form.querySelector(`[name="${key}"]`);
        if (input) {
            input.value = value;
        }
    }
    
    showNotification('Datos de ejemplo cargados', 'success');
}

// ===== TRAINING =====
async function trainModels() {
    try {
        const alphaRidge = parseFloat(document.getElementById('alphaRidge').value);
        const alphaLasso = parseFloat(document.getElementById('alphaLasso').value);
        const testSize = parseFloat(document.getElementById('testSize').value) / 100;
        
        showNotification('Entrenando modelos... Esto puede tomar unos segundos.', 'info');
        
        const result = await apiCall('/api/train', 'POST', {
            alpha_ridge: alphaRidge,
            alpha_lasso: alphaLasso,
            test_size: testSize
        });
        
        displayTrainingResults(result);
        showNotification('¡Modelos entrenados exitosamente!', 'success');
        checkModelsStatus();
        
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

async function loadModels() {
    try {
        showNotification('Cargando modelos guardados...', 'info');
        
        const result = await apiCall('/api/models/load', 'POST');
        
        if (result.status === 'success') {
            showNotification('Modelos cargados exitosamente', 'success');
        } else {
            showNotification('Algunos modelos no se pudieron cargar', 'warning');
        }
        
        const resultsDiv = document.getElementById('trainingResults');
        let html = '<div class="space-y-2">';
        
        for (const [model, status] of Object.entries(result.load_status)) {
            const icon = status === 'loaded' ? 'fa-check-circle text-green-600' : 'fa-times-circle text-red-600';
            html += `
                <div class="flex items-center gap-2 p-2 bg-gray-50 rounded">
                    <i class="fas ${icon}"></i>
                    <span class="capitalize font-medium">${model}:</span>
                    <span class="text-sm text-gray-600">${status}</span>
                </div>
            `;
        }
        
        html += '</div>';
        resultsDiv.innerHTML = html;
        
        checkModelsStatus();
        
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

function displayTrainingResults(result) {
    const resultsDiv = document.getElementById('trainingResults');
    const evaluation = result.evaluation;
    
    let html = '<div class="space-y-4">';
    
    // Información del entrenamiento
    html += `
        <div class="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <h3 class="font-bold text-blue-800 mb-2">Información del Entrenamiento</h3>
            <div class="grid grid-cols-2 gap-2 text-sm">
                <div><strong>Muestras de entrenamiento:</strong> ${result.training_info.train_size}</div>
                <div><strong>Muestras de test:</strong> ${result.training_info.test_size}</div>
                <div><strong>Alpha Ridge:</strong> ${result.training_info.alpha_ridge}</div>
                <div><strong>Alpha Lasso:</strong> ${result.training_info.alpha_lasso}</div>
            </div>
        </div>
    `;
    
    // Resultados por modelo
    for (const [model, metrics] of Object.entries(evaluation)) {
        html += `
            <div class="border border-gray-200 rounded-lg p-4">
                <h3 class="font-bold text-gray-800 mb-3 capitalize flex items-center gap-2">
                    <i class="fas fa-chart-line"></i>${model}
                </h3>
                <div class="grid grid-cols-2 gap-3 text-sm">
                    <div class="bg-gray-50 p-2 rounded">
                        <div class="font-semibold text-gray-600">Test R²</div>
                        <div class="text-lg font-bold text-blue-600">${metrics.test.r2.toFixed(4)}</div>
                    </div>
                    <div class="bg-gray-50 p-2 rounded">
                        <div class="font-semibold text-gray-600">Test RMSE</div>
                        <div class="text-lg font-bold text-blue-600">${metrics.test.rmse.toFixed(4)}</div>
                    </div>
                    <div class="bg-gray-50 p-2 rounded">
                        <div class="font-semibold text-gray-600">Test MAE</div>
                        <div class="text-lg font-bold text-blue-600">${metrics.test.mae.toFixed(4)}</div>
                    </div>
                    <div class="bg-gray-50 p-2 rounded">
                        <div class="font-semibold text-gray-600">Test MAPE</div>
                        <div class="text-lg font-bold text-blue-600">${metrics.test.mape.toFixed(2)}%</div>
                    </div>
                </div>
            </div>
        `;
    }
    
    html += '</div>';
    resultsDiv.innerHTML = html;
}

// ===== VISUALIZATIONS =====
async function loadCorrelationMatrix() {
    try {
        showNotification('Cargando matriz de correlación...', 'info');
        
        const result = await apiCall('/api/data/correlation');
        const correlation = result.correlation;
        
        // Preparar datos para el gráfico (simplificado para Chart.js)
        // En producción, podrías usar una librería específica para heatmaps como plotly.js
        
        showNotification('Matriz de correlación cargada', 'success');
        
        // Por ahora mostrar en consola (en producción implementarías un heatmap)
        console.log('Correlation Matrix:', correlation);
        
        // Crear un gráfico de barras con las correlaciones más importantes con PRICE
        const priceIndex = correlation.columns.indexOf('PRICE');
        const priceCorrelations = correlation.data[priceIndex]
            .map((value, index) => ({
                feature: correlation.columns[index],
                correlation: value
            }))
            .filter(item => item.feature !== 'PRICE')
            .sort((a, b) => Math.abs(b.correlation) - Math.abs(a.correlation));
        
        const ctx = document.getElementById('correlationChart').getContext('2d');
        
        if (correlationChart) {
            correlationChart.destroy();
        }
        
        correlationChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: priceCorrelations.map(item => item.feature),
                datasets: [{
                    label: 'Correlación con PRICE',
                    data: priceCorrelations.map(item => item.correlation),
                    backgroundColor: priceCorrelations.map(item => 
                        item.correlation > 0 ? 'rgba(54, 162, 235, 0.5)' : 'rgba(255, 99, 132, 0.5)'
                    ),
                    borderColor: priceCorrelations.map(item => 
                        item.correlation > 0 ? 'rgba(54, 162, 235, 1)' : 'rgba(255, 99, 132, 1)'
                    ),
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        min: -1,
                        max: 1
                    }
                },
                plugins: {
                    title: {
                        display: true,
                        text: 'Correlación de Características con PRICE'
                    },
                    legend: {
                        display: false
                    }
                }
            }
        });
        
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

async function loadCoefficients() {
    try {
        showNotification('Cargando coeficientes de los modelos...', 'info');
        
        const result = await apiCall('/api/visualizations/coefficients');
        const coefficients = result.coefficients;
        
        // Preparar datos para el gráfico
        const features = coefficients.linear?.features || [];
        const datasets = [];
        
        const colors = {
            linear: { bg: 'rgba(54, 162, 235, 0.5)', border: 'rgba(54, 162, 235, 1)' },
            ridge: { bg: 'rgba(255, 99, 132, 0.5)', border: 'rgba(255, 99, 132, 1)' },
            lasso: { bg: 'rgba(75, 192, 192, 0.5)', border: 'rgba(75, 192, 192, 1)' }
        };
        
        for (const [model, data] of Object.entries(coefficients)) {
            datasets.push({
                label: model.charAt(0).toUpperCase() + model.slice(1),
                data: data.coefficients,
                backgroundColor: colors[model].bg,
                borderColor: colors[model].border,
                borderWidth: 1
            });
        }
        
        const ctx = document.getElementById('coefficientsChart').getContext('2d');
        
        if (coefficientsChart) {
            coefficientsChart.destroy();
        }
        
        coefficientsChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: features,
                datasets: datasets
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true
                    }
                },
                plugins: {
                    title: {
                        display: true,
                        text: 'Coeficientes por Modelo y Característica'
                    }
                }
            }
        });
        
        showNotification('Coeficientes cargados exitosamente', 'success');
        
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

async function loadResiduals() {
    try {
        const modelType = document.getElementById('residualsModelSelect').value;
        
        showNotification(`Cargando residuos del modelo ${modelType}...`, 'info');
        
        const result = await apiCall(`/api/visualizations/residuals/${modelType}`);
        const data = result.data;
        
        const ctx = document.getElementById('residualsChart').getContext('2d');
        
        if (residualsChart) {
            residualsChart.destroy();
        }
        
        residualsChart = new Chart(ctx, {
            type: 'scatter',
            data: {
                datasets: [{
                    label: 'Residuos',
                    data: data.predictions.map((pred, i) => ({
                        x: pred,
                        y: data.residuals[i]
                    })),
                    backgroundColor: 'rgba(153, 102, 255, 0.5)',
                    borderColor: 'rgba(153, 102, 255, 1)',
                    borderWidth: 1
                }, {
                    label: 'Línea y=0',
                    data: [
                        { x: Math.min(...data.predictions), y: 0 },
                        { x: Math.max(...data.predictions), y: 0 }
                    ],
                    type: 'line',
                    borderColor: 'rgba(255, 0, 0, 0.5)',
                    borderWidth: 2,
                    fill: false,
                    pointRadius: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    x: {
                        title: {
                            display: true,
                            text: 'Predicciones'
                        }
                    },
                    y: {
                        title: {
                            display: true,
                            text: 'Residuos'
                        }
                    }
                },
                plugins: {
                    title: {
                        display: true,
                        text: `Análisis de Residuos - Modelo ${modelType.charAt(0).toUpperCase() + modelType.slice(1)}`
                    }
                }
            }
        });
        
        showNotification('Residuos cargados exitosamente', 'success');
        
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

// ===== EVALUATION =====
async function compareModels() {
    try {
        showNotification('Comparando modelos...', 'info');
        
        const result = await apiCall('/api/evaluate/compare');
        const comparison = result.comparison;
        
        displayComparison(comparison);
        createMetricsChart(comparison);
        
        showNotification('Comparación completada', 'success');
        
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

function displayComparison(comparison) {
    const resultsDiv = document.getElementById('evaluationResults');
    
    let html = '<div class="overflow-x-auto">';
    html += '<table class="min-w-full bg-white border border-gray-300">';
    html += `
        <thead class="bg-gray-100">
            <tr>
                <th class="px-4 py-2 border">Modelo</th>
                <th class="px-4 py-2 border">MSE (Test)</th>
                <th class="px-4 py-2 border">RMSE (Test)</th>
                <th class="px-4 py-2 border">MAE (Test)</th>
                <th class="px-4 py-2 border">R² (Test)</th>
                <th class="px-4 py-2 border">MAPE (Test)</th>
            </tr>
        </thead>
        <tbody>
    `;
    
    for (const [model, metrics] of Object.entries(comparison)) {
        if (metrics.error) {
            html += `
                <tr>
                    <td class="px-4 py-2 border font-medium capitalize">${model}</td>
                    <td colspan="5" class="px-4 py-2 border text-red-600">Error: ${metrics.error}</td>
                </tr>
            `;
        } else {
            html += `
                <tr class="hover:bg-gray-50">
                    <td class="px-4 py-2 border font-medium capitalize">${model}</td>
                    <td class="px-4 py-2 border">${metrics.test.mse.toFixed(4)}</td>
                    <td class="px-4 py-2 border">${metrics.test.rmse.toFixed(4)}</td>
                    <td class="px-4 py-2 border">${metrics.test.mae.toFixed(4)}</td>
                    <td class="px-4 py-2 border font-bold text-blue-600">${metrics.test.r2.toFixed(4)}</td>
                    <td class="px-4 py-2 border">${metrics.test.mape.toFixed(2)}%</td>
                </tr>
            `;
        }
    }
    
    html += '</tbody></table></div>';
    
    // Agregar interpretación
    html += `
        <div class="mt-6 bg-blue-50 border border-blue-200 rounded-lg p-4">
            <h3 class="font-bold text-blue-800 mb-2">
                <i class="fas fa-info-circle mr-2"></i>Interpretación de Métricas
            </h3>
            <ul class="text-sm space-y-1 text-gray-700">
                <li><strong>MSE:</strong> Error Cuadrático Medio - cuanto menor, mejor</li>
                <li><strong>RMSE:</strong> Raíz del Error Cuadrático Medio - en las mismas unidades que el precio</li>
                <li><strong>MAE:</strong> Error Absoluto Medio - promedio de los errores absolutos</li>
                <li><strong>R²:</strong> Coeficiente de determinación - cuanto más cercano a 1, mejor (explica % de varianza)</li>
                <li><strong>MAPE:</strong> Error Porcentual Absoluto Medio - error en porcentaje</li>
            </ul>
        </div>
    `;
    
    resultsDiv.innerHTML = html;
}

function createMetricsChart(comparison) {
    const models = Object.keys(comparison).filter(model => !comparison[model].error);
    
    const datasets = [
        {
            label: 'R² (Test)',
            data: models.map(model => comparison[model].test.r2),
            backgroundColor: 'rgba(54, 162, 235, 0.5)',
            borderColor: 'rgba(54, 162, 235, 1)',
            borderWidth: 1
        },
        {
            label: 'RMSE (Test)',
            data: models.map(model => comparison[model].test.rmse),
            backgroundColor: 'rgba(255, 99, 132, 0.5)',
            borderColor: 'rgba(255, 99, 132, 1)',
            borderWidth: 1,
            hidden: true
        },
        {
            label: 'MAE (Test)',
            data: models.map(model => comparison[model].test.mae),
            backgroundColor: 'rgba(75, 192, 192, 0.5)',
            borderColor: 'rgba(75, 192, 192, 1)',
            borderWidth: 1,
            hidden: true
        }
    ];
    
    const ctx = document.getElementById('metricsComparisonChart').getContext('2d');
    
    if (metricsChart) {
        metricsChart.destroy();
    }
    
    metricsChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: models.map(m => m.charAt(0).toUpperCase() + m.slice(1)),
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true
                }
            },
            plugins: {
                title: {
                    display: true,
                    text: 'Comparación de Métricas de Evaluación'
                }
            }
        }
    });
}
