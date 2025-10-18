# Insights do laboratório AWS Step Functions

## Aprendizado técnico
- Criação de **funções Lambda** em Python para tarefas específicas.
- Testes individuais das funções para garantir que cada etapa funcione isoladamente.
- Uso de **Step Functions** para orquestrar múltiplas funções Lambda.
- Configuração de **Choice State** para decisões condicionais com base em dados do evento.
- Manipulação de dados entre etapas usando `event` e campos como `status_pagamento`.

## Erros e soluções
- **KeyError: 'status_pagamento'**  
  - Causa: função esperava um campo que não estava presente no evento.  
  - Solução: adicionar o campo `status_pagamento` nos eventos de teste e no retorno da função `validarpagemento`.

- **Workflow retornando PagamentoRecusado inesperadamente**  
  - Causa: valor do pedido menor que 100 ou ausência do campo `valor`.  
  - Solução: ajustar a função `validarpagemento` para validar o valor corretamente.

## Boas práticas aprendidas
- Testar cada função isoladamente antes de integrar no workflow.
- Documentar erros encontrados e soluções aplicadas.


## Lógica dinâmica
- Fluxo agora aprova ou recusa pedidos baseado no **valor do pedido**, tornando o laboratório mais realista.
- Isso permite testar diferentes caminhos no Step Functions: aprovação e recusa.

## Conclusão
- Entender a integração Lambda + Step Functions é essencial para orquestração de workflows na AWS.
- O laboratório consolidou conceitos de **automação**, **decisão condicional** e **passagem de dados** entre funções.
- Este projeto foi mais complicado que o anterior; as execuções demandaram mais tempo e pesquisa devido à minha falta de conhecimento em assuntos como JSON. 

