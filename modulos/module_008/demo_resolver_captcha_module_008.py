#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_008' - ImageToTextTask de CapSolver
============================================================

Módulo: module_008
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

# Imagen de ejemplo embebida (del módulo module_008 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_008) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_008",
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
    print("Demo: Módulo 'module_008' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_008...")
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
