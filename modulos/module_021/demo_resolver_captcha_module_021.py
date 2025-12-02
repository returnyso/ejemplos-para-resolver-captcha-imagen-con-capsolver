#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_021' - ImageToTextTask de CapSolver
============================================================

Módulo: module_021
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

# Imagen de ejemplo embebida (del módulo module_021 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_021) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_021",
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
    print("Demo: Módulo 'module_021' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_021...")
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
