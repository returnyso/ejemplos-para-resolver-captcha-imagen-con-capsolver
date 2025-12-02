#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_023' - ImageToTextTask de CapSolver
============================================================

Módulo: module_023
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

# Imagen de ejemplo embebida (del módulo module_023 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "/9j/4AAQSkZJRgABAQAAAQABAAD/4gHYSUNDX1BST0ZJTEUAAQEAAAHIAAAAAAQwAABtbnRyUkdCIFhZWiAAAAAAAAAAAAAAAABhY3NwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAA9tYAAQAAAADTLQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAlkZXNjAAAA8AAAACRyWFlaAAABFAAAABRnWFlaAAABKAAAABRiWFlaAAABPAAAABR3dHB0AAABUAAAABRyVFJDAAABZAAAAChnVFJDAAABZAAAAChiVFJDAAABZAAAAChjcHJ0AAABjAAAADxtbHVjAAAAAAAAAAEAAAAMZW5VUwAAAAgAAAAcAHMAUgBHAEJYWVogAAAAAAAAb6IAADj1AAADkFhZWiAAAAAAAABimQAAt4UAABjaWFlaIAAAAAAAACSgAAAPhAAAts9YWVogAAAAAAAA9tYAAQAAAADTLXBhcmEAAAAAAAQAAAACZmYAAPKnAAANWQAAE9AAAApbAAAAAAAAAABtbHVjAAAAAAAAAAEAAAAMZW5VUwAAACAAAAAcAEcAbwBvAGcAbABlACAASQBuAGMALgAgADIAMAAxADb/2wBDAAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/2wBDAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/wAARCAAjAHgDASIAAhEBAxEB/8QAHAABAAMBAAMBAAAAAAAAAAAAAAgJCgUBAgYE/8QAJRAAAgIABgMBAQEBAQAAAAAABAUDBgECBxQVFggREwAJChIY/8QAGgEAAgMBAQAAAAAAAAAAAAAAAAUDBAYCB//EACcRAAICAgICAwEAAgMBAAAAAAIDAQQFERITBhQAFSEyIiMHJCVC/9oADAMBAAIRAxEAPwDeq0h2/Y2O34z6VuCHsiETlbdm2PPT7eBP19pv+D3u/rgnzsHIM2zQXr8fr05NIdv2Njt+M+lbgh7IhE5W3Ztjz0+3gT9fab/g97v64J87ByDNs0F6/H69Ofy2FWEWFbuRWC5F7OpYqz2q9ZFYLEeFHFYN0skrs9ccQOBVkDCQlIsmgscTY5y2BkrmXJjjkdY/9GfHfQAj/QH5HaSGaOadZdJanTro8rmnQOmFWfVGrsx9KKM1Ga1bTWesvKzI2VsmZ7ZEvHqrGONxLHIErnIxiixTMtEOVqY3qGBt1cpbh/bxJP16nudHTIK/WKZHU0W1pM4mDsmESz5s/H/Ha+axnkGQdkH1JwFCveJKqA3IuLZYpVYVDSvI6jFrQmRJdoIDlMIWcCsthTSHb9jY7fjPpW4IeyIROVt2bY89Pt4E/X2m/wCD3u/rgnzsHIM2zQXr8fr05NIdv2Njt+M+lbgh7IhE5W3Ztjz0+3gT9fab/g97v64J87ByDNs0F6/H69OYDeWPjD486na++Nt41L0M0wtL7JaLmukupun6C43RkGp0G1kaBqmiVhUXcNuBqR65HYKQmeD3ASOzx5SV1ZCPWhzs58Mx8BsLEwwHwV4Z62OPhY0AfK23HADnZ8Bx02FfaYHYIsDN9XA8I7Bv2bVoL1+P1/y5tQRT3cogJW13GBKZjrkbBA6ZkUSoz5FBahI/kTGQscpiEVhCFKxzEuc47dQW2QbXBIpeNka810GFm3NxUCiGQxi1nElw+uVA858tIdv2Njt+M+lbgh7IhE5W3Ztjz0+3gT9fab/g97v64J87ByDNs0F6/H69OTSHb9jY7fjPpW4IeyIROVt2bY89Pt4E/X2m/wCD3u/rgnzsHIM2zQXr8fr05z3f1m/o55peA3kTofRNNv8Ay4+pnlPIVXq5YXuhuqJ+qWm4tfsFeQYxNzVOvsKLUmVWXf57DXcB6tWxZCiD1EtaxxzysW30HkV/Sbym8DfOLRDQTytS6Aal6M+USVXV6nrd44aY6gaZawVJ2RZwa0O0fUS9aoeQC6wK6Q9sxk49UXkM5XIVgyv1RmZoG0obndUvAc5k6eEt0W410+SIztjB1PbJVq8zx+Lv3NdYtShKbdMwYBQ59OLMqcyreupUbYT2LqajMgt0M/8AKqY+9kDEJIE0L51RqWf/ALJy2xMHCVjasLGYhlBByI/L8WkO37Gx2/GfStwQ9kQicrbs2x56fbwJ+vtN/wAHvd/XBPnYOQZtmgvX4/Xpz6N8mQPJZm0kWVTH1mLJJZ0o2DO14ZF2D4nPFGqzV9nlNyocpmLCvDZsj/A5k1aDY1+PDD0592kO37Gx2/GfStwQ9kQicrbs2x56fbwJ+vtN/wAHvd/XBPnYOQZtmgvX4/Xpzns/tfrFcGurnj94e1tmbVqrrHhUmeqDasjmS2e2qmN7Y1Wr1k2ECKMh3X68RnsVgErGMp8LZ+eLLiDAQCNIbhGS0n1aleFzav3Qp1YcfSkHWPdmXNKIEwWtQNcZLBLGCuRCy6S38WeUeQ1vFPHcn5FcQ+2jGV0smrW4y+251ihTq1FkfNYy21YSsiZLwQBEyaoyMLK4+Hyx8Unrxgqrvkp49mWR6tXoU+ej6uacWrUpw3yzu8gaNNUQZHZ71itJYZJqmmFEspLd04ZL4q1hJjhkdSEaQ7fsbHb8Z9K3BD2RCJytuzbHnp9vAn6+03/B73f1wT52DkGbZoL1+P16cxN8iPGXSN34l6q6Kxaa1QCgIdFTQaZAoVDSt0zWmJ7S0rZC0KJTlkHOrbQjI3SsR2JhzJq/seUgMbMWXO7r7/iP5F3fWPxw1Spt/YM2DTQ3NX6vXdQBRsH13koTNRY2FarW3kTuTX01ALDeY1MYsd9hnEcDIhk2aAHLAfOEA5uWSuWROMQm+DTXKwsUrdq7Sg5CNDTtLsQBEEPlbEumSyXYtYXFE+SX8Zn/ABPA51FKW+X1MkNF2PNsxWy+Dp0cjkMW4Hk4rlWKLDZXyAysibXlRYVMNliLtmkO37Gx2/GfStwQ9kQicrbs2x56fbwJ+vtN/wAHvd/XBPnYOQZtmgvX4/XpyaQ7fsbHb8Z9K3BD2RCJytuzbHnp9vAn6+03/B73f1wT52DkGbZoL1+P16cmkO37Gx2/GfStwQ9kQicrbs2x56fbwJ+vtN/we939cE+dg5Bm2aC9fj9enNX3lh/QBxR/IcTw58XNPEOpXlNeanBiwtjE47Cs6PLx1dlsMbe+rEVXfWG15qmml7cvpSTNMaeK9KjhiiaGrk9nSZrO47BBU95hxYyV4cbiqVdRuu5HJ2RvEirUSEL4mwVsY224qNOqhbbd7KLqJc8NRkMlSxNMr+QfCKoHWRJyJtNzrDaaK1WuhQvfbsvcYLRTrrtvYc6CkGp42gtIdv2Njt+M+lbgh7IhE5W3Ztjz0+3gT9fab/g97v64J87ByDNs0F6/H69OTSHb9jY7fjPpW4IeyIROVt2bY89Pt4E/X2m/4Pe7+uCfOwcgzbNBevx+vTmAWulw88vH/T/ULWAVN45eRwdeoBJTyvaaUe7+PeqoY6mJwbI9ROrlqF5I1q5A0WAox4NTmKRUU9wYOcVk0TAWJJa5jUd8da9OEWoLQIRKzt+ktNfMXtSAmY2CM45Ee7LCVoyEz4gsSvkN5DKoBPNaZjTWjEOVNmz5c2Z3LRyqshYytOK92ndwwY51+tdrEnpDNz5B9e1FtRFj7gOHDXZZYx1wloMRr2L02oahcdfJrdaRSZWuVbViqy2tdlIyLK1ZmMScw9LLVYzhttYTT7n2kQPZYx9VTaxv+3aQ7fsbHb8Z9K3BD2RCJytuzbHnp9vAn6+03/B73f1wT52DkGbZoL1+P16cv3Ltyks1Xb8wLRpSSzawMLDf6QuSvdQgcy+R2VjlWIrFR7mlZSJcpWYmvBnpLdEee6bjZa1DLljztn6tl7ja7lLBFkhkGH2Kt06yyIrDIkODvIcE0jGBEiP1XLmGhwstLs+Mhe9Uf6cTdycFAcjqDjThMisIgTm/DCiS3PGFnqIGYJa50PzqNIdv2Njt+M+lbgh7IhE5W3Ztjz0+3gT9fab/AIPe7+uCfOwcgzbNBevx+vTnLTqQHL4O/wB4Lb5LeRJjLTLx48iKW4U0fXzMoPJpKewPdLk6AdQe+zoXSAC1KrBSjshKdvDPGEtMT2VuJhXDsssupZpDt+xsdvxn0rcEPZEInK27Nseen28Cfr7Tf8Hvd/XBPnYOQZtmgvX4/XpyaQ7fsbHb8Z9K3BD2RCJytuzbHnp9vAn6+03/AAe939cE+dg5Bm2aC9fj9enLF9Ypu076mQp9GLwaMCNbKmQTaRcWQC2rKmMCANFrkmFPWszdcXzSzR+PZ8cOnNU305vUs/ivq7S12Bq2FkLqNmtYr2DrXx513pHmg69oGpNqprVyIGrhphqfp55F6xUGyaHWZDqLQdK0lyuFu130fLW6hV8R/NTblQ67pussiVTYK1broEPfntyCqNcMuzGvRCS57tXatHb6NFqJMtpDt+xsdvxn0rcEPZEInK27Nseen28Cfr7Tf8Hvd/XBPnYOQZtmgvX4/XpyaQ7fsbHb8Z9K3BD2RCJytuzbHnp9vAn6+03/AAe939cE+dg5Bm2aC9fj9enJpDt+xsdvxn0rcEPZEInK27Nseen28Cfr7Tf8Hvd/XBPnYOQZtmgvX4/XpzZ48BLczzjsNhfzHMpt/wCYj/r6R48QEtpkoGJK7YMiIkth63kkUqJSFLBCAY2LDpDsU4oc4VgDz7nNkRWiRBXWE0wMCaeTX/RkHLL5qfyvzwEFV+cy5tQ4bXXBAmduBlj1Y0fxjIXKmNcfLzikGcvBlXhD1tlCOZmFjFVyaD6QNfjf6iG2T+b39FvGHyo1eZF+dyjUhHEnpj7X0NRBqxoCXpscMvsJujSDSFHp14+xO5c1/VXKpnWbx+tmzt62Y2NcPZM8tqZ3W+ZH8mNKvMrWms6/a06/eUK9no7gK+0jX6aHaFhDafEhM4bCatQI8njE/t1iHGaokztV2y2ahO2DU1ktEFBChGFZdK0/yg0Q1C18V+T3k9qh5BeV1300qC0TTLPq830yJr1EaJHBdiid1vRnQ3QbSqnN3KoocQsIF+ovSe4nMCoLDSGJapKRP7z4z5z45hsN4DSyNsrFbx2t52PkuNq0LIZG9V8os37lTH4zLT6jKMyTFKyFld/HVymuxS7OQqtCYzmVpOu2fIjSrnGUwfj+KoH3LWHu4qKwG+yMrdzqAwQeCir32kvYzj675mYs4Owy4QvnGQfMryFVcXDJY0oWLO445RcrwrKPGlxr7TEzMiwOwOrwWMdgxOatWgmNfjxw/wCXNSn9WvBzUzyHj0/1/wBBA18+tmgWADBKoxKhzNL0oCdy2LigQ2geCSNvUWoormvDmllQ2fK6sKkgYUkJRE7twaQ7fsbHb8Z9K3BD2RCJytuzbHnp9vAn6+03/B73f1wT52DkGbZoL1+P16cmkO37Gx2/GfStwQ9kQicrbs2x56fbwJ+vtN/we939cE+dg5Bm2aC9fj9enPgzRnsW5TGV3U7I3arlyMMruSdo1sjmAr0UbWyTWgHLMwKy6C+d5jCUfIsLcwWYX7VLJ1QqW4CZUZTE02A5BCTSU+vYWuzXiCs9LVhM1oGCGa2tY/Ky4Xbx7vgGnHiv5G5vILUjTKSiC0hvoBqzXpa9ZWoNoWtsLPqVYtPQNJCahSMGBTyusF2orzLaJ28oASpaQbLKR0/5weFLDwi8eH9etZQ+OpN8gjuWoVlqOSR82VNolzEUGpI1mKFpC5ioy34kKSIR3uWw2h1YooUOK+MDBvYk0h2/Y2O34z6VuCHsiETlbdm2PPT7eBP19pv+D3u/rgnzsHIM2zQXr8fr05NIdv2Njt+M+lbgh7IhE5W3Ztjz0+3gT9fab/g97v64J87ByDNs0F6/H69OZBkVHkXAtYOvgtbyEZEEVK7bthVaqJzDUpm0ZPJ9h02S0CwyRKl42FyvGodlcHmMrfblLfj9OzSw8mlaAW3ILo17+SsismxZytqqhdVsphdEFSzqwtYyE1mkO37Gx2/GfStwQ9kQicrbs2x56fbwJ+vtN/we939cE+dg5Bm2aC9fj9enOXzxxGZ6bf3j8llmqGZ6vsF4Ua2H6fvcAM5zjBY8UL7lVmNUXzLnOR9PBQVZi1MIOrb4TzgZ1OCwqaMhd+1BtIdv2Njt+M+lbgh7IhE5W3Ztjz0+3gT9fab/AIPe7+uCfOwcgzbNBevx+vTmM3kx4f6IeSM4Np1IrThDeNPFsDLTfXPSd49rGvVEaBStzc+eqN60smPKyJc8sTOupGEdxVnPGR8sdRgYjClMsF5b4zdyWd8P8nxrFlb8OyGVezGWD6k5HG5unZoZKEtkYXXyldQLs4t1gK9VzwOq/IVvZDJ0jy3CWc9jcYqkxI3MR5LgPJagWJKK9x+DPcY97BXYNQWV2mhD1rtsrMEDilASxZRj/pB533nwLTq7wR481PUWiajmQadL7so1owqeoIbqFG8eDiuai50GuKPFUvwkfEV+bGzWcGUnMbmaIl2VhmGNmnopZLTcdHUOoFu03q+jR9n00rzNen0yss2pzevV2RazaV5NBLJpRU4Djq0pZjEK0K6uWJVG8Yt1C0NkHDEY+i/rP/Ouia/jDB+T+s2vmvVDqI2D5XX3uXRavnEvg0dxTjlk59BfHTTHUJvLVQ7GU0qiyO5uQmz5qfCwqpUeTNA8nYLXVdRRkrEa7r6VFRk9dTt0MRD+3DK62G4HXroADEjwtt1sSWEquRFSWchqzZtIZ0mMuObM7t+O1fKV5rzK/nr7Dwt6xii8QxDgxAW8RVVUyX3U5NmLoV5IzyJBOHYeYvf9B9v2rftSuZ6pK8gdnyu2XlXwMY0EKxbxxzbM5Q3Uzc1b6qLLDoRXFaxUd03+wqSZjgV1EPWaQ7fsbHb8Z9K3BD2RCJytuzbHnp9vAn6+03/B73f1wT52DkGbZoL1+P16cv3CvVXX2VBeVbXnUS59T8qoy2advbNX9To4B8Hs2eNE0pootpXmod5v6vMiansSGjZoNApHx94On67nbOVQ9I0UY80kthEdrN2cW2WzYZyGK6fWA1wHWQumWkZGYz+CLH6tMW5GZrVa9r+IOXsaHDSg4wMrweb3v93EtRw1EQr9kQ9tSCpa5RdRrclyDA2VdQX5QrjKGHMZhLX07tmkyT5iIJshgyw8swoUMzJOHHKYZj8McCycJWpBUtcouo1uS5BgbKuoL8oVxlDDmMwlr6d2zSZJ8xEE2QwZYeWYUKGZknDjlMMx+GOBZOEr8/OLZEH2nAiHqxYOVxmR6nH9nyavWuDS1HJg6ItRuZ1HzqtEF6HKILsvkpnKInmofR4rPf8ASx3PEC2MbnUfvxqQVLXKLqNbkuQYGyrqC/KFcZQw5jMJa+nds0mSfMRBNkMGWHlmFChmZJw45TDMfhjgWThK1IKlrlF1GtyXIMDZV1BflCuMoYcxmEtfTu2aTJPmIgmyGDLDyzChQzMk4ccphmPwxwLJwlfn4tkQfacCIerFg5XGZHqcf2fJq9a4NLUcmDoi1G5nUfCtEF6HKILsvkpnKInmofR4rPf9LHc8QLYxudR+/GpBUtcouo1uS5BgbKuoL8oVxlDDmMwlr6d2zSZJ8xEE2QwZYeWYUKGZknDjlMMx+GOBZOErUgqWuUXUa3JcgwNlXUF+UK4yhhzGYS19O7ZpMk+YiCbIYMsPLMKFDMyThxymGY/DHAsnCV+fi2RB9pwIh6sWDlcZkepx/Z8mr1rg0tRyYOiLUbmdR8K0QXocoguy+Smcoieah9His9/0sdzxAtjG51H78akFS1yi6jW5LkGBsq6gvyhXGUMOYzCWvp3bNJknzEQTZDBlh5ZhQoZmScOOUwzH4Y4Fk4StSCpa5RdRrclyDA2VdQX5QrjKGHMZhLX07tmkyT5iIJshgyw8swoUMzJOHHKYZj8McCycJX5+LZEH2nAiHqxYOVxmR6nH9nyavWuDS1HJg6ItRuZ1HwrRBehyiC7L5KZyiJ5qH0eKz3/Sx3PEC2MbnUfvxqQVLXKLqNbkuQYGyrqC/KFcZQw5jMJa+nds0mSfMRBNkMGWHlmFChmZJw45TDMfhjgWThK1IKlrlF1GtyXIMDZV1BflCuMoYcxmEtfTu2aTJPmIgmyGDLDyzChQzMk4ccphmPwxwLJwlfn4tkQfacCIerFg5XGZHqcf2fJq9a4NLUcmDoi1G5nUfCtEF6HKILsvkpnKInmofR4rPf8ASx3PEC2MbnUfvxqQVLXKLqNbkuQYGyrqC/KFcZQw5jMJa+nds0mSfMRBNkMGWHlmFChmZJw45TDMfhjgWThK1IKlrlF1GtyXIMDZV1BflCuMoYcxmEtfTu2aTJPmIgmyGDLDyzChQzMk4ccphmPwxwLJwlfn4tkQfacCIerFg5XGZHqcf2fJq9a4NLUcmDoi1G5nUfCtEF6HKILsvkpnKInmofR4rPf9LHc8QLYxudR+/GpBUtcouo1uS5BgbKuoL8oVxlDDmMwlr6d2zSZJ8xEE2QwZYeWYUKGZknDjlMMx+GOBZOErUgqWuUXUa3JcgwNlXUF+UK4yhhzGYS19O7ZpMk+YiCbIYMsPLMKFDMyThxymGY/DHAsnCV+fi2RB9pwIh6sWDlcZkepx/Z8mr1rg0tRyYOiLUbmdR8K0QXocoguy+Smcoieah9His9/0sdzxAtjG51H78akFS1yi6jW5LkGBsq6gvyhXGUMOYzCWvp3bNJknzEQTZDBlh5ZhQoZmScOOUwzH4Y4Fk4Svz8/eZ/8AJmSyOPu4sKGQu0QZVebAp2n1hYffH+ZilgQRfs/5FEz+z+/vzb+E0qdyreO3Uq2iB6hArNdTyAer+RloFIj+R+RMR+R+fnz/2Q==".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_023) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_023",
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
    print("Demo: Módulo 'module_023' - ImageToTextTask")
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
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_023...")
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
