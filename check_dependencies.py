"""
Script para verificar la instalación del proyecto Boston Housing
"""
import sys
import importlib

def check_module(module_name, display_name=None):
    """Verifica si un módulo está instalado"""
    if display_name is None:
        display_name = module_name
    
    try:
        mod = importlib.import_module(module_name)
        version = getattr(mod, '__version__', 'N/A')
        print(f"✓ {display_name:20s} - {version}")
        return True
    except ImportError:
        print(f"✗ {display_name:20s} - NO INSTALADO")
        return False

def main():
    print("=" * 60)
    print("   VERIFICACIÓN DE DEPENDENCIAS - BOSTON HOUSING PROJECT")
    print("=" * 60)
    print()
    
    # Verificar versión de Python
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    print(f"Python versión: {python_version}")
    print()
    
    # Lista de módulos requeridos
    modules = [
        ('flask', 'Flask'),
        ('flask_cors', 'Flask-CORS'),
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('sklearn', 'Scikit-learn'),
        ('joblib', 'Joblib'),
        ('matplotlib', 'Matplotlib'),
        ('seaborn', 'Seaborn'),
        ('statsmodels', 'Statsmodels'),
    ]
    
    print("Módulos instalados:")
    print("-" * 60)
    
    all_installed = True
    for module_name, display_name in modules:
        if not check_module(module_name, display_name):
            all_installed = False
    
    print("-" * 60)
    print()
    
    if all_installed:
        print("✅ TODAS LAS DEPENDENCIAS ESTÁN INSTALADAS")
        print()
        print("Siguiente paso:")
        print("  1. cd backend")
        print("  2. python app.py")
        print("  3. Abre http://localhost:5000 en tu navegador")
    else:
        print("❌ FALTAN DEPENDENCIAS")
        print()
        print("Ejecuta: pip install -r requirements.txt")
    
    print()
    print("=" * 60)

if __name__ == '__main__':
    main()
