"""
Script de instalación de dependencias para MedCore
Instala las dependencias de forma controlada
"""

import subprocess
import sys


def install_package(package, extra_args=None):
    """Instala un paquete"""
    cmd = [sys.executable, "-m", "pip", "install", package]
    if extra_args:
        cmd.extend(extra_args)
    
    print(f"Instalando {package}...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"✅ {package} instalado correctamente")
        return True
    else:
        print(f"❌ Error instalando {package}")
        print(result.stderr)
        return False


def main():
    print("=" * 60)
    print("🏥 MedCore - Instalador de Dependencias")
    print("=" * 60)
    print()
    
    # Lista de paquetes a instalar
    packages = [
        ("PySide6", None),
        ("httpx", None),
        ("postgrest", None),
        ("realtime", None),
        ("storage3", None),
        ("supabase-auth", None),
        ("supabase-functions", None),
        ("python-dotenv", None),
    ]
    
    # Instalar supabase sin dependencias problemáticas
    print("Paso 1: Instalando dependencias base...")
    print()
    
    for package, args in packages:
        install_package(package, args)
        print()
    
    # Intentar instalar supabase sin dependencias
    print("Paso 2: Instalando supabase...")
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "supabase", "--no-deps"],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("✅ supabase instalado correctamente")
    else:
        print("❌ Error instalando supabase")
        print(result.stderr)
    
    print()
    print("=" * 60)
    print("✅ Instalación completada!")
    print("=" * 60)
    print()
    print("Para ejecutar la aplicación:")
    print("  python main.py")
    print()


if __name__ == "__main__":
    main()
