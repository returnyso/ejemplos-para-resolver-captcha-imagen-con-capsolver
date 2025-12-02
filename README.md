# CapSolver ImageToTextTask - Demos en Python

Colección de demos en Python para resolver CAPTCHAs de imagen usando la API **ImageToTextTask** de [CapSolver](https://www.capsolver.com/).

## Descripción

Este proyecto contiene demos interactivos para cada módulo de OCR disponible en CapSolver. Cada demo incluye una imagen de ejemplo embebida en base64 para pruebas rápidas sin necesidad de archivos externos.

## Requisitos

- Python 3.8+
- Cuenta en [CapSolver](https://www.capsolver.com/) con API Key

## Instalación

```powershell
# Clonar o descargar el proyecto
cd capsolver-image-to-text-demo

# Instalar dependencias
pip install -r requirements.txt
```

## Configuración

Configura tu API Key de CapSolver usando una de estas opciones:

**Opción 1: Variable de entorno (PowerShell)**
```powershell
$env:CAPSOLVER_API_KEY = "TU_API_KEY"
```

**Opción 2: Archivo .env**
```
CAPSOLVER_API_KEY=TU_API_KEY
```

## Uso

Cada módulo tiene su propio script demo interactivo:

```powershell
# Ejecutar demo de un módulo específico
python modulos/common/demo_common.py
python modulos/number/demo_number.py
python modulos/module_001/demo_resolver_captcha_modulo_001.py
python modulos/module_020/demo_resolver_captcha_module_020.py
# ... etc
```

Al ejecutar un demo:
1. El script te preguntará si quieres usar la imagen de ejemplo embebida o cargar tu propia imagen
2. Envía la petición a la API de CapSolver
3. Muestra el texto reconocido (solución del CAPTCHA)

## Módulos Disponibles

| Módulo | Descripción | Uso |
|--------|-------------|-----|
| `common` | OCR general para texto alfanumérico | Una sola imagen |
| `number` | OCR optimizado para números | Hasta 9 imágenes |
| `module_001` - `module_032` | Módulos especializados para tipos específicos de CAPTCHA | Una sola imagen |

## Estructura del Proyecto

```
capsolver-image-to-text-demo/
├── modulos/
│   ├── common/
│   │   └── demo_common.py
│   ├── number/
│   │   └── demo_number.py
│   ├── module_001/
│   │   └── demo_resolver_captcha_modulo_001.py
│   ├── module_002/
│   │   └── demo_resolver_captcha_module_002.py
│   └── ... (hasta module_032)
├── .env                 # Tu API Key (crear manualmente)
├── requirements.txt
└── README.md
```

## Cómo Funciona

Cada demo realiza una petición HTTP POST a `https://api.capsolver.com/createTask`:

```json
{
    "clientKey": "TU_API_KEY",
    "task": {
        "type": "ImageToTextTask",
        "module": "common",
        "body": "BASE64_DE_LA_IMAGEN"
    }
}
```

La API devuelve directamente el resultado (no requiere polling):

```json
{
    "errorId": 0,
    "taskId": "...",
    "solution": {
        "text": "TEXTO_RECONOCIDO"
    }
}
```

## Ejemplo de Respuesta

```
======================================================================
Demo: Módulo 'common' - ImageToTextTask
Precisión: 95% | Última actualización: 2025-12-02
======================================================================

📡 Método de conexión: HTTP (requests)
🔑 API Key: CAP-XXXXXXXXXXXX...

📷 Opciones de imagen:
  1. Usar imagen de ejemplo embebida (recomendado para pruebas)
  2. Cargar mi propia imagen

Elige una opción (1 o 2) [1]: 1

✅ Usando imagen de ejemplo embebida del módulo common...
📦 Tamaño base64: 4532 caracteres

🔄 Enviando petición a CapSolver API...

======================================================================
✅ SOLUCIÓN ENCONTRADA
======================================================================

📝 Texto reconocido: X7K9M2

🆔 Task ID: abc123-def456-...

======================================================================
Demo completado
======================================================================
```

## Notas Importantes

- **API Key**: Necesitas una cuenta en CapSolver con saldo disponible
- **Precisión**: Cada módulo tiene diferente precisión según el tipo de CAPTCHA
- **Límites**: Revisa los [límites de la API](https://docs.capsolver.com/) en la documentación oficial
- **Términos de uso**: Asegúrate de cumplir con los términos de servicio de CapSolver

## Enlaces

- [Documentación CapSolver](https://docs.capsolver.com/)
- [Panel de CapSolver](https://dashboard.capsolver.com/)
- [API ImageToTextTask](https://docs.capsolver.com/guide/recognition/ImageToTextTask.html)

## Licencia

Demo educativo - Uso bajo tu propia responsabilidad.
