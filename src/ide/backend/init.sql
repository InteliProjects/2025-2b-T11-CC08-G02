-- Schema inicial do banco de dados RehabSense
-- Este arquivo é executado quando o container do banco é criado pela primeira vez

-- Criar tabela users (autenticação)
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role INTEGER NOT NULL CHECK (role IN (1, 2)), -- 1 = terapeuta, 2 = paciente
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Criar tabela patients (dados clínicos)
CREATE TABLE IF NOT EXISTS patients (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    clinic VARCHAR(255),
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    gender VARCHAR(20) NOT NULL,
    dominant_hand VARCHAR(20) NOT NULL,
    notes TEXT NOT NULL,
    address TEXT NOT NULL,
    referral_source VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Criar tabela activities
CREATE TABLE IF NOT EXISTS activities (
    id SERIAL PRIMARY KEY,
    patient_id INTEGER NOT NULL,
    therapist_id INTEGER NOT NULL,
    type VARCHAR(255) NOT NULL,
    status VARCHAR(50) NOT NULL CHECK (status IN ('pending', 'in_progress', 'completed', 'cancelled')),
    grip VARCHAR(100),
    date TIMESTAMP WITH TIME ZONE NOT NULL,
    source_code TEXT,
    javascript_code TEXT,
    steps JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT patient_activities FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    CONSTRAINT therapist_activities FOREIGN KEY (therapist_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Criar tabela results
CREATE TABLE IF NOT EXISTS results (
    id SERIAL PRIMARY KEY,
    activity_id INTEGER NOT NULL,
    status VARCHAR(50) NOT NULL CHECK (status IN ('success', 'partial', 'failed')),
    strength VARCHAR(100),
    duration_time TIMESTAMP WITH TIME ZONE,
    sensor_state TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT result_activity FOREIGN KEY (activity_id) REFERENCES activities(id) ON DELETE CASCADE
);

-- Criar tabela chat_sessions
CREATE TABLE IF NOT EXISTS chat_sessions (
    id SERIAL PRIMARY KEY,
    therapist_id INTEGER NOT NULL,
    patient_id INTEGER,
    title VARCHAR(255) NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'active',
    activity_created BOOLEAN DEFAULT FALSE,
    activity_id INTEGER,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT therapist_chat_sessions FOREIGN KEY (therapist_id) REFERENCES users(id) ON DELETE CASCADE,
    CONSTRAINT patient_chat_sessions FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE SET NULL,
    CONSTRAINT chat_session_activity FOREIGN KEY (activity_id) REFERENCES activities(id) ON DELETE SET NULL
);

-- Criar tabela chat_messages
CREATE TABLE IF NOT EXISTS chat_messages (
    id SERIAL PRIMARY KEY,
    session_id INTEGER NOT NULL,
    role VARCHAR(50) NOT NULL,
    content TEXT NOT NULL,
    message_metadata TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chat_session_messages FOREIGN KEY (session_id) REFERENCES chat_sessions(id) ON DELETE CASCADE
);

-- Criar tabela activity_steps (para rastrear status individual de cada passo)
CREATE TABLE IF NOT EXISTS activity_steps (
    id SERIAL PRIMARY KEY,
    activity_id INTEGER NOT NULL,
    step_order INTEGER NOT NULL,
    step_type VARCHAR(100) NOT NULL,
    step_data JSONB,
    status VARCHAR(50) NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'completed', 'partial', 'failed')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE,
    CONSTRAINT activity_steps_fk FOREIGN KEY (activity_id) REFERENCES activities(id) ON DELETE CASCADE
);

-- Criar tabela activity_step_results (para armazenar resultados detalhados de cada step)
CREATE TABLE IF NOT EXISTS activity_step_results (
    id SERIAL PRIMARY KEY,
    result_id INTEGER NOT NULL,
    step_index INTEGER NOT NULL,
    step_type VARCHAR(100) NOT NULL CHECK (step_type IN ('grip', 'hold', 'release')),
    status VARCHAR(50) NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'completed', 'partial', 'failed')),
    grip_type VARCHAR(50),
    target_duration FLOAT,
    actual_duration FLOAT,
    sensor_data JSONB,
    max_force FLOAT,
    avg_force FLOAT,
    force_threshold FLOAT,
    force_achieved FLOAT,
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE,
    CONSTRAINT step_result_result FOREIGN KEY (result_id) REFERENCES results(id) ON DELETE CASCADE
);

