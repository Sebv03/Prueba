# 🚀 Resumen Rápido: Desplegar PAI Gratis

## 🎯 La Opción Más Fácil (100% Gratis)

**Render + Vercel + Supabase** - No requiere tarjeta de crédito

### Componentes:

| Componente | Dónde | Costo |
|------------|-------|-------|
| **Base de Datos** | Supabase | ✅ Gratis (500MB) |
| **Backend API** | Render | ✅ Gratis (se duerme después de 15 min) |
| **ML Service** | Render | ✅ Gratis (se duerme después de 15 min) |
| **Frontend** | Vercel | ✅ Gratis ilimitado |

---

## ⚡ Pasos Rápidos

### 1️⃣ Base de Datos (5 minutos)

1. Ir a https://supabase.com
2. Crear cuenta con GitHub
3. "New Project" → Llenar formulario
4. **Copiar DATABASE_URL** de Settings → Database → Connection String (URI)

### 2️⃣ Backend (10 minutos)

1. Ir a https://render.com
2. Crear cuenta con GitHub
3. "New +" → "Web Service"
4. Conectar repositorio GitHub
5. Configurar:
   - Name: `pai-backend`
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Variables de entorno:
   ```
   DATABASE_URL = [URL de Supabase]
   SECRET_KEY = [generar con: python3 -c "import secrets; print(secrets.token_hex(32))"]
   BACKEND_CORS_ORIGINS = https://tu-frontend.vercel.app
   ML_SERVICE_URL = https://tu-ml-service.onrender.com
   ```
7. Guardar y esperar deploy

### 3️⃣ ML Service (10 minutos)

1. En Render: "New +" → "Web Service"
2. Mismo repositorio
3. Configurar:
   - Name: `pai-ml-service`
   - Root Directory: `ml-service`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Variable: `DATABASE_URL = [URL de Supabase]`
5. Copiar URL del servicio

### 4️⃣ Frontend (5 minutos)

1. Ir a https://vercel.com
2. Crear cuenta con GitHub
3. "Add New Project"
4. Importar repositorio
5. Configurar:
   - Root Directory: `frontend`
   - Build Command: `npm run build`
   - Output Directory: `dist`
6. Variable de entorno:
   ```
   VITE_API_BASE_URL = https://tu-backend.onrender.com
   ```
7. Deploy y copiar URL

### 5️⃣ Actualizar CORS (2 minutos)

1. En Render → Backend → Environment
2. Actualizar `BACKEND_CORS_ORIGINS` con URL de Vercel
3. Guardar (se reinicia automáticamente)

---

## 📋 URLs Finales

- **Frontend**: `https://tu-proyecto.vercel.app`
- **Backend**: `https://tu-backend.onrender.com`
- **Backend Docs**: `https://tu-backend.onrender.com/docs`
- **ML Service**: `https://tu-ml-service.onrender.com`

---

## ⚠️ Notas Importantes

1. **Se duerme**: Los servicios de Render se duermen después de 15 min de inactividad. El primer request después puede tardar ~30 segundos.

2. **Generar SECRET_KEY**: 
   ```bash
   python3 -c "import secrets; print(secrets.token_hex(32))"
   ```

3. **Variables de entorno**:
   - Frontend: Deben empezar con `VITE_`
   - Después de cambiar variables en Vercel, hacer "Redeploy"

4. **Crear admin**: Ejecutar `backend/create_admin.py` localmente conectándose a Supabase:
   ```bash
   export DATABASE_URL="url_de_supabase"
   python backend/create_admin.py
   ```

---

## 🐛 Problemas Comunes

**CORS Error**: Verifica que `BACKEND_CORS_ORIGINS` tenga la URL correcta de Vercel

**No conecta a BD**: Verifica que `DATABASE_URL` tenga la contraseña reemplazada correctamente

**Frontend usa localhost**: Verifica que la variable `VITE_API_BASE_URL` esté configurada y haz "Redeploy"

**Servicio dormido**: Configura Health Check en Render o usa UptimeRobot

---

## 📚 Guía Completa

Para más detalles, ver: `GUIA_DESPLIEGUE_GRATIS_PASO_A_PASO.md`

---

## ✅ Checklist

- [ ] Supabase creado y DATABASE_URL copiada
- [ ] Backend desplegado en Render
- [ ] ML Service desplegado en Render
- [ ] Frontend desplegado en Vercel
- [ ] CORS actualizado en backend
- [ ] Tablas creadas en base de datos
- [ ] Usuario admin creado
- [ ] Login funciona

---

¡Listo para desplegar! 🚀


