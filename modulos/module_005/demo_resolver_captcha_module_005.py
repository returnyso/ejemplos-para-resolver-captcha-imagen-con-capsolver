#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_005' - ImageToTextTask de CapSolver
============================================================

Módulo: module_005
Precisión: 99%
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

# Imagen de ejemplo embebida (del módulo module_005 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_005) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_005",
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
    print("Demo: Módulo 'module_005' - ImageToTextTask")
    print("Precisión: 99% | Última actualización: 2025-12-02")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_005...")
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
