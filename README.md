# ai-sunat

Asistente de IA especializado en normativa tributaria peruana. Consulta el Código Tributario, IGV, Impuesto a la Renta y regímenes tributarios (RUS, MYPE, Régimen General) citando los artículos y resoluciones SUNAT correspondientes.

## Características

- Cliente LLM unificado compatible con **OpenAI** y **Google Gemini**
- Respuestas estructuradas con **Pydantic** (artículo citado, nivel de confianza, flag de contador CPC)
- Lógica de reintentos con backoff exponencial
- Conteo de tokens con `tiktoken`
- Carga de variables de entorno con `python-dotenv`

## Estructura del proyecto

```
ai-sunat/
├── src/
│   ├── agents/
│   │   └── promts.py       # System prompt para SUNAT AI
│   ├── clients/
│   │   └── client_llm.py   # Cliente LLM unificado (OpenAI / Gemini)
│   ├── models/
│   │   └── schemas.py      # Schemas Pydantic para salidas estructuradas
│   └── rag/
│       └── pipeline.py     # Pipeline principal de consultas tributarias
├── pyproject.toml
├── uv.lock
└── .env                    # Variables de entorno (no se sube al repo)
```

## Requisitos

- Python >= 3.11
- [uv](https://docs.astral.sh/uv/) como gestor de paquetes

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/jochochoque/ai-sunat.git
cd ai-sunat
```

### 2. Instalar uv (si no lo tienes)

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 3. Crear el entorno virtual e instalar dependencias

```bash
uv sync
```

Esto crea automáticamente un entorno virtual en `.venv/` e instala todas las dependencias declaradas en `pyproject.toml` usando el lockfile `uv.lock`.

## Variables de entorno

Crea un archivo `.env` en la raíz del proyecto con las siguientes claves:

```env
# Requerida para usar OpenAI (GPT-4o, GPT-4o-mini, etc.)
OPENAI_API_KEY=sk-...

# Requerida solo si usas el proveedor Gemini
GOOGLE_API_KEY=AI...
```

> El archivo `.env` está incluido en `.gitignore` y nunca se sube al repositorio.

## Uso

Ejecutar el pipeline de demostración con dos consultas tributarias de prueba:

```bash
uv run python src/rag/pipeline.py
```

El script realiza dos consultas de ejemplo:
1. Régimen tributario recomendado para una bodega con S/5,000 de ventas mensuales.
2. Optimización tributaria para una SA con facturación de $2M anuales (activa el flag `requiere_contador`).

## Dependencias

| Paquete | Versión mínima | Uso |
|---|---|---|
| `openai` | 2.33.0 | Cliente para modelos GPT |
| `google-generativeai` | 0.8.6 | Cliente para modelos Gemini |
| `pydantic` | 2.13.3 | Validación y structured outputs |
| `python-dotenv` | 1.2.2 | Carga de variables de entorno |
| `tiktoken` | 0.12.0 | Conteo de tokens |

## Proveedores soportados

| Proveedor | Enum | Modelos de ejemplo |
|---|---|---|
| OpenAI | `Proveedor.OPENAI` | `gpt-4o`, `gpt-4o-mini` |
| Google Gemini | `Proveedor.GEMINI` | `gemini-1.5-flash`, `gemini-1.5-pro` |

El proveedor por defecto es OpenAI. Para cambiar de proveedor, instancia `LLMClient` con el parámetro correspondiente:

```python
from clients.client_llm import LLMClient, Proveedor

cliente = LLMClient(
    proveedor=Proveedor.GEMINI,
    modelo="gemini-1.5-flash",
)
```

## Aviso legal

Las respuestas generadas por este sistema son orientativas. Consulta con un contador público certificado (CPC) para validar su aplicación a casos específicos.
