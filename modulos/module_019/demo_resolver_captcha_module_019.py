#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_019' - ImageToTextTask de CapSolver
============================================================

Módulo: module_019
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

# Imagen de ejemplo embebida (del módulo module_019 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_019) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_019",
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
    print("Demo: Módulo 'module_019' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_019...")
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
