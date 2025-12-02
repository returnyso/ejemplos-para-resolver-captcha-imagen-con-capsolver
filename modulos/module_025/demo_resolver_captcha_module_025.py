#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_025' - ImageToTextTask de CapSolver
============================================================

Módulo: module_025
Precisión: 80%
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

# Imagen de ejemplo embebida (del módulo module_025 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_025) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_025",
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
    print("Demo: Módulo 'module_025' - ImageToTextTask")
    print("Precisión: 80% | Última actualización: 2025-12-02")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_025...")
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
