# Publicar documentação de usuário e páginas de funcionalidades

[English](publish-product-documentation.md) | [Português](publish-product-documentation.pt.md) | [Español](publish-product-documentation.es.md)

Use este guia quando a funcionalidade estiver pronta para o público previsto. A página da funcionalidade ajuda a pessoa a decidir se ela resolve seu problema. O guia de usuário ajuda a concluir uma tarefa e reconhecer o resultado. Mantenha ambos alinhados ao mesmo comportamento suportado e à mesma revisão aprovada do conteúdo.

## Preparar e publicar

1. Defina um responsável de produto pelo conteúdo e uma pessoa encarregada da publicação. Registre quem vai ler, qual problema precisa resolver, quando a funcionalidade ajuda e qual acesso é previsto. Identifique uma página de marketing e um guia de usuário para cada funcionalidade aplicável. Crie links na visão geral do produto ou no guia de primeiros passos, conforme o caso.
2. Escolha destinos acessíveis ao público previsto. O site de documentação, a central de ajuda ou o portal privado do produto podem receber os guias. O site de marketing aprovado ou o catálogo do produto podem receber as páginas de funcionalidades. Registre os caminhos das fontes e a revisão a publicar. Guarde credenciais e evidências restritas de descoberta em local aprovado.
3. Escreva a versão canônica em inglês e alinhe as versões em português e espanhol. A página da funcionalidade explica o benefício e aponta para o guia correspondente. O guia explica a preparação, uma ação de exemplo, o resultado esperado e os limites ou passos de recuperação relevantes. Abra os links de cada idioma e compare as afirmações, os passos e os resultados. Indique quando uma referência técnica estiver disponível apenas em inglês. Veja a [validação do projeto (em inglês)](../../guides/project-validation.md#documentation-reporting) para o relatório automático do PR.
4. Revise a responsabilidade pelo conteúdo, o público, a divulgação e os termos aplicáveis conforme o [Padrão de Licenciamento e Publicação (em inglês)](../../../standards/core/licensing-publication.md). Obtenha a aprovação aplicável do conteúdo e do acesso antes da divulgação. A pessoa autorizada confere a prévia e publica a revisão aprovada pelo processo habitual do destino escolhido.
5. Faça a verificação com o mesmo nível de acesso do público previsto. Abra a visão geral, a página da funcionalidade e o guia em cada idioma aplicável. Siga os links, execute a ação representativa e compare o resultado observado. Registre a revisão publicada, os endereços e o resultado da verificação. Se o resultado ou o acesso estiver incorreto, restaure a revisão aprovada anterior ou retire as páginas afetadas, registre o problema e verifique a correção.

Mantenha a relação entre a funcionalidade, a página e o guia, com o responsável e a revisão. Quando o comportamento mudar, atualize a fonte e as traduções juntas e repita as verificações afetadas. Se faltarem aprovação, acesso ou destino, registre a publicação como pendente, com motivo, responsável e próxima ação. Registre o motivo quando a publicação não se aplicar.

## Exemplos completos

**Funcionalidade publicável — exportação agendada.** A equipe de Relatórios é responsável pelo conteúdo. Uma revisão aprovada liga a página da funcionalidade no catálogo do produto ao guia da central de ajuda em cada idioma. A página explica por que o envio agendado ajuda uma equipe de relatórios. O guia orienta o leitor a agendar uma exportação e confirmar que a agenda mostra a próxima execução. A pessoa encarregada publica as versões aprovadas e verifica os links e o resultado com o acesso do leitor. Se uma tradução descrever um resultado incorreto, restaure a revisão aprovada anterior e coordene a correção em todas as páginas afetadas.

**Funcionalidade restrita — reprodução de sessões de suporte.** A equipe de Suporte precisa de um guia para profissionais autorizados, mas o destino restrito ainda não foi aprovado. Registre a publicação como pendente, com a equipe de Suporte como responsável e a aprovação do destino e do acesso como próxima ação. Mantenha o rascunho em local restrito aprovado. Após a aprovação, verifique se profissionais autorizados conseguem abri-lo e se leitores sem permissão ficam sem acesso.

## Anúncios do produto

Para mudanças elegíveis, prepare o texto antes do merge. Na [revisão da versão](product-release.pt.md), agrupe os itens por público. Registre uma tarefa operacional com versão, operador, fonte aprovada, condição de disponibilidade e local de evidência. Confira o acesso em produção, as permissões e os links finais para aquele público antes de publicar ou enviar. Use as decisões revisadas mais recentes do produto.

| CMS do blog | Lista de emails | Ação |
| --- | --- | --- |
| Sim | Sim | Publique no blog e envie o email consolidado. |
| Sim | Não | Publique no blog e entregue o material para distribuição manual. |
| Não | Sim | Disponibilize um Markdown separado em `docs/announcements/` e envie o email. |
| Não | Não | Disponibilize esse Markdown e entregue o material para distribuição manual. |

**Exemplo para operadores de Faturamento quando os dois recursos estiverem disponíveis**

> **Gaste menos tempo preparando relatórios**
>
> Reutilize sua busca mensal. **Salve um filtro** na tela de resultados.
>
> Atualize vários registros de uma vez. **Selecione os registros e escolha Editar categoria.**
>
> [Leia as notas completas da versão](https://example.invalid/releases/2.4.0).

Substitua o endereço de exemplo pelo link verificado das notas. Se os filtros forem exclusivos do piloto, retire o primeiro item para o público geral. Envie no máximo um email do produto por pessoa e versão. Antes de agrupar os itens, exclua quem já recebeu o email dessa versão, inclusive no piloto ou por envio manual. Se uma etapa posterior liberar outro item para essas pessoas, atualize o post e a ajuda no produto sem enviar novo email. Aguarde a confirmação de envios incertos. Para distribuição manual, entregue ao operador assunto, texto final, público, momento e link para uso em canal aprovado do Slack, rede social ou lista particular.

Registre separadamente a URL do post, a referência do envio ou a entrega do material. Entregar o material não comprova envio. A aceitação pelo provedor não confirma recebimento. Se o post já saiu e o estado do email é incerto, mantenha o post, confira o envio com o responsável e repita só ações comprovadamente pendentes. Aguarde a correção de links inacessíveis, falhas de serviço ou autorizações ausentes. Nunca transfira conteúdo privado para um destino público.
