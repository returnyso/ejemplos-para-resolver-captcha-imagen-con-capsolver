#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_004' - ImageToTextTask de CapSolver
============================================================

Módulo: module_004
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

# Imagen de ejemplo embebida (del módulo module_004 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_004) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_004",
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
    print("Demo: Módulo 'module_004' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_004...")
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
