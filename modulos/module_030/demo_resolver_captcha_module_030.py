#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_030' - ImageToTextTask de CapSolver
============================================================

Módulo: module_030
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

# Imagen de ejemplo embebida (del módulo module_030 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_030) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_030",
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
    print("Demo: Módulo 'module_030' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_030...")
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
