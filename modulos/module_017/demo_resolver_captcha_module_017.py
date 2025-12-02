#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_017' - ImageToTextTask de CapSolver
============================================================

Módulo: module_017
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

# Imagen de ejemplo embebida (del módulo module_017 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_017) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_017",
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
    print("Demo: Módulo 'module_017' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_017...")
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
