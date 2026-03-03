--
-- MedCore - Esquema de Base de Datos
-- Supabase PostgreSQL
--

-- Habilitar extensiones necesarias
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============================================
-- TABLA: users
-- Usuarios del sistema (sincronizado con Supabase Auth)
-- ============================================
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    role VARCHAR(20) NOT NULL DEFAULT 'recepcionista',
    is_active BOOLEAN DEFAULT true,
    supabase_uid VARCHAR(100) UNIQUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_login TIMESTAMP WITH TIME ZONE,
    
    -- Validación de rol
    CONSTRAINT valid_role CHECK (role IN ('administrador', 'medico', 'recepcionista'))
);

-- Índices para users
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_role ON users(role);
CREATE INDEX IF NOT EXISTS idx_users_supabase_uid ON users(supabase_uid);

-- Trigger para actualizar updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ============================================
-- TABLA: patients
-- Pacientes del sistema
-- ============================================
CREATE TABLE IF NOT EXISTS patients (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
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
    created_by UUID REFERENCES users(id) ON DELETE SET NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    -- Constraint único para documento
    CONSTRAINT unique_document UNIQUE (document_type, document_number),
    -- Validación de género
    CONSTRAINT valid_gender CHECK (gender IN ('Masculino', 'Femenino', 'Otro', 'No especificado'))
);

-- Índices para patients
CREATE INDEX IF NOT EXISTS idx_patients_document ON patients(document_type, document_number);
CREATE INDEX IF NOT EXISTS idx_patients_name ON patients(last_name, first_name);
CREATE INDEX IF NOT EXISTS idx_patients_active ON patients(is_active);
CREATE INDEX IF NOT EXISTS idx_patients_created_by ON patients(created_by);

