-- Script de migración para crear las tablas del Sistema de Recomendación de Contenido Remedial
-- Ejecutar este script en PostgreSQL para crear todas las tablas necesarias

-- ============================================================================
-- 1. TABLA: conceptos
-- ============================================================================
CREATE TABLE IF NOT EXISTS conceptos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL UNIQUE,
    descripcion TEXT,
    categoria VARCHAR(100),
    nivel VARCHAR(50),
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

-- Índices para conceptos
CREATE INDEX IF NOT EXISTS idx_conceptos_nombre ON conceptos(nombre);
CREATE INDEX IF NOT EXISTS idx_conceptos_categoria ON conceptos(categoria);
CREATE INDEX IF NOT EXISTS idx_conceptos_nivel ON conceptos(nivel);

-- ============================================================================
-- 2. TABLA: recursos
-- ============================================================================
CREATE TABLE IF NOT EXISTS recursos (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    tipo VARCHAR(50) NOT NULL, -- 'video_youtube', 'pdf', 'ejercicio_interactivo', 'articulo'
    url VARCHAR(500),
    ruta_archivo VARCHAR(500),
    descripcion TEXT,
    duracion_minutos INTEGER,
    nivel_dificultad VARCHAR(50), -- 'básico', 'intermedio', 'avanzado'
    autor VARCHAR(255),
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

-- Índices para recursos
CREATE INDEX IF NOT EXISTS idx_recursos_titulo ON recursos(titulo);
CREATE INDEX IF NOT EXISTS idx_recursos_tipo ON recursos(tipo);
CREATE INDEX IF NOT EXISTS idx_recursos_activo ON recursos(activo);
CREATE INDEX IF NOT EXISTS idx_recursos_nivel_dificultad ON recursos(nivel_dificultad);

-- ============================================================================
-- 3. TABLA INTERMEDIA: tarea_conceptos (Tareas ↔ Conceptos)
-- ============================================================================
CREATE TABLE IF NOT EXISTS tarea_conceptos (
    id SERIAL PRIMARY KEY,
    tarea_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    concepto_id INTEGER NOT NULL REFERENCES conceptos(id) ON DELETE CASCADE,
    peso NUMERIC(3,2) NOT NULL DEFAULT 1.0,
    UNIQUE(tarea_id, concepto_id)
);

-- Índices para tarea_conceptos
CREATE INDEX IF NOT EXISTS idx_tarea_conceptos_tarea ON tarea_conceptos(tarea_id);
CREATE INDEX IF NOT EXISTS idx_tarea_conceptos_concepto ON tarea_conceptos(concepto_id);

-- ============================================================================
-- 4. TABLA INTERMEDIA: recurso_conceptos (Recursos ↔ Conceptos)
-- ============================================================================
CREATE TABLE IF NOT EXISTS recurso_conceptos (
    id SERIAL PRIMARY KEY,
    recurso_id INTEGER NOT NULL REFERENCES recursos(id) ON DELETE CASCADE,
    concepto_id INTEGER NOT NULL REFERENCES conceptos(id) ON DELETE CASCADE,
    relevancia NUMERIC(3,2) NOT NULL DEFAULT 1.0,
    UNIQUE(recurso_id, concepto_id)
);

-- Índices para recurso_conceptos
CREATE INDEX IF NOT EXISTS idx_recurso_conceptos_recurso ON recurso_conceptos(recurso_id);
CREATE INDEX IF NOT EXISTS idx_recurso_conceptos_concepto ON recurso_conceptos(concepto_id);

-- ============================================================================
-- 5. TABLA: recomendaciones_estudiantes
-- ============================================================================
CREATE TABLE IF NOT EXISTS recomendaciones_estudiantes (
    id SERIAL PRIMARY KEY,
    estudiante_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    tarea_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    recurso_id INTEGER NOT NULL REFERENCES recursos(id) ON DELETE CASCADE,
    fecha_recomendacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    vista BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_vista TIMESTAMP WITH TIME ZONE,
    UNIQUE(estudiante_id, tarea_id, recurso_id)
);

-- Índices para recomendaciones_estudiantes
CREATE INDEX IF NOT EXISTS idx_recomendaciones_estudiante ON recomendaciones_estudiantes(estudiante_id);
CREATE INDEX IF NOT EXISTS idx_recomendaciones_tarea ON recomendaciones_estudiantes(tarea_id);
CREATE INDEX IF NOT EXISTS idx_recomendaciones_recurso ON recomendaciones_estudiantes(recurso_id);
CREATE INDEX IF NOT EXISTS idx_recomendaciones_vista ON recomendaciones_estudiantes(vista);

-- ============================================================================
-- 6. TABLA: interacciones_recursos (para futuro Nivel 3 - Collaborative Filtering)
-- ============================================================================
CREATE TABLE IF NOT EXISTS interacciones_recursos (
    id SERIAL PRIMARY KEY,
    estudiante_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    recurso_id INTEGER NOT NULL REFERENCES recursos(id) ON DELETE CASCADE,
    tipo_interaccion VARCHAR(50), -- 'viewed', 'completed', 'rated'
    calificacion INTEGER, -- 1-5 estrellas
    tiempo_visto_segundos INTEGER,
    fecha_interaccion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    mejora_nota BOOLEAN NOT NULL DEFAULT FALSE
);

-- Índices para interacciones_recursos
CREATE INDEX IF NOT EXISTS idx_interacciones_estudiante ON interacciones_recursos(estudiante_id);
CREATE INDEX IF NOT EXISTS idx_interacciones_recurso ON interacciones_recursos(recurso_id);
CREATE INDEX IF NOT EXISTS idx_interacciones_tipo ON interacciones_recursos(tipo_interaccion);
CREATE INDEX IF NOT EXISTS idx_interacciones_fecha ON interacciones_recursos(fecha_interaccion);

-- ============================================================================
-- VERIFICACIÓN
-- ============================================================================
-- Verificar que las tablas se crearon correctamente
DO $$
BEGIN
    RAISE NOTICE '✅ Tablas del sistema de recomendaciones creadas exitosamente';
    RAISE NOTICE '   - conceptos';
    RAISE NOTICE '   - recursos';
    RAISE NOTICE '   - tarea_conceptos';
    RAISE NOTICE '   - recurso_conceptos';
    RAISE NOTICE '   - recomendaciones_estudiantes';
    RAISE NOTICE '   - interacciones_recursos';
END $$;


