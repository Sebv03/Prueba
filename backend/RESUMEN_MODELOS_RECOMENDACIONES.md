# 📋 Resumen: Modelos para Sistema de Recomendación de Contenido Remedial

## ✅ Modelos Creados

### 1. **Concepto** (`concepto.py`)
**Tabla**: `conceptos`

Representa conceptos o habilidades pedagógicas (ej: "Álgebra Básica", "Ecuaciones 2do Grado").

**Columnas**:
- `id`: Integer (PK)
- `nombre`: String(255) - UNIQUE, NOT NULL
- `descripcion`: Text (opcional)
- `categoria`: String(100) - ej: "Matemáticas", "Lenguaje"
- `nivel`: String(50) - ej: "Básico", "Intermedio", "Avanzado"
- `fecha_creacion`: DateTime (timezone-aware)

**Relaciones**:
- `tareas`: Many-to-many con Task (a través de TareaConcepto)
- `recursos`: Many-to-many con Recurso (a través de RecursoConcepto)

---

### 2. **Recurso** (`recurso.py`)
**Tabla**: `recursos`

Representa recursos remediales (videos, PDFs, ejercicios, artículos).

**Columnas**:
- `id`: Integer (PK)
- `titulo`: String(255) - NOT NULL
- `tipo`: String(50) - NOT NULL (video_youtube, pdf, ejercicio_interactivo, articulo)
- `url`: String(500) - Para recursos externos
- `ruta_archivo`: String(500) - Para PDFs locales
- `descripcion`: Text (opcional)
- `duracion_minutos`: Integer - Para videos
- `nivel_dificultad`: String(50) - básico, intermedio, avanzado
- `autor`: String(255)
- `fecha_creacion`: DateTime (timezone-aware)
- `activo`: Boolean - DEFAULT TRUE

**Relaciones**:
- `conceptos`: Many-to-many con Concepto (a través de RecursoConcepto)
- `recomendaciones`: One-to-many con RecomendacionEstudiante
- `interacciones`: One-to-many con InteraccionRecurso

---

### 3. **TareaConcepto** (`tarea_concepto.py`)
**Tabla**: `tarea_conceptos`

Tabla intermedia para relación many-to-many entre Tareas y Conceptos.

**Columnas**:
- `id`: Integer (PK)
- `tarea_id`: Integer (FK → tasks.id) - NOT NULL, INDEX
- `concepto_id`: Integer (FK → conceptos.id) - NOT NULL, INDEX
- `peso`: Numeric(3,2) - DEFAULT 1.0 (relevancia del concepto para la tarea)

**Constraints**:
- UNIQUE(tarea_id, concepto_id) - Evita duplicados

**Relaciones**:
- `tarea`: Many-to-one con Task
- `concepto`: Many-to-one con Concepto

---

### 4. **RecursoConcepto** (`recurso_concepto.py`)
**Tabla**: `recurso_conceptos`

Tabla intermedia para relación many-to-many entre Recursos y Conceptos.

**Columnas**:
- `id`: Integer (PK)
- `recurso_id`: Integer (FK → recursos.id) - NOT NULL, INDEX
- `concepto_id`: Integer (FK → conceptos.id) - NOT NULL, INDEX
- `relevancia`: Numeric(3,2) - DEFAULT 1.0 (qué tan bien cubre el recurso el concepto)

**Constraints**:
- UNIQUE(recurso_id, concepto_id) - Evita duplicados

**Relaciones**:
- `recurso`: Many-to-one con Recurso
- `concepto`: Many-to-one con Concepto

---

### 5. **RecomendacionEstudiante** (`recomendacion_estudiante.py`)
**Tabla**: `recomendaciones_estudiantes`

Almacena las recomendaciones generadas por el sistema para estudiantes.

