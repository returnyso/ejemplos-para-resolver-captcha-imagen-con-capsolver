#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_022' - ImageToTextTask de CapSolver
============================================================

Módulo: module_022
Precisión: 90%
Última actualización: 2025-12-02

"""
import base64
import os
import json
import sys
from typing import Optional
from pathlib import Path

# Cargar variables de entorno desde .env
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent.parent / '.env'
    load_dotenv(env_path)
except ImportError:
    print("⚠️ python-dotenv no instalado. Usando variables de entorno del sistema.")

try:
    import requests
except Exception:
    print("❌ Instala dependencias: pip install -r requirements.txt")
    sys.exit(1)

API_URL = "https://api.capsolver.com/createTask"

# Imagen de ejemplo embebida (del módulo module_022 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_022) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_022",
            "body": body_b64,
        },
    }
    if website_url:
        payload["task"]["websiteURL"] = website_url
    
    headers = {"Content-Type": "application/json"}
    r = requests.post(API_URL, json=payload, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()


def file_to_base64(path: str) -> str:
    """Lee el archivo de imagen y lo convierte a base64."""
    with open(path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode("utf-8").replace("\n", "")


def main():
    print("=" * 70)
    print("Demo: Módulo 'module_022' - ImageToTextTask")
    print("Precisión: 90% | Última actualización: 2025-12-02")
    print("=" * 70)
    
    # Leer API key desde .env o variable de entorno
    api_key = os.getenv("CAPSOLVER_API_KEY")
    if not api_key:
        print("\n❌ ERROR: Define CAPSOLVER_API_KEY")
        print("   Opción 1: Crea archivo .env con CAPSOLVER_API_KEY=tu_key")
        print("   Opción 2: En PowerShell: $env:CAPSOLVER_API_KEY = 'TU_API_KEY'")
        sys.exit(1)
    
    print("\n📡 Método de conexión: HTTP (requests)")
    print(f"🔑 API Key: {api_key[:20]}...")
    
    # Preguntar al usuario si quiere usar imagen de ejemplo o cargar una propia
    print("\n📷 Opciones de imagen:")
    print("  1. Usar imagen de ejemplo embebida (recomendado para pruebas)")
    print("  2. Cargar mi propia imagen")
    
    choice = input("\nElige una opción (1 o 2) [1]: ").strip() or "1"
    
    if choice == "1":
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_022...")
        body_b64 = EXAMPLE_IMAGE_BASE64
    else:
        image_path = input("Ingresa la ruta a tu imagen: ").strip()
        if not os.path.exists(image_path):
            print(f"❌ No se encontró la imagen: {image_path}")
            sys.exit(1)
        print(f"\n📂 Leyendo imagen desde: {image_path}")
        body_b64 = file_to_base64(image_path)
    
    print(f"📦 Tamaño base64: {len(body_b64)} caracteres")
    print("\n🔄 Enviando petición a CapSolver API...")
    
    try:
        solution = create_task(api_key, body_b64)
        
        # Mostrar resultado
        print("\n" + "=" * 70)
        if solution.get("errorId", 1) == 0:
            print("✅ SOLUCIÓN ENCONTRADA")
            print("=" * 70)
            sol = solution.get("solution") or {}
            text = sol.get("text") or solution.get("text") or "N/A"
            print(f"\n📝 Texto reconocido: {text}")
            print(f"\n🆔 Task ID: {solution.get('taskId', 'N/A')}")
        else:
            print("⚠️ ERROR EN LA RESPUESTA")
            print("=" * 70)
            print(json.dumps(solution, indent=2, ensure_ascii=False))
    
    except Exception as exc:
        print(f"\n❌ Error al crear la tarea: {exc}")
        sys.exit(1)
    
    print("\n" + "=" * 70)
    print("Demo completado")
    print("=" * 70)


if __name__ == "__main__":
    main()
