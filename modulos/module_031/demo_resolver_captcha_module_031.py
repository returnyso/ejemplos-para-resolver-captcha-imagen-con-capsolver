#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_031' - ImageToTextTask de CapSolver
============================================================

Módulo: module_031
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

# Imagen de ejemplo embebida (del módulo module_031 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_031) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_031",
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
    print("Demo: Módulo 'module_031' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_031...")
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
