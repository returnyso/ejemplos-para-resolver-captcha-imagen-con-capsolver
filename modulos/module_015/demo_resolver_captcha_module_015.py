#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_015' - ImageToTextTask de CapSolver
============================================================

Módulo: module_015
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

# Imagen de ejemplo embebida (del módulo module_015 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_015) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_015",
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
    print("Demo: Módulo 'module_015' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_015...")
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