-- Adicionar colunas extras na tabela results se não existirem
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='results' AND column_name='total_steps') THEN
        ALTER TABLE results ADD COLUMN total_steps INTEGER;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='results' AND column_name='completed_steps') THEN
        ALTER TABLE results ADD COLUMN completed_steps INTEGER;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='results' AND column_name='success_steps') THEN
        ALTER TABLE results ADD COLUMN success_steps INTEGER;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='results' AND column_name='partial_steps') THEN
        ALTER TABLE results ADD COLUMN partial_steps INTEGER;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='results' AND column_name='failed_steps') THEN
        ALTER TABLE results ADD COLUMN failed_steps INTEGER;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='results' AND column_name='total_duration_seconds') THEN
        ALTER TABLE results ADD COLUMN total_duration_seconds FLOAT;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='results' AND column_name='avg_force') THEN
        ALTER TABLE results ADD COLUMN avg_force FLOAT;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='results' AND column_name='max_force') THEN
        ALTER TABLE results ADD COLUMN max_force FLOAT;
    END IF;
END $$;

-- Criar índices para melhor performance nas consultas
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
CREATE INDEX IF NOT EXISTS idx_users_role ON users(role);
CREATE INDEX IF NOT EXISTS idx_patients_username ON patients(username);
CREATE INDEX IF NOT EXISTS idx_patients_clinic ON patients(clinic);
CREATE INDEX IF NOT EXISTS idx_activities_patient_id ON activities(patient_id);
CREATE INDEX IF NOT EXISTS idx_activities_therapist_id ON activities(therapist_id);
CREATE INDEX IF NOT EXISTS idx_activities_status ON activities(status);
CREATE INDEX IF NOT EXISTS idx_activities_date ON activities(date);
CREATE INDEX IF NOT EXISTS idx_results_activity_id ON results(activity_id);
CREATE INDEX IF NOT EXISTS idx_results_status ON results(status);
CREATE INDEX IF NOT EXISTS idx_chat_sessions_therapist_id ON chat_sessions(therapist_id);
CREATE INDEX IF NOT EXISTS idx_chat_sessions_patient_id ON chat_sessions(patient_id);
CREATE INDEX IF NOT EXISTS idx_chat_sessions_status ON chat_sessions(status);
CREATE INDEX IF NOT EXISTS idx_chat_messages_session_id ON chat_messages(session_id);
CREATE INDEX IF NOT EXISTS idx_activity_steps_activity_id ON activity_steps(activity_id);
CREATE INDEX IF NOT EXISTS idx_activity_step_results_result_id ON activity_step_results(result_id);
CREATE INDEX IF NOT EXISTS idx_activity_step_results_status ON activity_step_results(status);

-- Inserir terapeuta padrão (senha: admin123)
-- Hash gerado com bcrypt para senha 'admin123'
INSERT INTO users (username, password, role) VALUES
('admin', '$2b$12$YBuYPunSSWl9fgxElRfmIOB3UpF7w4nlpo56dYhvKmzeiKtiCqxay', 1)
ON CONFLICT (username) DO NOTHING;

-- Inserir pacientes de exemplo (opcional)
INSERT INTO patients (username, clinic, email, phone, gender, dominant_hand, notes, address, referral_source) VALUES
('paciente_joao', 'Clinica São Paulo', 'paciente_joao@example.com', '(11) 99999-1111', 'male', 'right', 'Paciente com boa adesão ao tratamento.', 'Rua das Flores, 123 - São Paulo/SP', 'Dr. Almeida'),
('paciente_maria', 'Clinica Rio', 'paciente_maria@example.com', '(21) 98888-2222', 'female', 'left', 'Paciente iniciando nova etapa de reabilitação.', 'Av. Atlântica, 987 - Rio de Janeiro/RJ', 'Campanha local')
ON CONFLICT (username) DO NOTHING;
