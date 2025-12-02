#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_018' - ImageToTextTask de CapSolver
============================================================

Módulo: module_018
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

# Imagen de ejemplo embebida (del módulo module_018 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_018) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_018",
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
    print("Demo: Módulo 'module_018' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_018...")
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
