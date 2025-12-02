#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_029' - ImageToTextTask de CapSolver
============================================================

Módulo: module_029
Precisión: 98%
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

# Imagen de ejemplo embebida (del módulo module_029 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_029) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_029",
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
    print("Demo: Módulo 'module_029' - ImageToTextTask")
    print("Precisión: 98% | Última actualización: 2025-12-02")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_029...")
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
