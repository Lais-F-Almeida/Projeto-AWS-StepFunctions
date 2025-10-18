import json

def lambda_handler(event, context):
    if event["status_pagamento"] == "Aprovado":
        mensagem = f"Pedido {event['id_pedido']} confirmado!"
    else:
        mensagem = f"Pedido {event['id_pedido']} não pôde ser processado."
    return {"mensagem": mensagem}
