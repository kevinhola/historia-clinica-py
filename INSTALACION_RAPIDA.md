# 🚀 Instalación Rápida - MedCore

## Problema Conocido

Algunas dependencias de `supabase` requieren compilación con Visual C++. 
Usa este método alternativo:

---

## Método 1: Instalación Manual (Recomendado)

### Paso 1: Limpiar e Instalar PySide6

```bash
# Activar entorno virtual
venv\Scripts\activate

# Instalar PySide6 (esto siempre funciona)
pip install PySide6
```

### Paso 2: Instalar Dependencias de Supabase Individualmente

```bash
# Instalar dependencias base
pip install httpx python-dotenv

# Instalar partes de supabase una por una
pip install postgrest
pip install realtime
pip install storage3
pip install supabase-auth
pip install supabase-functions

# Finalmente instalar supabase sin sus dependencias
pip install supabase --no-deps
```

### Paso 3: Verificar Instalación

```bash
# Probar que todo funciona
python -c "import PySide6; print('PySide6 OK')"
python -c "import supabase; print('Supabase OK')"
python -c "import httpx; print('httpx OK')"
```

---

## Método 2: Usar el Script de Instalación

```bash
# Activar entorno virtual
venv\Scripts\activate

# Ejecutar script de instalación
python install_deps.py
```

---

## Configurar Supabase

### 1. Crear Proyecto
1. Ve a [supabase.com](https://supabase.com)
2. Crea una cuenta gratuita
3. Crea un nuevo proyecto

### 2. Crear Tablas
1. En tu proyecto, ve al **SQL Editor**
2. Crea una nueva query
3. Copia y pega TODO el contenido de `docs/database_schema.sql`
4. Ejecuta con **"Run"**

### 3. Obtener Credenciales
1. Ve a **Project Settings** → **API**
2. Copia:
   - **Project URL** → para `SUPABASE_URL`
   - **anon public** → para `SUPABASE_KEY`

### 4. Crear Archivo .env

Crea un archivo llamado `.env` en la carpeta raíz (al lado de `main.py`):

```env
SUPABASE_URL=https://abcdefghijklmnop.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR1LXByb3llY3RvIiwicm9sZSI6ImFub24iLCJpYXQiOjE2ODU0MzIxMjMsImV4cCI6MjAwMTAwODEyM30.example
```

---

## Ejecutar la Aplicación

```bash
# Asegúrate de estar en el entorno virtual
venv\Scripts\activate

# Ejecutar
python main.py
```

---

## Crear Primer Usuario

### Opción 1: Por SQL (Más fácil)

En el SQL Editor de Supabase:

```sql
-- Crear usuario en la tabla users
INSERT INTO users (email, first_name, last_name, role, is_active)
VALUES ('admin@medcore.com', 'Administrador', 'Sistema', 'administrador', true);
```

Luego en **Authentication** → **Users**:
1. Click "Add user"
2. Email: `admin@medcore.com`
3. Password: `Admin123!`
4. Confirmar

### Opción 2: Solo por Authentication

1. Ve a **Authentication** → **Users**
2. Click **"Add user"**
3. Completa email y password
4. Luego ejecuta el SQL para agregarlo a la tabla `users`:

```sql
-- Obtener el UID del usuario creado
-- Ve a Authentication → Users, copia el UID
INSERT INTO users (email, first_name, last_name, role, supabase_uid, is_active)
VALUES ('tu-email@ejemplo.com', 'Nombre', 'Apellido', 'administrador', 'UID-AQUI', true);
```

---

## Login

1. Ejecuta `python main.py`
2. Ingresa el email y password que creaste
3. Click **"Iniciar Sesión"**

---

## Solución de Problemas

### "No module named 'PySide6'"
```bash
pip install PySide6
```

### "No module named 'supabase'"
```bash
pip install supabase --no-deps
pip install httpx postgrest realtime storage3 supabase-auth supabase-functions
```

### "Microsoft Visual C++ 14.0 is required"
Usa el **Método 1** de instalación manual arriba.

### "Error de conexión"
- Verifica que las credenciales en `.env` sean correctas
- Asegúrate de que el proyecto de Supabase esté activo
- Verifica tu conexión a internet

### "Usuario no encontrado"
El usuario debe existir en DOS lugares:
1. **Authentication** → **Users** (para login)
2. Tabla `users` (para datos del sistema)

---

## Estructura de Archivos

```
historias_clinicas/
├── .env                    ← CREDENCIALES AQUÍ
├── main.py                 ← EJECUTAR ESTE
├── install_deps.py         ← Script de instalación
├── requirements.txt        ← Dependencias
├── docs/
│   └── database_schema.sql ← Ejecutar en Supabase
└── src/                    ← Código fuente
```

---

## Próximos Pasos

1. ✅ Instalar dependencias
2. ✅ Configurar Supabase
3. ✅ Crear archivo `.env`
4. ✅ Ejecutar `python main.py`
5. ✅ Crear usuario en Supabase
6. ✅ Login y probar

---

**¿Problemas?** Revisa:
- `README.md` - Documentación completa
- `QUICKSTART.md` - Guía rápida
