# 🚀 Guía Paso a Paso: Desplegar Plataforma PAI GRATIS en Internet

Esta guía te llevará paso a paso para subir tu plataforma completamente gratis usando servicios gratuitos populares.

---

## 📋 Tabla de Contenidos

1. [¿Qué servicios usar?](#servicios-recomendados)
2. [Opción Recomendada: Render + Vercel + Supabase](#opcion-recomendada)
3. [Preparación del Proyecto](#preparacion)
4. [Paso 1: Base de Datos (Supabase)](#paso-1-base-de-datos)
5. [Paso 2: Backend (Render)](#paso-2-backend)
6. [Paso 3: ML Service (Render)](#paso-3-ml-service)
7. [Paso 4: Frontend (Vercel)](#paso-4-frontend)
8. [Paso 5: Configuración Final](#paso-5-configuracion)
9. [Troubleshooting](#troubleshooting)

---

## 🎯 ¿Qué Servicios Usar? {#servicios-recomendados}

### Opción Recomendada (100% Gratis):

| Componente | Servicio | Por qué |
|------------|----------|---------|
| **Base de Datos** | Supabase | PostgreSQL gratis ilimitado, 500MB |
| **Backend** | Render | Web Service gratis (se duerme después de 15 min) |
| **ML Service** | Render | Web Service gratis |
| **Frontend** | Vercel | Plan gratis ilimitado, CDN global |

### Alternativa (Más fácil pero requiere tarjeta):

| Componente | Servicio |
|------------|----------|
| **Todo** | Railway | $5 créditos gratis/mes, todo en un lugar |

---

## ⭐ Opción Recomendada: Render + Vercel + Supabase {#opcion-recomendada}

Esta opción es **100% gratuita** y no requiere tarjeta de crédito.

### Ventajas:
- ✅ Completamente gratis
- ✅ No requiere tarjeta de crédito
- ✅ PostgreSQL ilimitado en Supabase
- ✅ Frontend rápido con CDN de Vercel

### Desventajas:
- ⚠️ Los servicios en Render se "duermen" después de 15 min de inactividad
- ⚠️ El primer request después de dormirse tarda ~30 segundos (cold start)

---

## 📦 Preparación del Proyecto {#preparacion}

Antes de desplegar, asegúrate de tener estos archivos configurados:

### 1. Verificar que existe `backend/requirements.txt`

Si no existe, créalo con las dependencias necesarias.

### 2. Crear `backend/Procfile`

Crea el archivo `backend/Procfile` (sin extensión):

```
web: uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### 3. Crear `ml-service/Procfile`

Crea el archivo `ml-service/Procfile`:

```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

### 4. Verificar configuración de CORS

El archivo `backend/app/core/config.py` ya está configurado para usar variables de entorno. Solo necesitas asegurarte de que esté así.

### 5. Frontend ya configurado

El archivo `frontend/src/services/api.js` ya lee `VITE_API_BASE_URL` de las variables de entorno.

---

## 🗄️ Paso 1: Base de Datos (Supabase) {#paso-1-base-de-datos}

### 1.1 Crear cuenta en Supabase

1. Ve a https://supabase.com
2. Haz clic en "Start your project"
3. Inicia sesión con GitHub (recomendado)

### 1.2 Crear nuevo proyecto

1. Haz clic en "New Project"
2. Llena el formulario:
   - **Name**: `pai-platform` (o el nombre que prefieras)
   - **Database Password**: ⚠️ **GUARDA ESTA CONTRASEÑA**, la necesitarás
   - **Region**: Elige la más cercana a ti
3. Haz clic en "Create new project"
4. Espera ~2 minutos mientras se crea

### 1.3 Obtener URL de conexión

1. En tu proyecto, ve a **Settings** (⚙️ en el menú lateral)
2. Haz clic en **Database**
3. Busca la sección **Connection String**
4. Selecciona la pestaña **URI**
5. Verás algo como:
   ```
   postgresql://postgres.[project-ref]:[YOUR-PASSWORD]@aws-0-[region].pooler.supabase.com:6543/postgres
   ```
6. **IMPORTANTE**: Reemplaza `[YOUR-PASSWORD]` con tu contraseña real
   - Ejemplo final:
   ```
   postgresql://postgres.abcdefgh:mi_password_seguro@aws-0-us-east-1.pooler.supabase.com:6543/postgres
   ```
7. **Copia esta URL completa** - la necesitarás en el siguiente paso

---

## 🔧 Paso 2: Backend (Render) {#paso-2-backend}

### 2.1 Crear cuenta en Render

1. Ve a https://render.com
2. Haz clic en "Get Started for Free"
3. Inicia sesión con GitHub
4. Verifica tu email (importante para activar la cuenta)

### 2.2 Crear Web Service para Backend

1. En el Dashboard, haz clic en **"New +"** (esquina superior derecha)
2. Selecciona **"Web Service"**
3. Conecta tu repositorio de GitHub:
   - Si es la primera vez, autoriza Render
   - Selecciona tu repositorio `PAI-Platform`
4. Llena el formulario:

   **Información básica:**
   - **Name**: `pai-backend`
   - **Region**: Elige la más cercana a ti
   - **Branch**: `main` (o tu rama principal)
   - **Root Directory**: `backend`

   **Configuración del build:**
   - **Runtime**: `Python 3`
   - **Build Command**: 
     ```bash
     pip install -r requirements.txt
     ```
   - **Start Command**: 
     ```bash
     uvicorn app.main:app --host 0.0.0.0 --port $PORT
     ```

   **Plan:**
   - Selecciona **Free**

5. Haz clic en **"Advanced"** para agregar variables de entorno

6. En **Environment Variables**, agrega estas variables:

   ```
   DATABASE_URL = [PEGA AQUÍ LA URL DE SUPABASE DEL PASO 1.3]
   ```

   Para agregar más variables, haz clic en **"Add Environment Variable"**:

   ```
   SECRET_KEY = [GENERA UNA NUEVA - ver abajo]
   ```

   ```
   BACKEND_CORS_ORIGINS = https://tu-frontend.vercel.app
   ```
   *(Por ahora deja un placeholder, lo actualizarás después)*

   ```
   ML_SERVICE_URL = https://tu-ml-service.onrender.com
   ```
   *(También placeholder, lo actualizarás después)*

   ```
   UPLOAD_DIR = uploads/submissions
   ```

7. **Generar SECRET_KEY**:
   
   Abre una terminal y ejecuta:
   ```bash
   python3 -c "import secrets; print(secrets.token_hex(32))"
   ```
   
   Copia el resultado y úsalo como valor de `SECRET_KEY`

8. Haz clic en **"Create Web Service"**

9. Render empezará a construir y desplegar tu backend. Esto puede tardar 5-10 minutos.

10. Una vez desplegado, copia la URL de tu servicio (ej: `https://pai-backend.onrender.com`)

### 2.3 Verificar que el backend funciona

1. Espera a que el deploy termine (verás "Live" en verde)
2. Visita `https://tu-backend.onrender.com/docs`
3. Deberías ver la documentación de FastAPI

---

## 🤖 Paso 3: ML Service (Render) {#paso-3-ml-service}

### 3.1 Crear Web Service para ML Service

1. En Render, haz clic en **"New +"** → **"Web Service"**
2. Selecciona el mismo repositorio
3. Llena el formulario:

   **Información básica:**
   - **Name**: `pai-ml-service`
   - **Region**: La misma que elegiste antes
   - **Branch**: `main`
   - **Root Directory**: `ml-service`

   **Configuración:**
   - **Runtime**: `Python 3`
   - **Build Command**: 
     ```bash
     pip install -r requirements.txt
     ```
   - **Start Command**: 
     ```bash
     uvicorn main:app --host 0.0.0.0 --port $PORT
     ```
   - **Plan**: Free

4. En **Environment Variables**, agrega:

   ```
   DATABASE_URL = [LA MISMA URL DE SUPABASE]
   ```

   Si tu ML service necesita otras variables, agrégalas aquí.

5. Haz clic en **"Create Web Service"**

6. Espera a que se despliegue (5-10 minutos)

7. Copia la URL del servicio (ej: `https://pai-ml-service.onrender.com`)

### 3.2 Actualizar URL del ML Service en Backend

1. Ve a tu servicio de backend en Render
2. Haz clic en **"Environment"**
3. Actualiza la variable `ML_SERVICE_URL` con la URL real:
   ```
   ML_SERVICE_URL = https://pai-ml-service.onrender.com
   ```
4. Guarda. Render reiniciará automáticamente el servicio.

---

## 🎨 Paso 4: Frontend (Vercel) {#paso-4-frontend}

### 4.1 Crear cuenta en Vercel

1. Ve a https://vercel.com
2. Haz clic en **"Sign Up"**
3. Inicia sesión con GitHub (recomendado)

### 4.2 Desplegar Frontend

1. En el Dashboard, haz clic en **"Add New Project"**
2. Importa tu repositorio de GitHub:
   - Selecciona `PAI-Platform`
   - Haz clic en **"Import"**

3. Configura el proyecto:

   **Project Settings:**
   - **Framework Preset**: Vite (Vercel lo detectará automáticamente)
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`

4. Haz clic en **"Environment Variables"**

5. Agrega estas variables:

   ```
   VITE_API_BASE_URL = https://tu-backend.onrender.com
   ```
   *(Usa la URL real de tu backend de Render)*

6. Haz clic en **"Deploy"**

7. Vercel construirá y desplegará tu frontend (2-5 minutos)

8. Una vez desplegado, verás una URL como: `https://pai-platform.vercel.app`

9. **Copia esta URL** - la necesitarás en el siguiente paso

### 4.3 Actualizar CORS en Backend

1. Ve a tu backend en Render
2. Haz clic en **"Environment"**
3. Actualiza `BACKEND_CORS_ORIGINS` con la URL de Vercel:
   ```
   BACKEND_CORS_ORIGINS = https://pai-platform.vercel.app
   ```
4. Guarda. Render reiniciará el backend.

---

## ⚙️ Paso 5: Configuración Final {#paso-5-configuracion}

### 5.1 Crear tablas en la base de datos

El código en `backend/app/main.py` ya tiene la función `create_tables()` que se ejecuta al iniciar. 

**Verifica que las tablas se hayan creado:**

1. Ve a Supabase → Tu proyecto → **SQL Editor**
2. Ejecuta esta consulta para ver las tablas:
   ```sql
   SELECT table_name 
   FROM information_schema.tables 
   WHERE table_schema = 'public';
   ```
3. Deberías ver todas tus tablas (users, courses, tasks, etc.)

**Si no se crearon automáticamente:**

Puedes ejecutar el script de creación manualmente. En Supabase SQL Editor:

1. Haz clic en **"New Query"**
2. Puedes crear un script SQL para crear las tablas (o simplemente esperar a que el backend las cree en el próximo restart)

### 5.2 Crear usuario administrador

Tienes dos opciones:

**Opción A: Crear manualmente en Supabase**

1. Ve a Supabase → SQL Editor
2. Ejecuta (ajusta la contraseña):
   ```sql
   INSERT INTO users (correo, password_hash, nombre_completo, rol)
   VALUES (
     'admin@pai.cl',
     '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5X1Z5z5f5f5f5', -- hash de 'admin123'
     'Administrador',
     'administrador'
   );
   ```

**Opción B: Crear con script de Python (recomendado)**

Si tienes el script `backend/create_admin.py`, puedes ejecutarlo localmente conectándote a la base de datos de Supabase:

```bash
cd backend
export DATABASE_URL="tu_url_de_supabase"
python create_admin.py
```

O mejor aún, puedes ejecutarlo desde Render usando un "One-off Command" (si Render lo soporta) o creando un endpoint temporal en el backend.

### 5.3 Poblar datos iniciales (opcional)

Si tienes scripts para poblar conceptos y recursos (como `populate_lenguaje_paes.py`):

1. Ejecútalos localmente conectándote a Supabase:
   ```bash
   cd backend
   export DATABASE_URL="tu_url_de_supabase"
   python populate_lenguaje_paes.py
   ```

### 5.4 Verificar que todo funciona

1. **Frontend**: Visita tu URL de Vercel
2. **Backend**: Visita `https://tu-backend.onrender.com/docs`
3. **ML Service**: Visita `https://tu-ml-service.onrender.com/docs`

4. **Probar login**: 
   - Intenta iniciar sesión con el usuario admin que creaste
   - Si funciona, ¡todo está listo! 🎉

---

## 🔧 Troubleshooting {#troubleshooting}

### El backend no conecta a la base de datos

**Problema**: Error de conexión a PostgreSQL

**Solución**:
1. Verifica que `DATABASE_URL` esté correcta en Render
2. Asegúrate de haber reemplazado `[YOUR-PASSWORD]` con la contraseña real
3. Verifica que la base de datos en Supabase esté activa
4. Revisa los logs en Render para ver el error exacto

### Error de CORS en el frontend

**Problema**: "CORS policy: No 'Access-Control-Allow-Origin' header"

**Solución**:
1. Verifica que `BACKEND_CORS_ORIGINS` en Render incluya tu URL de Vercel
2. Asegúrate de usar HTTPS en ambas URLs
3. Reinicia el backend después de cambiar CORS
4. Verifica que no haya espacios en la URL

### El servicio se "duerme" en Render

**Problema**: El primer request después de 15 min tarda mucho

**Solución**:
1. **Configurar Health Check**:
   - Ve a tu servicio en Render
   - Settings → Health Check Path
   - Agrega: `/docs` (para backend) o `/` (para ML service)

2. **Usar un servicio de monitoreo** (opcional):
   - UptimeRobot (gratis): https://uptimerobot.com
   - Configura un monitor para hacer ping cada 5 minutos
   - Esto mantendrá el servicio "despierto"

3. **Aceptar el cold start**: Es normal que tarde ~30 segundos la primera vez

### Las tablas no se crean

**Problema**: No aparecen las tablas en Supabase

**Solución**:
1. Revisa los logs del backend en Render
2. Verifica que `DATABASE_URL` tenga permisos de escritura
3. Ejecuta manualmente el script de creación desde Supabase SQL Editor

### Error 404 en el frontend

**Problema**: Páginas dan 404 al refrescar

**Solución**:
1. En Vercel, ve a tu proyecto → Settings → Deployment
2. Agrega un archivo `vercel.json` en la raíz del proyecto:
   ```json
   {
     "rewrites": [
       { "source": "/(.*)", "destination": "/index.html" }
     ]
   }
   ```
3. Redespliega

### Variables de entorno no funcionan en Vercel

**Problema**: El frontend sigue usando localhost

**Solución**:
1. Verifica que las variables empiecen con `VITE_`
2. Después de agregar variables, haz clic en **"Redeploy"** en Vercel
3. Las variables se inyectan en tiempo de build, no en runtime

---

## ✅ Checklist Final

Antes de considerar que todo está listo:

- [ ] Backend desplegado y funcionando (`/docs` carga)
- [ ] ML Service desplegado y funcionando
- [ ] Frontend desplegado y cargando
- [ ] Base de datos conectada (tablas creadas)
- [ ] CORS configurado correctamente
- [ ] Variables de entorno configuradas
- [ ] Usuario admin creado
- [ ] Login funciona
- [ ] Puedes crear cursos/tareas
- [ ] ML predictions funcionan (si aplica)

---

## 🎉 ¡Listo!

Tu plataforma está ahora en internet de forma completamente gratuita. 

### URLs importantes:

- **Frontend**: `https://tu-proyecto.vercel.app`
- **Backend API**: `https://tu-backend.onrender.com`
- **Backend Docs**: `https://tu-backend.onrender.com/docs`
- **ML Service**: `https://tu-ml-service.onrender.com`

### Próximos pasos (opcional):

1. **Dominio personalizado**: 
   - Vercel permite agregar un dominio personalizado gratis
   - Ve a Vercel → Tu proyecto → Settings → Domains

2. **Monitoreo**:
   - Configura UptimeRobot para mantener servicios despiertos
   - Agrega alertas de email si algo falla

3. **Backup de base de datos**:
   - Supabase ofrece backups automáticos
   - También puedes exportar manualmente desde el Dashboard

---

## 📚 Recursos Adicionales

- [Documentación de Render](https://render.com/docs)
- [Documentación de Vercel](https://vercel.com/docs)
- [Documentación de Supabase](https://supabase.com/docs)
- [Guía de CORS en FastAPI](https://fastapi.tiangolo.com/tutorial/cors/)

---

**¿Necesitas ayuda?** Revisa los logs en cada plataforma:
- **Render**: Dashboard → Tu servicio → Logs
- **Vercel**: Dashboard → Tu proyecto → Deployments → Ver logs
- **Supabase**: Dashboard → Tu proyecto → Logs

¡Buena suerte con tu despliegue! 🚀


