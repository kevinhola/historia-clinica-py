# MedCore - Sistema de Historias Clínicas

Sistema profesional de gestión de historias clínicas desarrollado en Python con arquitectura limpia (Clean Architecture).

## Características

- **Arquitectura Limpia**: Separación de responsabilidades en capas bien definidas
- **Multi-cliente**: Múltiples instalaciones conectadas a la misma base de datos Supabase
- **Autenticación JWT**: Seguridad robusta con tokens de sesión
- **Control de Acceso RBAC**: Roles de Administrador, Médico y Recepcionista
- **UI Moderna**: Interfaz oscura profesional con animaciones suaves
- **Exportación PDF**: Generación de documentos profesionales

## Stack Tecnológico

- **Lenguaje**: Python 3.12+
- **Framework UI**: PySide6
- **Base de Datos**: Supabase (PostgreSQL)
- **Compilación**: PyInstaller

## Estructura del Proyecto

```
historias_clinicas/
├── src/
│   ├── core/              # Configuración, constantes, contenedor de dependencias
│   ├── domain/            # Entidades, interfaces, value objects
│   │   ├── entities/      # User, Patient, HistoriaClinica
│   │   ├── interfaces/    # Repositorios y servicios abstractos
│   │   └── value_objects/ # Email, Phone, Document
│   ├── application/       # Casos de uso y DTOs
│   │   ├── use_cases/     # Login, CreatePatient, etc.
│   │   └── dto/           # Data Transfer Objects
│   ├── infrastructure/    # Implementaciones concretas
│   │   ├── supabase/      # Cliente de Supabase
│   │   ├── auth/          # Servicio de autenticación
│   │   └── repositories/  # Implementaciones de repositorios
│   ├── presentation/      # UI con PySide6
│   │   ├── components/    # Componentes reutilizables
│   │   ├── views/         # Vistas de la aplicación
│   │   ├── animations/    # Sistema de animaciones
│   │   └── styles/        # Temas y estilos
│   └── shared/            # Utilidades compartidas
│       ├── exceptions/    # Excepciones personalizadas
│       ├── helpers/       # Funciones helper
│       └── validators/    # Validadores de campos
├── main.py                # Punto de entrada
├── requirements.txt       # Dependencias
└── build/
    └── build_exe.py       # Script de compilación
```

## Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd historias_clinicas
```

### 2. Crear entorno virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar Supabase

1. Crear proyecto en [Supabase](https://supabase.com)
2. Crear las tablas necesarias (ver `docs/database_schema.sql`)
3. Configurar variables de entorno o editar `src/core/config.py`:

```python
SUPABASE_URL = "https://tu-proyecto.supabase.co"
SUPABASE_KEY = "tu-anon-key"
```

### 5. Ejecutar la aplicación

```bash
python main.py
```

## Compilación a Ejecutable

### Requisitos

```bash
pip install pyinstaller
```

### Compilar

```bash
python build/build_exe.py
```

El ejecutable se generará en la carpeta `dist/`.

## Esquema de Base de Datos

### Tablas Principales

```sql
-- Usuarios
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    role VARCHAR(20) NOT NULL DEFAULT 'recepcionista',
    is_active BOOLEAN DEFAULT true,
    supabase_uid VARCHAR(100),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    last_login TIMESTAMP
);

-- Pacientes
CREATE TABLE patients (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    document_type VARCHAR(20) DEFAULT 'DNI',
    document_number VARCHAR(50) NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    birth_date DATE,
    gender VARCHAR(20) DEFAULT 'No especificado',
    marital_status VARCHAR(30),
    blood_type VARCHAR(10),
    phone VARCHAR(20),
    email VARCHAR(255),
    address TEXT,
    city VARCHAR(100),
    emergency_contact_name VARCHAR(100),
    emergency_contact_phone VARCHAR(20),
    allergies TEXT,
    chronic_conditions TEXT,
    current_medications TEXT,
    is_active BOOLEAN DEFAULT true,
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Historias Clínicas
CREATE TABLE historias_clinicas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id UUID REFERENCES patients(id) ON DELETE CASCADE,
    consultation_date DATE NOT NULL DEFAULT CURRENT_DATE,
    consultation_type VARCHAR(100) DEFAULT 'Consulta general',
    reason_for_visit TEXT NOT NULL,
    current_illness TEXT,
    blood_pressure VARCHAR(20),
    heart_rate INTEGER,
    respiratory_rate INTEGER,
    temperature DECIMAL(4,2),
    weight DECIMAL(5,2),
    height DECIMAL(5,2),
    oxygen_saturation INTEGER,
    physical_examination TEXT,
    diagnosis TEXT,
    secondary_diagnosis TEXT,
    treatment TEXT,
    medications TEXT,
    indications TEXT,
    rest_days INTEGER,
    follow_up TEXT,
    next_appointment DATE,
    notes TEXT,
    created_by UUID REFERENCES users(id),
    created_by_name VARCHAR(200),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

## Roles y Permisos

| Permiso | Administrador | Médico | Recepcionista |
|---------|--------------|--------|---------------|
| Gestión de Usuarios | ✅ | ❌ | ❌ |
| Ver Pacientes | ✅ | ✅ | ✅ |
| Crear Pacientes | ✅ | ✅ | ✅ |
| Editar Pacientes | ✅ | ✅ | ✅ |
| Ver Historias | ✅ | ✅ | ❌ |
| Crear Historias | ✅ | ✅ | ❌ |
| Editar Historias | ✅ | ✅ | ❌ |
| Exportar PDF | ✅ | ✅ | ❌ |
| Configuración | ✅ | ❌ | ❌ |

## Desarrollo

### Principios Aplicados

- **Clean Architecture**: Separación en capas con dependencias inward
- **MVVM**: Model-View-ViewModel en la capa de presentación
- **Inversión de Dependencias**: Uso de interfaces e inyección de dependencias
- **SOLID**: Principios SOLID en todo el código
- **DRY**: Don't Repeat Yourself

### Convenciones

- Nombres en español para dominio de negocio
- Nombres en inglés para código técnico
- Type hints en todas las funciones
- Docstrings en clases y métodos públicos

## Licencia

Este proyecto es propiedad de MedCore Systems.

## Soporte

Para soporte técnico, contactar a: soporte@medcore.com
