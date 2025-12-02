#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_001' - ImageToTextTask de CapSolver
============================================================

Módulo: module_001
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

# Imagen de ejemplo embebida (del módulo module_001 de CapSolver)
# Imagen oficial de la documentación de CapSolver
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_001) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_001",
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
    print("Demo: Módulo 'module_001' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_001...")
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