**Columnas**:
- `id`: Integer (PK)
- `estudiante_id`: Integer (FK → users.id) - NOT NULL, INDEX
- `tarea_id`: Integer (FK → tasks.id) - NOT NULL, INDEX
- `recurso_id`: Integer (FK → recursos.id) - NOT NULL, INDEX
- `fecha_recomendacion`: DateTime (timezone-aware) - DEFAULT NOW()
- `vista`: Boolean - DEFAULT FALSE
- `fecha_vista`: DateTime (timezone-aware) - NULLABLE

**Constraints**:
- UNIQUE(estudiante_id, tarea_id, recurso_id) - Evita duplicados

**Relaciones**:
- `estudiante`: Many-to-one con User
- `tarea`: Many-to-one con Task
- `recurso`: Many-to-one con Recurso

---

### 6. **InteraccionRecurso** (`interaccion_recurso.py`)
**Tabla**: `interacciones_recursos`

Rastrea interacciones de estudiantes con recursos (para futuro Nivel 3 - Collaborative Filtering).

**Columnas**:
- `id`: Integer (PK)
- `estudiante_id`: Integer (FK → users.id) - NOT NULL, INDEX
- `recurso_id`: Integer (FK → recursos.id) - NOT NULL, INDEX
- `tipo_interaccion`: String(50) - viewed, completed, rated
- `calificacion`: Integer - 1-5 estrellas (opcional)
- `tiempo_visto_segundos`: Integer - Para videos
- `fecha_interaccion`: DateTime (timezone-aware) - DEFAULT NOW()
- `mejora_nota`: Boolean - DEFAULT FALSE

**Relaciones**:
- `estudiante`: Many-to-one con User
- `recurso`: Many-to-one con Recurso

---

## 🔗 Relaciones Actualizadas en Modelos Existentes

### **Task** (`task.py`)
**Agregadas**:
- `conceptos`: One-to-many con TareaConcepto
- `recomendaciones`: One-to-many con RecomendacionEstudiante

### **User** (`user.py`)
**Agregadas**:
- `recomendaciones`: One-to-many con RecomendacionEstudiante
- `interacciones_recursos`: One-to-many con InteraccionRecurso

---

## 📊 Diagrama de Relaciones

```
┌─────────────┐
│   Concepto  │
└──────┬──────┘
       │
       ├─────────────────┐
       │                 │
┌──────▼──────┐   ┌──────▼──────┐
│TareaConcepto│   │RecursoConcepto│
└──────┬──────┘   └──────┬──────┘
       │                 │
┌──────▼──────┐   ┌──────▼──────┐
│    Task     │   │   Recurso   │
└──────┬──────┘   └──────┬──────┘
       │                 │
       │                 │
┌──────▼─────────────────▼──────┐
│ RecomendacionEstudiante       │
└──────┬─────────────────┬──────┘
       │                 │
┌──────▼──────┐   ┌──────▼──────┐
│    User     │   │   Recurso   │
└──────┬──────┘   └──────┬──────┘
       │                 │
       │                 │
┌──────▼─────────────────▼──────┐
│  InteraccionRecurso           │
└───────────────────────────────┘
```

---

## ✅ Características Implementadas

1. ✅ **Todos los nombres en español**: Tablas y columnas
2. ✅ **Relaciones many-to-many**: Correctamente implementadas con tablas intermedias
3. ✅ **Constraints únicos**: Previenen duplicados
4. ✅ **Cascade deletes**: Configurados correctamente
5. ✅ **Índices**: Agregados en foreign keys para performance
6. ✅ **Timezones**: Todos los DateTime son timezone-aware
7. ✅ **Valores por defecto**: Configurados apropiadamente

---

## 🚀 Próximos Pasos

1. **Crear schemas Pydantic** para validación de datos
2. **Crear CRUD operations** para cada modelo
3. **Crear endpoints API** para gestión de conceptos y recursos
4. **Crear script de migración SQL** para crear las tablas en la BD
5. **Implementar el Motor de Recomendación Nivel 1** (basado en reglas)

---

**Fecha de Creación**: 2025-11-30
**Estado**: ✅ Modelos completos y listos para uso


