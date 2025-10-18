# Passo 3 — Configurando o Step Functions

Criei uma máquina de estado com três etapas:

1. ReceberPedido → chama Lambda `receberpedido`.
2. ValidarPagamento → chama Lambda `validarpagemento`.
3. PagamentoAprovado? → Choice: se aprovado, envia para `enviarconfirmacao`; se recusado, termina com Fail.

**JSON do workflow:** `/json/fluxo_pedidos.json`

**Print do Step Functions Designer:**  
![Step Functions](../diagrama/passo3_stepfunctions.png)

**Teste do fluxo:**
- Entrada enviada: `{}`  
- Resultado observado: “PagamentoRecusado” ou “Pedido confirmado!”, dependendo do retorno da Lambda `validarpagemento`.

## Lógica dinâmica no fluxo

Depois da primeira execução, escolhi incluir o fluxo dinâmico para a validação de pagamento, dependendo do valor do pedido:
- **valor > 100** → pagamento aprovado → etapa `EnviarConfirmacao`
- **valor ≤ 100** → pagamento recusado → etapa `PagamentoRecusado`

Isso permite testar diferentes caminhos do workflow com base nos dados reais dos pedidos.
