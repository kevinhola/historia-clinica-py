# Guía de Instalación Rápida - MedCore

## Requisitos Previos

- Python 3.12 o superior
- Cuenta en Supabase (gratuita)

## Instalación en 5 Pasos

### Paso 1: Clonar o Descargar

```bash
cd historias_clinicas
```

### Paso 2: Crear Entorno Virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Paso 3: Instalar Dependencias

```bash
pip install -r requirements.txt
```

### Paso 4: Configurar Supabase

1. Ve a [supabase.com](https://supabase.com) y crea un proyecto gratuito
2. En el SQL Editor, ejecuta el contenido de `docs/database_schema.sql`
3. Ve a Project Settings > API
4. Copia la "Project URL" y la "anon public" API Key
5. Crea archivo `.env` en la raíz del proyecto:

```bash
# .env
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu-anon-key-aqui
```

### Paso 5: Ejecutar

```bash
python main.py
```

## Compilar a Ejecutable (Opcional)

```bash
pip install pyinstaller
python build/build_exe.py
```

El ejecutable se creará en `dist/MedCore.exe`

## Primer Uso

1. Inicia la aplicación
2. Crea un usuario en Supabase Auth (o usa la consola SQL)
3. Inicia sesión con las credenciales

## Solución de Problemas

### Error: "No module named 'PySide6'"
```bash
pip install PySide6
```

### Error: "No module named 'supabase'"
```bash
pip install supabase
```

### Error de conexión a Supabase
- Verifica que las credenciales en `.env` sean correctas
- Asegúrate de que el proyecto de Supabase esté activo
- Verifica tu conexión a internet

## Estructura de Archivos Importantes

```
historias_clinicas/
├── main.py              # Punto de entrada
├── .env                 # Configuración (crear)
├── requirements.txt     # Dependencias
├── docs/
│   └── database_schema.sql  # Esquema de BD
└── build/
    └── build_exe.py     # Script de compilación
```

## Soporte

Para más información, consulta:
- `README.md` - Documentación completa
- `PROJECT_SUMMARY.md` - Resumen del proyecto
- `docs/database_schema.sql` - Esquema de base de datos
