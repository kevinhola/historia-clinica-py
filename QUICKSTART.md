# QuickStart - MedCore

## 🚀 Inicio Rápido

### 1. Configuración Inicial (5 minutos)

```bash
# 1. Entrar al directorio
cd historias_clinicas

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar (Windows)
venv\Scripts\activate

# 4. Instalar dependencias
pip install -r requirements.txt
```

### 2. Configurar Supabase (10 minutos)

1. **Crear cuenta**: Ve a [supabase.com](https://supabase.com)
2. **Nuevo proyecto**: Crea un proyecto gratuito
3. **SQL Editor**: Abre el editor SQL
4. **Ejecutar script**: Copia y pega el contenido de `docs/database_schema.sql`
5. **Obtener credenciales**:
   - Ve a Project Settings > API
   - Copia "Project URL"
   - Copia "anon public" API Key

### 3. Configurar Aplicación

Crear archivo `.env`:

```env
SUPABASE_URL=https://abcdefgh12345678.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### 4. Ejecutar

```bash
python main.py
```

## 📋 Funcionalidades

### Login
- Pantalla de login con email y contraseña
- Validación de credenciales con Supabase Auth

### Dashboard
- Estadísticas de pacientes, consultas y usuarios
- Actividad reciente

### Pacientes
- Listado de pacientes
- Búsqueda por nombre o documento
- Crear nuevo paciente

### Historias Clínicas
- Listado de consultas
- Crear nueva consulta
- Signos vitales y diagnósticos

### Usuarios (Admin)
- Gestión de usuarios
- Asignación de roles

## 🎨 Temas

El sistema usa un **tema oscuro profesional** con:
- Colores azul primario (#3B82F6)
- Fondo oscuro (#0F172A)
- Superficie (#1E293B)
- Animaciones suaves

## 🔐 Roles

| Rol | Permisos |
|-----|----------|
| **Administrador** | Todo el sistema |
| **Médico** | Pacientes, Historias, Exportar |
| **Recepcionista** | Solo Pacientes (gestión) |

## 📦 Compilación

```bash
# Instalar PyInstaller
pip install pyinstaller

# Compilar ejecutable
python build/build_exe.py

# Resultado en: dist/MedCore.exe
```

## 🐛 Solución de Problemas

| Problema | Solución |
|----------|----------|
| No se conecta a Supabase | Verificar credenciales en `.env` |
| Error de importación | Ejecutar `pip install -r requirements.txt` |
| Ventana no aparece | Verificar que PySide6 esté instalado |

## 📚 Documentación

- `README.md` - Documentación completa
- `PROJECT_SUMMARY.md` - Resumen técnico
- `INSTALL.md` - Guía detallada de instalación
- `docs/database_schema.sql` - Esquema de base de datos

## 💻 Desarrollo

### Estructura de Código

```
src/
├── core/           # Configuración
├── domain/         # Entidades
├── application/    # Casos de uso
├── infrastructure/ # Supabase
├── presentation/   # UI PySide6
└── shared/         # Utilidades
```

### Agregar Nueva Funcionalidad

1. **Entidad**: Crear en `src/domain/entities/`
2. **Repositorio**: Definir interfaz en `src/domain/interfaces/`
3. **Implementar**: Crear en `src/infrastructure/repositories/`
4. **Caso de Uso**: Crear en `src/application/use_cases/`
5. **UI**: Crear vista en `src/presentation/views/`

---

**¡Listo para usar!** 🎉

Para soporte, consulta la documentación completa en `README.md`.
