# 🚀 Guía Completa: Desplegar Plataforma PAI Gratis en Internet

Esta guía te mostrará cómo subir tu plataforma completa a internet de manera **100% gratuita**.

---

## 📋 Índice

1. [Arquitectura del Despliegue](#arquitectura)
2. [Opción 1: Railway (Recomendada)](#opcion1-railway)
3. [Opción 2: Render + Vercel](#opcion2-render-vercel)
4. [Opción 3: Supabase + Vercel + Render](#opcion3-supabase)
5. [Preparación del Proyecto](#preparacion)
6. [Configuración de Variables de Entorno](#variables)
7. [Pasos Detallados](#pasos-detallados)

---

## 🏗️ Arquitectura del Despliegue {#arquitectura}

Tu plataforma tiene 4 componentes principales:

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Frontend      │────▶│   Backend       │────▶│   PostgreSQL    │
│   (React/Vite)  │     │   (FastAPI)     │     │   (Base de      │
│                 │     │                 │     │    Datos)       │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                              │
                              │
                        ┌─────────────────┐
                        │   ML Service    │
                        │   (FastAPI)     │
                        └─────────────────┘
```

**Opciones de hosting gratuito por componente:**

| Componente | Opción 1 | Opción 2 | Opción 3 |
|------------|----------|----------|----------|
| **Frontend** | Vercel | Netlify | GitHub Pages |
| **Backend** | Railway | Render | Fly.io |
| **Base de Datos** | Railway PostgreSQL | Render PostgreSQL | Supabase |
| **ML Service** | Railway | Render | Fly.io |

---

## ⭐ OPCIÓN 1: Railway (LA MÁS FÁCIL) {#opcion1-railway}

Railway ofrece un plan gratuito muy generoso que incluye:
- ✅ $5 créditos gratis/mes (suficiente para proyectos pequeños)
- ✅ PostgreSQL incluido
- ✅ Despliegue automático desde GitHub
- ✅ SSL automático
- ✅ Variables de entorno fáciles

### Ventajas:
- Todo en un solo lugar
- Muy fácil de configurar
- Dashboard intuitivo
- Logs en tiempo real

### Desventajas:
- Puede requerir tarjeta de crédito (pero no se cobra)
- Límite de $5/mes en plan gratuito

---

## 🎯 OPCIÓN 2: Render + Vercel (MÁXIMA GRATUIDAD) {#opcion2-render-vercel}

### Render (Backend + Base de Datos + ML):
- ✅ Plan gratuito ilimitado (con limitaciones)
- ✅ PostgreSQL gratuito (90 días, luego $7/mes o migrar)
- ✅ Web Services gratuitos (se duermen después de 15 min de inactividad)
- ✅ SSL automático

### Vercel (Frontend):
- ✅ Plan gratuito ilimitado
- ✅ Deploy automático desde GitHub
- ✅ CDN global
- ✅ SSL automático

### Ventajas:
- Completamente gratis (aunque con limitaciones)
- No requiere tarjeta de crédito
- Render despierta automáticamente el servicio cuando hay tráfico

### Desventajas:
- Los servicios en Render se "duermen" después de 15 min de inactividad
- PostgreSQL gratis solo 90 días en Render
- Primer request puede tardar ~30 segundos (cold start)

---

## 🔥 OPCIÓN 3: Supabase + Vercel + Render (MÁXIMA FLEXIBILIDAD) {#opcion3-supabase}

### Supabase (Base de Datos):
- ✅ PostgreSQL gratuito ilimitado
- ✅ 500MB de base de datos gratis
- ✅ API REST automática
- ✅ Dashboard muy completo

### Vercel (Frontend):
- ✅ Plan gratuito ilimitado

### Render (Backend + ML Service):
- ✅ Web Services gratuitos

### Ventajas:
- Base de datos más robusta y gratuita
- No expira la base de datos
- Dashboard de Supabase muy completo

---

## 📦 PREPARACIÓN DEL PROYECTO {#preparacion}

Antes de desplegar, necesitas preparar algunos archivos:

### 1. Crear archivo para Railway/Render

**`railway.json` o `render.yaml`** (para automatizar el despliegue):

```yaml
# render.yaml (para Render)
services:
  - type: web
    name: pai-backend
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn app.main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: DATABASE_URL
        fromDatabase:
          name: pai-postgres
          property: connectionString
      - key: SECRET_KEY
        generateValue: true
      - key: BACKEND_CORS_ORIGINS
        value: https://tu-frontend.vercel.app

  - type: web
    name: pai-ml-service
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn main:app --host 0.0.0.0 --port $PORT

databases:
  - name: pai-postgres
    plan: free
```

### 2. Actualizar config.py para producción

Modificar `backend/app/core/config.py` para usar variables de entorno:

```python
# backend/app/core/config.py
from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "Plataforma Académica Inteligente PAI"
    API_V1_STR: str = "/api/v1"
    
    # CORS - Permitir múltiples orígenes
    BACKEND_CORS_ORIGINS: List[str] = os.getenv(
        "BACKEND_CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    
    # Base de datos - Usar variable de entorno
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:123@localhost:5433/pai_db"
    )
    
    # Secret Key - Generar una nueva para producción
    SECRET_KEY: str = os.getenv(
        "SECRET_KEY",
        "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
    )
    
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Upload directory
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "uploads/submissions")
    
    # URL del ML Service
    ML_SERVICE_URL: str = os.getenv(
        "ML_SERVICE_URL",
        "http://localhost:8001"
    )

    class Config:
        case_sensitive = True

settings = Settings()
```

### 3. Crear archivo .env.example

**`backend/.env.example`**:

```env
# Base de datos
DATABASE_URL=postgresql://usuario:password@host:puerto/nombre_db

# Seguridad
SECRET_KEY=tu_secret_key_aqui_generar_una_nueva

# CORS (separar con comas)
BACKEND_CORS_ORIGINS=http://localhost:5173,https://tu-frontend.vercel.app

# ML Service
ML_SERVICE_URL=https://tu-ml-service.onrender.com

# Upload directory
UPLOAD_DIR=uploads/submissions
```

### 4. Actualizar frontend para producción

**`frontend/src/services/api.js`**:

```javascript
// Cambiar la URL base según el entorno
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 
  (import.meta.env.DEV 
    ? 'http://localhost:8000' 
    : 'https://tu-backend.railway.app');

// ... resto del código
```

**`frontend/.env.production`**:

```env
VITE_API_BASE_URL=https://tu-backend.railway.app
VITE_ML_SERVICE_URL=https://tu-ml-service.railway.app
```

### 5. Crear Procfile para Render/Railway

**`backend/Procfile`**:

```
web: uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

**`ml-service/Procfile`**:

```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

---

## 🔧 CONFIGURACIÓN DE VARIABLES DE ENTORNO {#variables}

### Variables necesarias para el Backend:

1. **DATABASE_URL**: URL completa de PostgreSQL
   ```
   postgresql://usuario:password@host:puerto/nombre_db
   ```

2. **SECRET_KEY**: Clave secreta para JWT (generar nueva):
   ```python
   import secrets
   print(secrets.token_hex(32))
   ```

3. **BACKEND_CORS_ORIGINS**: URLs del frontend separadas por comas
   ```
   https://tu-frontend.vercel.app,https://www.tu-dominio.com
   ```

4. **ML_SERVICE_URL**: URL del servicio ML
   ```
   https://tu-ml-service.onrender.com
   ```

5. **UPLOAD_DIR**: Directorio para archivos (opcional)
   ```
   uploads/submissions
   ```

### Variables necesarias para el Frontend:

1. **VITE_API_BASE_URL**: URL del backend
   ```
   https://tu-backend.railway.app
   ```

2. **VITE_ML_SERVICE_URL**: URL del ML service (si se usa directamente)
   ```
   https://tu-ml-service.onrender.com
   ```

---

## 📝 PASOS DETALLADOS - OPCIÓN 1: RAILWAY {#pasos-detallados}

### Paso 1: Crear cuenta en Railway

1. Ve a https://railway.app
2. Haz clic en "Start a New Project"
3. Inicia sesión con GitHub
4. Autoriza Railway para acceder a tu repositorio

### Paso 2: Crear Base de Datos PostgreSQL

1. En el dashboard de Railway, haz clic en "+ New"
2. Selecciona "Database" → "Add PostgreSQL"
3. Railway creará automáticamente la base de datos
4. Ve a la pestaña "Variables" y copia `DATABASE_URL`

### Paso 3: Desplegar Backend

1. Haz clic en "+ New" → "GitHub Repo"
2. Selecciona tu repositorio
3. Railway detectará automáticamente que es Python
4. En "Settings":
   - **Root Directory**: `backend`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Ve a "Variables" y agrega:
   ```
   DATABASE_URL=<la_url_de_la_base_de_datos>
   SECRET_KEY=<genera_una_nueva_con_python>
   BACKEND_CORS_ORIGINS=https://tu-frontend.vercel.app
   ML_SERVICE_URL=https://tu-ml-service.railway.app
   ```
6. Railway desplegará automáticamente

### Paso 4: Desplegar ML Service

1. Repite el paso 3 pero para el directorio `ml-service`
2. **Root Directory**: `ml-service`
3. **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Copia la URL pública (ej: `https://pai-ml-service.railway.app`)

### Paso 5: Desplegar Frontend en Vercel

1. Ve a https://vercel.com
2. Inicia sesión con GitHub
3. Haz clic en "Add New Project"
4. Selecciona tu repositorio
5. Configuración:
   - **Root Directory**: `frontend`
   - **Framework Preset**: Vite
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
6. Variables de entorno:
   ```
   VITE_API_BASE_URL=https://tu-backend.railway.app
   VITE_ML_SERVICE_URL=https://tu-ml-service.railway.app
   ```
7. Haz clic en "Deploy"

### Paso 6: Actualizar CORS en Backend

Una vez que tengas la URL del frontend:
1. Ve a Railway → Tu backend → Variables
2. Actualiza `BACKEND_CORS_ORIGINS` con la URL de Vercel:
   ```
   https://tu-frontend.vercel.app
   ```
3. Railway reiniciará automáticamente

### Paso 7: Configurar Base de Datos

Después del primer despliegue, necesitas crear las tablas:

1. Ve a Railway → Tu backend → "Deployments" → Último deployment
2. Haz clic en "View Logs"
3. Las tablas deberían crearse automáticamente (por el código en `main.py`)

O puedes conectarte manualmente y ejecutar scripts:

```bash
# Conectarte a la base de datos desde Railway
railway connect postgres

# O usar psql con la URL de conexión
psql $DATABASE_URL
```

### Paso 8: Poblar Datos Iniciales (Opcional)

Puedes crear un script de inicialización que se ejecute al desplegar:

**`backend/init_db.py`**:

```python
import os
from app.db.session import SessionLocal
from app.models.user import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def init_db():
    db = SessionLocal()
    try:
        # Crear admin si no existe
        admin = db.query(User).filter(User.correo == "admin@pai.cl").first()
        if not admin:
            admin = User(
                correo="admin@pai.cl",
                password_hash=pwd_context.hash("admin123"),
                nombre_completo="Administrador",
                rol="administrador"
            )
            db.add(admin)
            db.commit()
            print("✅ Admin creado")
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
```

Y ejecutarlo en Railway con un "One-off Command" o agregarlo al start command.

---

## 📝 PASOS DETALLADOS - OPCIÓN 2: RENDER + VERCEL

### Paso 1: Crear cuenta en Render

1. Ve a https://render.com
2. Inicia sesión con GitHub
3. Verifica tu email (importante)

### Paso 2: Crear Base de Datos PostgreSQL

1. Dashboard → "New +" → "PostgreSQL"
2. Configuración:
   - **Name**: `pai-postgres`
   - **Database**: `pai_db`
   - **User**: Se genera automáticamente
   - **Region**: Elige el más cercano
   - **PostgreSQL Version**: 15
   - **Plan**: Free (90 días)
3. Anota la "Internal Database URL" y "External Database URL"

### Paso 3: Desplegar Backend

1. Dashboard → "New +" → "Web Service"
2. Conecta tu repositorio de GitHub
3. Configuración:
   - **Name**: `pai-backend`
   - **Region**: Elige el más cercano
   - **Branch**: `main` (o tu rama principal)
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free
4. Variables de entorno:
   ```
   DATABASE_URL=<Internal Database URL de PostgreSQL>
   SECRET_KEY=<genera_una_nueva>
   BACKEND_CORS_ORIGINS=https://tu-frontend.vercel.app
   ML_SERVICE_URL=https://tu-ml-service.onrender.com
   ```
5. Haz clic en "Create Web Service"

⚠️ **Nota**: El servicio puede tardar varios minutos en desplegarse la primera vez.

### Paso 4: Desplegar ML Service

1. Repite el paso 3 pero para `ml-service`
2. **Name**: `pai-ml-service`
3. **Root Directory**: `ml-service`
4. **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Variables de entorno: Solo las básicas
6. Anota la URL (ej: `https://pai-ml-service.onrender.com`)

### Paso 5: Desplegar Frontend en Vercel

Igual que en la Opción 1, Paso 5.

### Paso 6: Configurar Auto-Deploy

Render ofrece auto-deploy desde GitHub:
- Cada push a la rama principal despliega automáticamente
- Puedes desactivarlo en Settings si prefieres deploy manual

### Paso 7: Configurar Health Checks

Para evitar que el servicio se "duerma":

1. Ve a tu servicio en Render
2. Settings → Health Check Path
3. Agrega: `/docs` (para backend) o `/` (para ML)
4. Render hará ping cada cierto tiempo

---

## 📝 PASOS DETALLADOS - OPCIÓN 3: SUPABASE + VERCEL + RENDER

### Paso 1: Crear Base de Datos en Supabase

1. Ve a https://supabase.com
2. Inicia sesión con GitHub
3. "New Project"
4. Configuración:
   - **Name**: `pai-platform`
   - **Database Password**: (guarda bien esta contraseña)
   - **Region**: Elige el más cercano
   - **Plan**: Free
5. Espera ~2 minutos mientras crea la base de datos

### Paso 2: Obtener URL de Conexión

1. En tu proyecto de Supabase, ve a "Settings" → "Database"
2. En "Connection String", selecciona "URI"
3. Copia la URL (ej: `postgresql://postgres:[TU-PASSWORD]@db.xxx.supabase.co:5432/postgres`)
4. Reemplaza `[TU-PASSWORD]` con tu contraseña real

### Paso 3: Desplegar Backend en Render

Igual que Opción 2, pero usa la URL de Supabase en `DATABASE_URL`:

```
DATABASE_URL=postgresql://postgres:tu_password@db.xxx.supabase.co:5432/postgres
```

### Paso 4: Desplegar Frontend y ML Service

Igual que en las opciones anteriores.

---

## 🔒 SEGURIDAD EN PRODUCCIÓN

### 1. Generar nueva SECRET_KEY

```python
import secrets
print(secrets.token_hex(32))
```

### 2. Configurar CORS correctamente

Solo permitir tu dominio de producción:
```
BACKEND_CORS_ORIGINS=https://tu-frontend.vercel.app
```

### 3. Usar HTTPS siempre

Todas las plataformas mencionadas proporcionan SSL automático.

### 4. Proteger variables de entorno

No subas `.env` a GitHub. Usa:
- `.env.example` con valores de ejemplo
- `.gitignore` incluye `.env`

---

## 🐛 RESOLUCIÓN DE PROBLEMAS

### Backend no conecta a la base de datos

1. Verifica que `DATABASE_URL` esté correcto
2. Si usas Render, usa "Internal Database URL" (más rápida)
3. Verifica que la base de datos esté activa

### CORS Error en Frontend

1. Verifica `BACKEND_CORS_ORIGINS` incluye tu dominio de Vercel
2. Asegúrate de usar HTTPS en ambas URLs
3. Reinicia el backend después de cambiar CORS

### Servicio se "duerme" (Render)

1. Configura Health Check Path
2. Usa un servicio como UptimeRobot para hacer ping cada 5 min
3. Considera migrar a Railway (no se duerme)

### Error al crear tablas

1. Verifica que `DATABASE_URL` tenga permisos
2. Revisa los logs en Railway/Render
3. Ejecuta manualmente los scripts de creación

### Frontend no conecta al backend

1. Verifica `VITE_API_BASE_URL` en Vercel
2. Asegúrate de reconstruir el frontend después de cambiar variables
3. Revisa la consola del navegador para errores

---

## 📊 COMPARACIÓN DE OPCIONES

| Característica | Railway | Render | Supabase |
|----------------|---------|--------|----------|
| **Facilidad** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Gratuito** | $5/mes crédito | Ilimitado* | Ilimitado |
| **Base de Datos** | Incluida | 90 días gratis | Ilimitada |
| **Se "duerme"** | No | Sí (15 min) | No |
| **SSL** | ✅ | ✅ | ✅ |
| **Logs** | ✅ Excelente | ✅ Bueno | ✅ Bueno |
| **Deploy automático** | ✅ | ✅ | N/A |
| **Requiere tarjeta** | A veces | No | No |

*Con limitaciones (cold starts, se duerme)

---

## 🎯 RECOMENDACIÓN FINAL

**Para empezar rápido**: Railway
- Todo en un solo lugar
- Muy fácil de configurar
- No se duerme

**Para máximo gratis**: Render + Vercel + Supabase
- Completamente gratis
- PostgreSQL ilimitado en Supabase
- Frontend en Vercel (mejor CDN)

**Para proyectos serios**: Railway (vale la pena los $5/mes)
- Más estable
- Mejor soporte
- No se duerme

---

## 📚 RECURSOS ADICIONALES

- [Documentación de Railway](https://docs.railway.app)
- [Documentación de Render](https://render.com/docs)
- [Documentación de Vercel](https://vercel.com/docs)
- [Documentación de Supabase](https://supabase.com/docs)

---

## ✅ CHECKLIST DE DESPLIEGUE

- [ ] Crear cuenta en plataformas elegidas
- [ ] Preparar archivos de configuración
- [ ] Actualizar variables de entorno
- [ ] Crear base de datos
- [ ] Desplegar backend
- [ ] Desplegar ML service
- [ ] Desplegar frontend
- [ ] Configurar CORS
- [ ] Crear tablas en base de datos
- [ ] Poblar datos iniciales (admin, etc.)
- [ ] Probar todos los endpoints
- [ ] Verificar SSL/HTTPS
- [ ] Configurar dominio personalizado (opcional)

---

¡Listo! Tu plataforma estará en internet de forma gratuita. 🚀