-- Trigger para updated_at
CREATE TRIGGER update_patients_updated_at
    BEFORE UPDATE ON patients
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ============================================
-- TABLA: historias_clinicas
-- Historias clínicas / Consultas médicas
-- ============================================
CREATE TABLE IF NOT EXISTS historias_clinicas (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    patient_id UUID NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
    consultation_date DATE NOT NULL DEFAULT CURRENT_DATE,
    consultation_type VARCHAR(100) DEFAULT 'Consulta general',
    reason_for_visit TEXT NOT NULL,
    current_illness TEXT,
    
    -- Signos vitales
    blood_pressure VARCHAR(20),
    heart_rate INTEGER CHECK (heart_rate BETWEEN 30 AND 250),
    respiratory_rate INTEGER CHECK (respiratory_rate BETWEEN 5 AND 100),
    temperature DECIMAL(4,2) CHECK (temperature BETWEEN 30 AND 45),
    weight DECIMAL(5,2) CHECK (weight BETWEEN 0.5 AND 500),
    height DECIMAL(5,2) CHECK (height BETWEEN 20 AND 300),
    oxygen_saturation INTEGER CHECK (oxygen_saturation BETWEEN 50 AND 100),
    
    -- Examen y diagnóstico
    physical_examination TEXT,
    diagnosis TEXT,
    secondary_diagnosis TEXT,
    
    -- Tratamiento
    treatment TEXT,
    medications TEXT,
    indications TEXT,
    rest_days INTEGER,
    follow_up TEXT,
    next_appointment DATE,
    notes TEXT,
    
    -- Metadata
    created_by UUID REFERENCES users(id) ON DELETE SET NULL,
    created_by_name VARCHAR(200),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Índices para historias_clinicas
CREATE INDEX IF NOT EXISTS idx_historias_patient ON historias_clinicas(patient_id);
CREATE INDEX IF NOT EXISTS idx_historias_date ON historias_clinicas(consultation_date);
CREATE INDEX IF NOT EXISTS idx_historias_doctor ON historias_clinicas(created_by);
CREATE INDEX IF NOT EXISTS idx_historias_patient_date ON historias_clinicas(patient_id, consultation_date DESC);

-- Trigger para updated_at
CREATE TRIGGER update_historias_updated_at
    BEFORE UPDATE ON historias_clinicas
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ============================================
-- POLÍTICAS DE SEGURIDAD (RLS)
-- Row Level Security para Supabase
-- ============================================

-- Habilitar RLS en todas las tablas
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE patients ENABLE ROW LEVEL SECURITY;
ALTER TABLE historias_clinicas ENABLE ROW LEVEL SECURITY;

-- Políticas para users
CREATE POLICY "Users can view all users" ON users
    FOR SELECT USING (true);

CREATE POLICY "Only admins can insert users" ON users
    FOR INSERT WITH CHECK (
        EXISTS (SELECT 1 FROM users WHERE id = auth.uid() AND role = 'administrador')
    );

CREATE POLICY "Only admins can update users" ON users
    FOR UPDATE USING (
        EXISTS (SELECT 1 FROM users WHERE id = auth.uid() AND role = 'administrador')
    );

-- Políticas para patients
CREATE POLICY "Authenticated users can view patients" ON patients
    FOR SELECT USING (auth.role() = 'authenticated');

CREATE POLICY "Authenticated users can insert patients" ON patients
    FOR INSERT WITH CHECK (auth.role() = 'authenticated');

CREATE POLICY "Authenticated users can update patients" ON patients
    FOR UPDATE USING (auth.role() = 'authenticated');

-- Políticas para historias_clinicas
CREATE POLICY "Doctors and admins can view histories" ON historias_clinicas
    FOR SELECT USING (
        EXISTS (SELECT 1 FROM users WHERE id = auth.uid() AND role IN ('administrador', 'medico'))
    );

CREATE POLICY "Doctors and admins can insert histories" ON historias_clinicas
    FOR INSERT WITH CHECK (
        EXISTS (SELECT 1 FROM users WHERE id = auth.uid() AND role IN ('administrador', 'medico'))
    );

CREATE POLICY "Doctors and admins can update histories" ON historias_clinicas
    FOR UPDATE USING (
        EXISTS (SELECT 1 FROM users WHERE id = auth.uid() AND role IN ('administrador', 'medico'))
    );

-- ============================================
-- VISTAS
-- ============================================

-- Vista de pacientes con resumen
CREATE OR REPLACE VIEW patient_summary AS
SELECT 
    p.*,
    COUNT(h.id) as total_consultas,
    MAX(h.consultation_date) as ultima_consulta
FROM patients p
LEFT JOIN historias_clinicas h ON p.id = h.patient_id
WHERE p.is_active = true
GROUP BY p.id;

-- Vista de historias con info del paciente
CREATE OR REPLACE VIEW historia_detalle AS
SELECT 
    h.*,
    p.first_name as patient_first_name,
    p.last_name as patient_last_name,
    p.document_number as patient_document,
    p.document_type as patient_document_type
FROM historias_clinicas h
JOIN patients p ON h.patient_id = p.id;

-- ============================================
-- FUNCIONES AUXILIARES
-- ============================================

-- Función para buscar pacientes
CREATE OR REPLACE FUNCTION search_patients(search_query TEXT)
RETURNS SETOF patients AS $$
BEGIN
    RETURN QUERY
    SELECT * FROM patients
    WHERE is_active = true
    AND (
        first_name ILIKE '%' || search_query || '%'
        OR last_name ILIKE '%' || search_query || '%'
        OR document_number ILIKE '%' || search_query || '%'
        OR email ILIKE '%' || search_query || '%'
    )
    ORDER BY last_name, first_name;
END;
$$ LANGUAGE plpgsql;

-- Función para obtener historias de un paciente
CREATE OR REPLACE FUNCTION get_patient_histories(patient_uuid UUID)
RETURNS SETOF historias_clinicas AS $$
BEGIN
    RETURN QUERY
    SELECT * FROM historias_clinicas
    WHERE patient_id = patient_uuid
    ORDER BY consultation_date DESC;
END;
$$ LANGUAGE plpgsql;

-- Función para estadísticas del dashboard
CREATE OR REPLACE FUNCTION get_dashboard_stats()
RETURNS TABLE (
    total_patients BIGINT,
    total_histories BIGINT,
    total_users BIGINT,
    today_histories BIGINT
) AS $$
BEGIN
    RETURN QUERY
    SELECT 
        (SELECT COUNT(*) FROM patients WHERE is_active = true),
        (SELECT COUNT(*) FROM historias_clinicas),
        (SELECT COUNT(*) FROM users WHERE is_active = true),
        (SELECT COUNT(*) FROM historias_clinicas WHERE consultation_date = CURRENT_DATE);
END;
$$ LANGUAGE plpgsql;

-- ============================================
-- DATOS INICIALES (Opcional)
-- ============================================

-- Insertar usuario admin por defecto (la contraseña debe configurarse en Supabase Auth)
-- INSERT INTO users (email, first_name, last_name, role)
-- VALUES ('admin@medcore.com', 'Administrador', 'Sistema', 'administrador');
