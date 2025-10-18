import json

def lambda_handler(event, context):
    valor = event.get("valor", 0)  

    if valor > 100:
        event["status_pagamento"] = "Aprovado"
    else:
        event["status_pagamento"] = "Recusado"

    return event
