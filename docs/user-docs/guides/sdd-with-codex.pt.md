# SDD com Codex

[English](sdd-with-codex.md) | [Português](sdd-with-codex.pt.md) | [Español](sdd-with-codex.es.md)

Use este caminho para transformar uma história em especificações revisadas e retomar o trabalho entre chats. Comece com um repositório preparado, suas instruções, uma issue real quando disponível e a versão selecionada do Harness.

## Experimente

Pedido ilustrativo; substitua o ID ou forneça os dados reais do projeto:

```text
Use $versat-sdd para inspecionar a mudança <change-id> e informar fase atual, aprovações, bloqueios e próxima ação permitida. Não altere arquivos.
```

## Resultado esperado

O relatório identifica o mesmo dossiê e as evidências de cada aprovação. No planejamento novo, espere primeiro Proposal/Requirements; Design e Tasks vêm após as respectivas aprovações. Depois de revisar Tasks, solicite explicitamente a implementação. Para pedir correções junto com validação, inclua isso no pedido.

## Recuperação e limites

Se faltar evidência de revisão, revise a versão apresentada em vez de recriar aprovações. Um requisito alterado reabre os gates afetados. Ao retomar, mantenha o ID da mudança; a localização no arquivo não comprova entrega.

## Planeje a primeira ação útil

Peça “Planeje filtros salvos para operadores de faturamento. A exportação mudou de lugar. Mostre como usuários novos e antigos concluem o trabalho.” Confira onde descobrem a função, o benefício, o primeiro resultado e como corrigir erros junto com o guia inicial.

Na tela vazia, ofereça **Salvar filtro** para reutilizar a busca. Se faltar configuração, mostre o link para concluí-la. Apresente a função uma vez por usuário e mantenha a ajuda acessível. Permita abrir e fechar a dica opcional de data por teclado, toque ou ponteiro, devolvendo o foco ao botão. No local antigo da exportação, indique o novo comando. Mostre “Todas as contas” antes de cada exportação completa e o link para baixar o arquivo ao final. Evite tours e banners de novidades. Retire o aviso urgente de indisponibilidade quando o serviço voltar.

Na página inicial, teste com dois usuários um checklist opcional com ações reais. Um deles o oculta e entra novamente após a inclusão de um item. Só a lista dele continua oculta. Restaure-a em Configurações e confira se os itens concluídos mantêm o estado. Em uma CLI, pode bastar um exemplo na ajuda.

Um filtro novo e útil que também economiza tempo de forma significativa gera uma tarefa de preparação. Por exemplo, “Prepare a mensagem do piloto, confirme a disponibilidade com Faturamento e inclua o link das notas da versão.” Uma reconexão obrigatória também justifica um anúncio por si só. Uma pequena correção de rótulo dispensa anúncio. Mantenha o envio nas [instruções de entrada em produção](product-release.pt.md), fora do checklist anterior ao merge.

## Referências

- [SDD (inglês)](../../../sdd/README.md)
- [Process (inglês)](../../../sdd/process.md)
- [Metadata (inglês)](../../../sdd/metadata.md)

[Início rápido](../quickstart.pt.md) · [Harness](../../../README.pt.md)

## Fase operacional

Um site que gerencia CMS e lista de e-mails declara `terraform` mesmo sem banco de dados. Registre responsáveis e verificações adiadas com motivos e gatilhos. Um ambiente de desenvolvimento pode bastar. Apenas consumir o serviço de outra equipe dispensa Terraform. Reavalie mudanças de uso, destino ou compromissos.

A publicação por si só mantém a fase. Antes do primeiro destino produtivo ou uso real, confirme a transição e exija evidências de produção, mesmo sem nova tag. Testes em homologação mantêm as obrigações do serviço ativo. A implantação exige autorização separada.
