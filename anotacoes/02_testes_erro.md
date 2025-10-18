# Passo 2 — Testes individuais

Testei cada função Lambda isoladamente.

- **receberpedido:** retornou corretamente os dados do pedido.
- **validarpagemento:** testei e observei que o resultado podia ser aleatório ("Aprovado" ou "Recusado").
- **enviarconfirmacao:** inicialmente apresentou erro:

```
KeyError: 'status_pagamento'
```

**Causa do erro:** a função esperava o campo `status_pagamento`, mas ele não estava presente no evento de teste.

**Solução:** No teste isolado, simulei o evento completo:

```json
{
  "id_pedido": "1234",
  "valor": 150,
  "status_pagamento": "Aprovado"
}
```

A função retornou corretamente:

```json
{
  "mensagem": "Pedido 1234 confirmado!"
}
```

**Print do teste:**  
![Teste Lambda](../diagrama/passo2_testes_lambda1.png)

![Teste Lambda](../diagrama/passo2_testes_lambda2.png)

## Teste da lógica dinâmica

A função `validarpagemento` foi alterada para ser dinâmica:

- Pedidos com **valor > R$100** → pagamento aprovado → fluxo segue para confirmação.
- Pedidos com **valor ≤ R$100** → pagamento recusado → fluxo termina na etapa Fail.

### Testes realizados:

**Pedido 1:**
```json
{
  "id_pedido": "12345",
  "valor": 150
}
```
Resultado:
```json
{
  "id_pedido": "12345",
  "valor": 150,
  "status_pagamento": "Aprovado"
}
```

**Pedido 2:**
```json
{
  "id_pedido": "12346",
  "valor": 50
}
```
Resultado:
```json
{
  "id_pedido": "12346",
  "valor": 50,
  "status_pagamento": "Recusado"
}
```

Isso permite testar o Step Functions com diferentes cenários e garante que a escolha condicional funcione corretamente, tornando a experiência mais realista.
