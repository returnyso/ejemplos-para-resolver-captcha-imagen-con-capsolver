#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_032' - ImageToTextTask de CapSolver
============================================================

Módulo: module_032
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

# Imagen de ejemplo embebida (del módulo module_032 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_032) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_032",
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
    print("Demo: Módulo 'module_032' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_032...")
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
