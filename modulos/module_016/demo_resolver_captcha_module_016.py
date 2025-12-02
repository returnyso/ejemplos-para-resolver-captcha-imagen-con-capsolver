#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_016' - ImageToTextTask de CapSolver
============================================================

Módulo: module_016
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

# Imagen de ejemplo embebida (del módulo module_016 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_016) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_016",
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
    print("Demo: Módulo 'module_016' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_016...")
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
