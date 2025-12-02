#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_020' - ImageToTextTask de CapSolver
============================================================

Módulo: module_020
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

# Imagen de ejemplo embebida (del módulo module_020 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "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".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_020) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_020",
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
    print("Demo: Módulo 'module_020' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_020...")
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
