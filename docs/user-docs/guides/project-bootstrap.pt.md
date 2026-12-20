# Iniciar um projeto

[English](project-bootstrap.md) | [Português](project-bootstrap.pt.md) | [Español](project-bootstrap.es.md)

Use bootstrap para um projeto novo ou vazio. Informe propósito, responsável, perfil, visibilidade, criticidade, tecnologias e provedor exato do Harness. Repositórios existentes com conteúdo usam manutenção.

O bootstrap gera o manifesto do projeto na versão 3 e o lock na versão 1. Registre o contexto de negócio na visão geral do produto. O provedor seleciona as regras comuns, de perfil, tecnologias e criticidade. Para projetos existentes, consulte o [guia de migração](project-maintenance.pt.md#atualizar-para-o-esquema-3-do-projeto).

## Experimente

Pedido ilustrativo; substitua o ID ou forneça os dados reais do projeto:

```text
Use $project-bootstrap neste repositório vazio. Reaproveite o briefing do produto, pergunte sobre a identidade ausente e apresente uma estrutura e contexto de produto para revisão. Não crie repositórios remotos nem PRs.
```

## Resultado esperado

Espere uma estrutura composta de base/perfil, specs/product/overview.md com lacunas de evidência, .versat/project.yaml, .versat/standards.lock exato e uma mudança SDD project-bootstrap. O índice do provedor resolve Standards; usuários não escolhem um subconjunto das políticas obrigatórias. Revise hipóteses do produto antes de tratá-las como requisitos.

## Recuperação e limites

Uma estrutura vazia não comprova uma aplicação utilizável. Registre verificações de runtime indisponíveis e evite guias vazios ou passos executáveis fictícios. Conteúdo existente conflitante exige parar e classificar o repositório antes de compor templates.

## Segurança de repositórios públicos no GitHub

Use o [procedimento de segurança do provedor exato (inglês)](../../guides/public-repository-security.md). Prepare os arquivos com `python scripts/bootstrap/public_security.py --output /tmp/public-security-staging` e execute `python validators/security/validate.py --repository owner/repository --live --output /tmp/public-security-report.json` a partir desse provedor. Para consumidores instalados, acrescente `--project-root /absolute/consumer` com o lock exato correspondente. Revise as diferenças e preserve checks mais fortes e conflitos de ownership; somente operações administrativas autorizadas aplicam a configuração.

A prontidão pública exige uma verificação atual e completa em modo live com `public_ready: true`. Um esqueleto local, check de política, snapshot salvo ou código de saída 0 isolado é insuficiente. Permissões ou observações ausentes permanecem não verificadas. Auditoria não autoriza edições; manutenção verifica correções autorizadas e nunca escolhe `latest` silenciosamente. Uma aprovação de CODEOWNER elegível atende à regra básica, mesmo quando ambos receberam solicitação de review. Contribuidores externos usam forks e PRs; o CI de forks não recebe credenciais administrativas. Publicação de release e adoção continuam separadas.

## Validação em projetos privados e públicos

Consulte a visibilidade antes de compor os arquivos de validação. Para um repositório privado, instale o comando compartilhado e configure a máquina local de referência. O agente dispensa a pergunta sobre runners e os workflows de validação do Actions. Para um repositório público, a configuração pública permite validar o PR com runners hospedados. Confirme a visibilidade remota antes de declarar a configuração pronta.

[Procedimento técnico](../../guides/project-validation.md#private-pre-pr-validation)

## Quem publica as novidades?

Em `specs/product/overview.md`, registre separadamente o CMS do blog e a lista de emails. Reaproveite as informações recebidas ou vincule o procedimento aprovado. Identifique serviço, público e responsável sem endereços nem credenciais. Por exemplo, Marketing administra o blog para operadores e Suporte ainda precisa confirmar o acesso à lista. Peça o procedimento ao Suporte e mantenha o envio pendente. A ausência confirmada permite as [alternativas](publish-product-documentation.pt.md). Revise o rascunho antes de adotá-lo. Nenhum serviço é configurado.

## Referências

- [Skill (inglês)](../../../skills/project-bootstrap/SKILL.md)
- [Templates (inglês)](../../../project-templates/README.md)
- [Project schema (inglês)](../../../schemas/project.schema.yaml)

[Início rápido](../quickstart.pt.md) · [Harness](../../../README.pt.md)

## Fase operacional

Peça ao responsável que confirme `project.lifecycle_stage`. Use `development` antes do uso real, `production` em operação, inclusive para um MVP interno, e `deprecated` durante a descontinuação. Preserve os controles de produção até confirmar o encerramento. Mantenha a criticidade independente.

Um site que gerencia CMS e lista de e-mails declara `terraform` mesmo sem banco de dados. Registre responsáveis e verificações adiadas com motivos e gatilhos. Um ambiente de desenvolvimento pode bastar. Apenas consumir o serviço de outra equipe dispensa Terraform. Reavalie mudanças de uso, destino ou compromissos.
