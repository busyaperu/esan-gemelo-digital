# 🚀 COMANDOS EXACTOS PARA WINDOWS + TOGETHER.AI

## PASO A PASO (copia y pega línea por línea)

### 1. Abrir PowerShell en VS Code (Terminal > New Terminal)

### 2. Ir a tu directorio:
```powershell
cd C:\a-esan-gemelo
```

### 3. Crear entorno virtual:
```powershell
python -m venv venv
```

### 4. Activar entorno:
```powershell
.\venv\Scripts\activate
```

**Si da error de permisos, ejecuta esto primero:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 5. Instalar paquetes:
```powershell
pip install fastapi uvicorn chromadb openai pypdf2 sentence-transformers python-multipart
```

**Esto toma 2-3 minutos. Espera a que termine.**

### 6. Configurar API Key de Together.ai:
```powershell
$env:TOGETHER_API_KEY="pon-tu-key-aqui"
```

**IMPORTANTE:** Reemplaza `pon-tu-key-aqui` con tu API key real de Together.ai

**¿No tienes key?** Obtenerla aquí: https://api.together.xyz/

### 7. Ejecutar el servidor:
```powershell
python app_con_huachaferia.py
```

### 8. Abrir navegador:
```
http://localhost:8000
```

---

## VERSIÓN COPY-PASTE (TODO DE UNA VEZ)

```powershell
cd C:\a-esan-gemelo
python -m venv venv
.\venv\Scripts\activate
pip install fastapi uvicorn chromadb openai pypdf2 sentence-transformers python-multipart
$env:TOGETHER_API_KEY="TU-KEY-DE-TOGETHER-AQUI"
python app_con_huachaferia.py
```

**Reemplaza:** `TU-KEY-DE-TOGETHER-AQUI` con tu key real

---

## QUÉ VERÁS CUANDO FUNCIONE

```
🎪 GEMELO DIGITAL con HUACHAFERÍA (Together.ai)
💰 Costo: ~$0.88/millón tokens (17x más barato que Claude)

INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

---

## PARA DETENER EL SERVIDOR

Presiona: `Ctrl + C`

---

## SI ALGO FALLA

### Error: "python no se reconoce"
```powershell
# Usa py en lugar de python
py -m venv venv
```

### Error: "pip no se reconoce"
```powershell
python -m pip install ...
```

### Error al activar venv
```powershell
# Ejecuta como Administrador primero:
Set-ExecutionPolicy RemoteSigned
# Luego vuelve a intentar
```

### Dependencias fallan al instalar
```powershell
# Actualiza pip primero
python -m pip install --upgrade pip
# Luego vuelve a instalar
pip install fastapi uvicorn chromadb openai pypdf2 sentence-transformers python-multipart
```

---

## ¿TODO INSTALADO? AHORA ÚSALO:

1. **Subir PDF** del libro de Coleman
2. **Seleccionar personalidad** (usa el británico primero)
3. **Hacer pregunta:** "¿Cuándo se fundó ESAN?"
4. **Ver sus caras** cuando lean la respuesta pomposa
5. **Revelar el truco** después de 3-4 preguntas

---

## VENTAJAS DE TOGETHER.AI

✅ **17x más barato** que Claude
✅ **API compatible con OpenAI** (fácil de usar)
✅ **Modelos open source** (Llama, Mixtral)
✅ **Sin rate limits agresivos**
✅ **Perfecto para demos**

**Costo estimado de tu demo:** ~$0.10 - $0.50 total

---

**¡LISTO PARA DESTRUIR ACOMPLEJADOS!** 🎪
