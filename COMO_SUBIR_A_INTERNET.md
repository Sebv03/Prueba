# 🌐 Cómo Subir la Plataforma PAI a Internet Gratis

## 📚 Guías Disponibles

Tienes **3 guías** para elegir según tu necesidad:

### 1. 🚀 **RESUMEN RÁPIDO** (5 minutos de lectura)
**Archivo**: `RESUMEN_DESPLIEGUE_GRATIS.md`
- Pasos esenciales
- Comandos clave
- Checklist rápido
- ✅ **Empieza aquí si quieres lo más rápido**

### 2. 📖 **GUÍA PASO A PASO** (20 minutos de lectura)
**Archivo**: `GUIA_DESPLIEGUE_GRATIS_PASO_A_PASO.md`
- Explicación detallada de cada paso
- Capturas de pantalla conceptuales
- Troubleshooting completo
- ✅ **Recomendada si es tu primera vez**

### 3. 📋 **GUÍA COMPLETA** (Opciones múltiples)
**Archivo**: `GUIA_DESPLIEGUE_GRATUITO.md`
- Comparación de todas las opciones
- Railway, Render, Supabase, Vercel
- Ventajas y desventajas
- ✅ **Si quieres comparar opciones**

---

## 🎯 Recomendación: Empieza Aquí

### Opción Más Fácil (100% Gratis)

1. **Base de Datos** → Supabase (gratis, ilimitado)
2. **Backend** → Render (gratis, se duerme después de 15 min)
3. **ML Service** → Render (gratis)
4. **Frontend** → Vercel (gratis, ilimitado)

**Tiempo estimado**: 30-45 minutos
**Costo**: $0 USD

---

## ⚡ Inicio Rápido

### Paso 1: Lee el Resumen Rápido
```bash
# Abre este archivo:
RESUMEN_DESPLIEGUE_GRATIS.md
```

### Paso 2: Sigue los Pasos
El resumen tiene un checklist paso a paso que puedes seguir.

### Paso 3: Si tienes problemas
Revisa la sección "Troubleshooting" en:
```
GUIA_DESPLIEGUE_GRATIS_PASO_A_PASO.md
```

---

## 🔗 Links Importantes

### Servicios Gratuitos:

- **Supabase** (Base de Datos): https://supabase.com
- **Render** (Backend/ML): https://render.com
- **Vercel** (Frontend): https://vercel.com
- **Railway** (Alternativa todo-en-uno): https://railway.app

---

## 📦 Lo que Necesitas Antes

✅ Tu código en GitHub  
✅ Procfile en `backend/` y `ml-service/` (✅ ya existen)  
✅ `requirements.txt` en backend y ml-service (✅ ya existen)  
✅ Variables de entorno configuradas en código (✅ ya está)

---

## ⏱️ Tiempo por Componente

| Componente | Tiempo Estimado |
|------------|----------------|
| Crear cuenta Supabase | 2 min |
| Configurar base de datos | 3 min |
| Desplegar Backend (Render) | 10 min |
| Desplegar ML Service (Render) | 10 min |
| Desplegar Frontend (Vercel) | 5 min |
| Configurar variables/CORS | 5 min |
| **TOTAL** | **~35 minutos** |

---

## 🆘 ¿Necesitas Ayuda?

### Problemas Comunes:

1. **Error de CORS**: 
   - Verifica que `BACKEND_CORS_ORIGINS` tenga la URL de Vercel
   - Usa HTTPS en ambas URLs

2. **No conecta a base de datos**:
   - Verifica que `DATABASE_URL` tenga la contraseña correcta
   - Reemplaza `[YOUR-PASSWORD]` en la URL de Supabase

3. **Frontend sigue usando localhost**:
   - Verifica que `VITE_API_BASE_URL` esté configurada
   - Haz "Redeploy" en Vercel después de cambiar variables

4. **Servicio se duerme**:
   - Normal en Render (plan gratuito)
   - Configura Health Check o usa UptimeRobot

### Revisa los Logs:

- **Render**: Dashboard → Tu servicio → Logs
- **Vercel**: Dashboard → Tu proyecto → Deployments → Ver logs
- **Supabase**: Dashboard → Tu proyecto → Logs

---

## 📊 Comparación Rápida de Opciones

| Opción | Facilidad | Costo | Se Duerme | Recomendado Para |
|--------|-----------|-------|-----------|------------------|
| **Render + Vercel + Supabase** | ⭐⭐⭐⭐ | $0 | Sí (Render) | Principiantes |
| **Railway Todo** | ⭐⭐⭐⭐⭐ | $5/mes crédito | No | Quienes quieren facilidad |
| **Render + Vercel + Supabase DB** | ⭐⭐⭐⭐ | $0 | Sí (Render) | Máximo gratis |

---

## ✅ Checklist de Preparación

Antes de empezar, asegúrate:

- [ ] Tu código está en GitHub
- [ ] Tienes acceso a tu repositorio
- [ ] Has probado la aplicación localmente
- [ ] Conoces las credenciales de admin que quieres usar
- [ ] Tienes ~45 minutos disponibles

---

## 🎉 Después del Despliegue

Una vez desplegado:

1. ✅ Probar login
2. ✅ Crear un curso
3. ✅ Verificar que ML funciona
4. ✅ Probar en móvil
5. ✅ Compartir la URL con otros

---

## 📝 Notas Finales

- **Los servicios gratis de Render se duermen** después de 15 min. Es normal y el primer request después puede tardar ~30 segundos.

- **Supabase** ofrece 500MB gratis de PostgreSQL, suficiente para empezar.

- **Vercel** es excelente para frontend: CDN global, SSL automático, deploy instantáneo.

- **Todas las URLs serán HTTPS** automáticamente - no necesitas configurar SSL.

---

## 🚀 ¡Empieza Ahora!

1. Abre `RESUMEN_DESPLIEGUE_GRATIS.md`
2. Sigue los pasos
3. ¡Tu plataforma estará en internet en menos de 1 hora!

---

**¿Preguntas?** Revisa las guías detalladas o los logs de cada servicio.

¡Buena suerte! 🎉


