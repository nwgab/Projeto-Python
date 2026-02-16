import json
import os 
import logging

logging.basicConfig(filename="Log", level=logging.INFO, format='%(asctime)s - %(message)s')

def carregar_lista():
    if os.path.exists("cadastro.json"):
        with open("cadastro.json", "r", encoding="utf-8") as arquivo:
             return json.load(arquivo)
    return []
def verificar_login_LOGS(usuario, cpf):
    usuarios= carregar_lista()
    for u in usuarios:
        usuario_no_json= u.get("usuario", "")
        cpf_no_json= u.get("cpf", "")

        if usuario_no_json == usuario and cpf_no_json == cpf:
            logging.info(f"{usuario} Entrou no sistema")
            return u
        
    logging.warning(f"{usuario} Tentou entrar no sistema mas falhou na tentativa por colocar senha incorreta, usuário incorreto, ou usuário não existir")
    return None
    