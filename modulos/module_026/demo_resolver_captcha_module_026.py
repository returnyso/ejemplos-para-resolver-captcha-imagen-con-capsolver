#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_026' - ImageToTextTask de CapSolver
============================================================

Módulo: module_026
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

# Imagen de ejemplo embebida (del módulo module_026 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_026) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_026",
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
    print("Demo: Módulo 'module_026' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_026...")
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
