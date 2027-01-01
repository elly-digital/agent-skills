# Navegação e carregamento de contexto

## Organização da documentação

Organize os documentos para que o leitor consiga localizar a informação necessária pela intenção da atividade, sem precisar conhecer previamente toda a estrutura do repositório.

| Artefato | Responsabilidade |
|---|---|
| AGENTS.md | Instruções de entrada, identificação de papel, contexto e restrições aplicáveis, caminhos para a documentação pertinente. |
| SKILL.md | Regras essenciais da capacidade e roteamento para referências temáticas sob demanda. |
| INDEX.md | Mapa de navegação quando houver vários documentos ou categorias a localizar. |
| README.md | Contexto, objetivo e contrato de uma área, componente ou trabalho; pode também servir como índice. |
| Referência temática | Informação específica necessária à decisão ou execução. |

Use o índice existente quando ele já resolver a descoberta. Crie um índice próprio somente quando a quantidade ou variedade de documentos justificar um ponto de navegação adicional. Preserve os padrões locais de nomes e organização.

## Desenho de índices

- Associe cada entrada a uma necessidade, assunto ou responsabilidade reconhecível e a um link preciso. Dê preferência a arquivos e seções específicas quando conhecidos.
- Agrupe entradas por propósito. Use descrições curtas que distingam quando consultar cada documento, sem reproduzir seu conteúdo.
- Mantenha uma fonte de verdade para cada informação. O índice orienta a leitura e não se torna uma definição normativa paralela.
- Mantenha os links, títulos e descrições diretamente afetados consistentes na mesma alteração. Verifique os destinos e remova referências obsoletas.
- Preserve índices operacionais úteis (por exemplo, catálogo de histórias e respectivos estados conforme seu ciclo de vida). Evite novos níveis de índices que não reduzam a dificuldade de localização.

Exemplo de roteamento:

| Necessidade | Referência |
|---|---|
| Consultar valores de status | Estados e transições |
| Identificar o critério de aprovação | Aprovação do refinamento |
| Registrar a correção de um defeito | Registros de execução |

No documento real, as referências da segunda coluna devem ser links para os destinos correspondentes.

## Consumo sob demanda

1. Respeite as instruções de entrada obrigatórias e a autoridade do projeto. Identifique o papel, a atividade e o contexto mínimo suficiente.
2. Se a fonte ou o caminho relevante já for conhecido, acesse-o diretamente. Quando não for, consulte o índice mais próximo da necessidade e siga apenas as entradas pertinentes.
3. Carregue a capacidade do papel e suas referências de acordo com os gatilhos da atividade. Para uma Task, comece pelo contrato de trabalho, a Task atual e as dependências relevantes conforme o fluxo local.
4. Expanda a leitura quando uma lacuna, decisão, contradição, evidência ou requisito concreto exigir. Verifique fontes de verdade antes de afirmar fatos ou tomar decisões.
5. Encerre a descoberta quando houver contexto suficiente para a próxima ação segura. Evite carregar todos os documentos, Skills ou referências preventivamente.

O critério de qualidade é localizar informação suficiente com o menor custo de descoberta e leitura, preservando rastreabilidade, requisitos e segurança da execução.
