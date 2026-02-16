import json
import os 
def mandar_lista():
    if os.path.exists("cadastro.json"):
        with open("cadastro.json", "r", encoding="utf-8") as arquivo:
             return json.load(arquivo)
    return []

