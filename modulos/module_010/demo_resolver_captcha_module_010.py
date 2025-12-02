#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_010' - ImageToTextTask de CapSolver
============================================================

Módulo: module_010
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

# Imagen de ejemplo embebida (del módulo module_010 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_010) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_010",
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
    print("Demo: Módulo 'module_010' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_010...")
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
