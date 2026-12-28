# Redação assertiva das decisões

Declare o que será feito, quem ou o que é responsável pelo comportamento e em quais condições. Utilize sujeitos e verbos precisos. Registre alternativas em uma seção de avaliação de opções somente quando explicarem uma escolha relevante. Preserve exclusões explícitas quando necessárias para assegurar segurança, arquitetura ou escopo.

Antes: "Não consultaremos o banco de dados a cada requisição nem chamaremos o provedor de identidade para validar cada token."

Depois: "A API valida localmente a assinatura e a expiração do token utilizando as chaves públicas do emissor." (Utilize somente se essa for a decisão aprovada; registre separadamente outras validações obrigatórias.)

Quando uma decisão estiver em aberto, identifique-a como proposta ou questão pendente, com responsável e condição para sua resolução. Uma suposição não constitui uma decisão.
