# Função Lambda Receber Pedido

import json

def lambda_handler(event, context):
    pedido = {
        'id_pedido': '1234',
        'valor': 250.0,
        'cliente': 'João Silva'
    }
    return pedido
