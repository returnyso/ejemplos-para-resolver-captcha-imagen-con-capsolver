#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_012' - ImageToTextTask de CapSolver
============================================================

Módulo: module_012
Precisión: 95%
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

# Imagen de ejemplo embebida (del módulo module_012 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_012) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_012",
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
    print("Demo: Módulo 'module_012' - ImageToTextTask")
    print("Precisión: 95% | Última actualización: 2025-12-02")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_012...")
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
