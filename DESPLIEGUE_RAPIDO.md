# 🚀 Guía Rápida de Despliegue - Plataforma PAI

Guía paso a paso simplificada para subir tu plataforma a internet GRATIS.

---

## ⚡ Opción Recomendada: Railway (Todo en uno)

### Paso 1: Preparar el Proyecto

1. **Asegúrate de que tu código esté en GitHub**
   ```bash
   git add .
   git commit -m "Preparar para despliegue"
   git push origin main
   ```

2. **Archivos ya creados** (no necesitas hacer nada más):
   - ✅ `backend/Procfile` - Para Railway/Render
   - ✅ `ml-service/Procfile` - Para ML Service
   - ✅ `railway.json` - Configuración de Railway
   - ✅ `render.yaml` - Configuración de Render

### Paso 2: Crear Cuenta y Desplegar en Railway

1. **Ve a Railway**: https://railway.app
2. **Inicia sesión con GitHub**
3. **Crea Base de Datos PostgreSQL**:
   - Click en "New" → "Database" → "Add PostgreSQL"
   - Anota la URL de conexión (aparece automáticamente)

4. **Desplegar Backend**:
   - Click en "New" → "GitHub Repo"
   - Selecciona tu repositorio
   - En "Settings":
     - **Root Directory**: `backend`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - Ve a "Variables" y agrega:
     ```
     DATABASE_URL=<pega_la_url_de_postgresql>
     SECRET_KEY=<genera_una_nueva: python -c "import secrets; print(secrets.token_hex(32))">
     BACKEND_CORS_ORIGINS=https://tu-frontend.vercel.app
     ML_SERVICE_URL=<la_agregarás_después>
     ```
   - Railway desplegará automáticamente

5. **Desplegar ML Service**:
   - Repite el paso anterior pero:
     - **Root Directory**: `ml-service`
     - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - Copia la URL del servicio (ej: `https://pai-ml-service.railway.app`)
   - Vuelve al Backend y actualiza `ML_SERVICE_URL` con esta URL

6. **Copiar URLs**:
   - Backend: `https://tu-backend.railway.app`
   - ML Service: `https://tu-ml-service.railway.app`

### Paso 3: Desplegar Frontend en Vercel

1. **Ve a Vercel**: https://vercel.com
2. **Inicia sesión con GitHub**
3. **Importa tu repositorio**:
   - Click en "Add New Project"
   - Selecciona tu repositorio
   - Configuración:
     - **Root Directory**: `frontend`
     - **Framework Preset**: Vite
     - **Build Command**: `npm run build`
     - **Output Directory**: `dist`
4. **Variables de entorno**:
   ```
   VITE_API_BASE_URL=https://tu-backend.railway.app
   VITE_ML_SERVICE_URL=https://tu-ml-service.railway.app
   ```
5. **Deploy** - Vercel desplegará automáticamente
6. **Copia la URL del frontend** (ej: `https://tu-proyecto.vercel.app`)

### Paso 4: Actualizar CORS

1. Vuelve a Railway → Tu Backend → Variables
2. Actualiza `BACKEND_CORS_ORIGINS` con la URL de Vercel:
   ```
   https://tu-proyecto.vercel.app
   ```
3. Railway reiniciará automáticamente

### Paso 5: Configurar Base de Datos

Las tablas se crearán automáticamente al iniciar el backend (código en `main.py`).

Para crear un usuario admin:

1. En Railway → Tu Backend → Deployments → Último deployment
2. Click en "View Logs"
3. O conecta directamente con Railway CLI:
   ```bash
   railway connect postgres
   psql
   ```

O crea un script rápido que puedas ejecutar:

**`backend/init_admin.py`**:
```python
from app.db.session import SessionLocal
from app.models.user import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
db = SessionLocal()

admin = User(
    correo="admin@pai.cl",
    password_hash=pwd_context.hash("admin123"),
    nombre_completo="Administrador",
    rol="administrador"
)
db.add(admin)
db.commit()
print("✅ Admin creado")
db.close()
```

Ejecútalo en Railway con "New Terminal" o localmente con las variables de entorno.

---

## 🎯 Checklist Final

- [ ] Backend desplegado en Railway
- [ ] ML Service desplegado en Railway
- [ ] Frontend desplegado en Vercel
- [ ] CORS configurado correctamente
- [ ] Variables de entorno configuradas
- [ ] Base de datos conectada
- [ ] Tablas creadas
- [ ] Usuario admin creado
- [ ] Todo funciona correctamente

---

## 🔧 Solución de Problemas

### Backend no inicia
- Verifica que `DATABASE_URL` sea correcta
- Revisa los logs en Railway
- Asegúrate de que todas las dependencias estén en `requirements.txt`

### Error de CORS
- Verifica `BACKEND_CORS_ORIGINS` incluye la URL exacta de Vercel
- Asegúrate de usar HTTPS (no HTTP)
- Reinicia el backend después de cambiar CORS

### Frontend no conecta al backend
- Verifica `VITE_API_BASE_URL` en Vercel
- Asegúrate de reconstruir el frontend (Vercel lo hace automáticamente)
- Revisa la consola del navegador para errores

### Base de datos no conecta
- Verifica que `DATABASE_URL` esté completa y correcta
- En Railway, usa la "Connection URL" (no Internal URL)
- Verifica que la base de datos esté activa

---

## 📚 Recursos

- [Guía Completa de Despliegue](./GUIA_DESPLIEGUE_GRATUITO.md)
- [Documentación de Railway](https://docs.railway.app)
- [Documentación de Vercel](https://vercel.com/docs)

---

## 💡 Tips

1. **Usa variables de entorno** - Nunca hardcodees URLs o secretos
2. **Revisa los logs** - Railway y Vercel muestran logs detallados
3. **Prueba localmente primero** - Asegúrate de que todo funcione antes de desplegar
4. **Guarda tus URLs** - Anota todas las URLs importantes
5. **Genera nuevas SECRET_KEY** - Usa una diferente para producción

¡Listo! Tu plataforma debería estar funcionando en internet. 🎉

