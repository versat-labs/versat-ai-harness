# Publicar uma versão do produto

[English](product-release.md) | [Português](product-release.pt.md) | [Español](product-release.es.md)

Use o provedor exato adotado pelo produto. Um serviço público de faturamento pode declarar o package.json e os campos correspondentes do lock do npm. Um livro contábil privado pode declarar VERSION. Adote o contrato em um PR de bootstrap ou manutenção e preserve as verificações existentes.

Peça “Mostre a prévia da release de faturamento”. Confira a última tag, os PRs incluídos, o commit de destino, a compatibilidade e as notas. Uma correção compatível na 2.3.4 sugere 2.3.5. Um novo recurso sugere 2.4.0. Peça “Prepare a 2.4.0” para abrir ou retomar o PR. Após o merge confirmado de um recurso do Harness, o agente pode oferecer a preparação uma vez. Responda “Depois” para adiar e retome quando desejar.

Para uma exportação do Harness, vincule o PR de origem, identifique os mantenedores como público e mostre o primeiro comando de exportação do guia. Para alertas de faturamento, vincule a decisão do recurso, identifique os operadores financeiros e explique como ativar os alertas. Se dependerem de uma flag, indique quando os operadores terão acesso. Guarde o rascunho para o canal financeiro até a liberação e a autorização de envio. Uma manutenção pode usar apenas notas técnicas. Para recursos antigos, escolha entre as notas, um guia existente ou o adiamento.

Projetos públicos mantêm as verificações hospedadas obrigatórias. Projetos privados geram o relatório local na máquina de referência e o verificam contra o PR aberto. Após aprovação independente, verificações e merge, solicite a publicação pelo número do PR. Confira a tag anotada, o SHA do merge e a URL. Um novo pedido retoma uma publicação parcial. A instalação e a disponibilização do recurso têm acompanhamento próprio.

A issue 24 trata do planejamento, da integração de usuários e da descoberta de recursos. A preparação da release aproveita essas decisões. [#24](https://github.com/versat-labs/versat-ai-harness/issues/24)

[CLI](../../../scripts/release/README.md)

## Fase operacional

A publicação por si só mantém a fase. Antes do primeiro destino produtivo ou uso real, confirme a transição e exija evidências de produção, mesmo sem nova tag. Testes em homologação mantêm as obrigações do serviço ativo. A implantação exige autorização separada.

## Consulte e compartilhe as notas da versão

Compare as mudanças desde a tag anterior com o `CHANGELOG.md`, inclusive commits com títulos fora do padrão. Explique impacto, disponibilidade, ações necessárias e links úteis. Corrija lacunas ou duplicações pela revisão normal antes do preparo. [Exporte a seção do merge](../../../scripts/release/README.md#export-the-verified-version) para uma cópia de `docs/releases/<versão>.md` em área temporária. Compare com a prévia e o conteúdo publicado. Mantenha arquivos derivados fora do PR de release rotineira.

Para repositórios públicos pessoais ou de organizações no [GitHub Free](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), publique as notas revisadas no GitHub Releases com autorização. Para [receber apenas novidades de versões](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), selecione **Watch → Custom → Releases**. Ative o email para atividades acompanhadas nas [configurações de notificações](https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications). Dar uma estrela ou seguir uma conta não assina as releases. O recebimento depende do acesso e das preferências. Nos demais casos, confirme a gratuidade de cada recurso. Em caso de dúvida, disponibilize o Markdown aos leitores autorizados, registre a limitação e resolva conflitos de publicação com o responsável.

Após a adoção do novo Harness, diga aos mantenedores “Planeje a primeira ação bem-sucedida antes de desenvolver. Peça ao Codex para planejar filtros salvos usando [SDD](sdd-with-codex.pt.md).” O operador inclui o link verificado das notas da versão. Reúna os itens elegíveis em uma [tarefa de produção](publish-product-documentation.pt.md) para o responsável pelo produto. Uma manutenção rotineira termina nas notas. As notificações do GitHub independem da implantação e do email do produto.
