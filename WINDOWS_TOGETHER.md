# INSTRUCCIONES WINDOWS - TOGETHER.AI

## PASO 1: Instalar dependencias

```powershell
cd C:\a-esan-gemelo

# Crear entorno virtual
python -m venv venv

# Activar (PowerShell)
.\venv\Scripts\activate

# Instalar paquetes
pip install fastapi uvicorn chromadb openai pypdf2 sentence-transformers python-multipart
```

## PASO 2: Configurar API Key de Together.ai

### PowerShell:
```powershell
$env:TOGETHER_API_KEY="tu-api-key-de-together-aqui"
```

### CMD:
```cmd
set TOGETHER_API_KEY=tu-api-key-de-together-aqui
```

## PASO 3: Ejecutar

```powershell
python app_con_huachaferia.py
```

Abrir navegador: **http://localhost:8000**

---

## VERSIÓN ULTRA RÁPIDA (TODO EN UNO)

```powershell
cd C:\a-esan-gemelo
python -m venv venv
.\venv\Scripts\activate
pip install fastapi uvicorn chromadb openai pypdf2 sentence-transformers python-multipart
$env:TOGETHER_API_KEY="TU-KEY-AQUI"
python app_con_huachaferia.py
```

---

## Obtener API Key de Together.ai

1. Ir a: https://api.together.xyz/
2. Crear cuenta (gratis)
3. Copiar API key del dashboard
4. Pegar en el comando arriba

**NOTA:** Together.ai es MUCHO más barato que Claude:
- Llama 70B: ~$0.88 por millón de tokens
- Claude: ~$15 por millón de tokens

---

## Modelos disponibles en Together.ai

El código usa por defecto:
- `meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo`

Alternativas (cambiar en el código):
- `mistralai/Mixtral-8x7B-Instruct-v0.1` (más rápido)
- `meta-llama/Meta-Llama-3.1-405B-Instruct-Turbo` (más potente, más caro)

---

## Error común: "pip no reconocido"

Si te sale ese error:
```powershell
python -m pip install fastapi uvicorn chromadb openai pypdf2 sentence-transformers python-multipart
```

---

## Si PowerShell da error de permisos

```powershell
# Ejecutar como Administrador
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Luego volver a intentar.
