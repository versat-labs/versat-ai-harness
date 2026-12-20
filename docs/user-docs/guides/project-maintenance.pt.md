# Manter um projeto existente

[English](project-maintenance.md) | [Português](project-maintenance.pt.md) | [Español](project-maintenance.es.md)

Use manutenção para upgrades ou divergências em um repositório existente. Informe identidade/lockfile atual, release alvo explícita, adaptações locais e comandos de validação mantidos.

## Experimente

Pedido ilustrativo; substitua o ID ou forneça os dados reais do projeto:

```text
Use $project-maintenance para comparar este repositório com a release alvo exata do Harness que forneci. Preserve mudanças locais, apresente conflitos de migração e um plano de rollback, e não publique mudanças remotas.
```

## Resultado esperado

Espere um diff revisável de snapshots de Standards, templates, referências de capacidades e metadados. Classifique os artefatos do consumidor antes de movê-los. Preserve wrappers e testes próprios. Valide com o provedor alvo; registre a versão exata adotada e os resultados de integração.

## Recuperação e limites

Se nenhum alvo foi fornecido, resolva-o antes de alterar pins; nunca use latest. Apresente conflitos em vez de sobrescrevê-los. Reverta configurações e referências do provedor em conjunto e execute a suíte original restaurada.

## Atualizar para o esquema 3 do projeto

Mantenha o provedor e os arquivos anteriores até decidir pela atualização. Projetos que usam a versão anterior podem continuar com ela.

1. Verifique o provedor anterior e guarde a versão exata, o commit, o manifesto, o lock, as cópias dos padrões e as referências dos workflows. Confira os controles abaixo conforme as atividades do projeto. Registre onde as especificações ou políticas cobrem cada obrigação aplicável. Resolva as lacunas antes da troca.
2. Peça ao responsável que confirme `project.lifecycle_stage`. Use `development` antes do uso real, `production` em operação, inclusive para um MVP interno, e `deprecated` durante a descontinuação. Preserve os controles de produção até confirmar o encerramento. Mantenha a criticidade independente. Em uma única alteração revisada, fixe a versão de destino e o commit completo. Defina `schema_version: 3` em `.versat/project.yaml`, remova `project.domain` e preserve as demais configurações. Mantenha `internal` se for a visibilidade do repositório.
3. Gere novamente todo o `.versat/standards.lock` no formato 1. Use o índice de destino na versão 2 para incluir regras comuns, perfil, todas as tecnologias declaradas e criticidade. Registre cada caminho uma única vez com a versão e o hash SHA-256. Atualize as cópias dos padrões e as referências dos workflows em conjunto.
4. Na cópia limpa do provedor de destino, execute `python scripts/testing/provider.py --root <consumer>`. O código 0 confirma a seleção. Se o código 2 indicar o campo antigo, reveja o passo 2. Para um caminho obsoleto em `domains/`, repita o passo 3. Execute a validação completa conforme a visibilidade do projeto. Para reverter, restaure o provedor anterior e todos os arquivos salvos em conjunto e repita a verificação e a suíte original.

### Controles a revisar antes da atualização

- **Finanças** — Mantenha os cálculos reproduzíveis e sujeitos a revisão independente. Exija aprovação humana para transações relevantes e envios externos. Guarde entradas, regras, responsável e resultado na trilha de auditoria conforme a política de retenção.
- **Marketing** — Use fontes aprovadas para afirmações e materiais de marca. Registre destino, público, responsável e procedimento de correção ou reversão da publicação. Respeite consentimento e retenção de dados pessoais.
- **Vendas** — Preserve origem, responsável e classificação de acesso dos dados de clientes e oportunidades. Respeite aprovação, consentimento e limites de frequência nos contatos. Vincule compromissos aos termos aprovados.
- **Sucesso do cliente** — Restrinja o acesso ao contexto do cliente e guarde-o apenas pelo tempo necessário. Defina critérios de escalonamento e responsáveis pelas respostas automáticas. Mantenha os compromissos com clientes rastreáveis.

## Segurança de repositórios públicos no GitHub

Use o [procedimento de segurança do provedor exato (inglês)](../../guides/public-repository-security.md). Prepare os arquivos com `python scripts/bootstrap/public_security.py --output /tmp/public-security-staging` e execute `python validators/security/validate.py --repository owner/repository --live --output /tmp/public-security-report.json` a partir desse provedor. Para consumidores instalados, acrescente `--project-root /absolute/consumer` com o lock exato correspondente. Revise as diferenças e preserve checks mais fortes e conflitos de ownership; somente operações administrativas autorizadas aplicam a configuração.

A prontidão pública exige uma verificação atual e completa em modo live com `public_ready: true`. Um esqueleto local, check de política, snapshot salvo ou código de saída 0 isolado é insuficiente. Permissões ou observações ausentes permanecem não verificadas. Auditoria não autoriza edições; manutenção verifica correções autorizadas e nunca escolhe `latest` silenciosamente. Uma aprovação de CODEOWNER elegível atende à regra básica, mesmo quando ambos receberam solicitação de review. Contribuidores externos usam forks e PRs; o CI de forks não recebe credenciais administrativas. Publicação de release e adoção continuam separadas.

## Validação em projetos privados e públicos

Se um repositório privado já usa Actions, revise em conjunto a versão exata do provedor, os comandos personalizados, os workflows opcionais e herdados, as proteções e o procedimento de reversão. Se apenas a execução do check aprovado mudar, reabra o Design e depois as Tasks. Se os Requisitos exigirem CI, reabra os Requisitos primeiro. Preserve as aprovações e os resultados anteriores e execute o novo plano localmente.

[Procedimento técnico](../../guides/project-validation.md#private-pre-pr-validation)

## Atualizações opcionais

Experimente o [exemplo de proposta](../../guides/project-validation.md#managed-dependencies) em uma cópia limpa. Revise o patch local e o resultado da validação completa. Agrupe atualizações compatíveis, separe mudanças de versão principal ou anteriores à 1.0 e priorize correções de segurança. Se a resolução falhar, confira as restrições e os wheels aprovados antes de repetir.

Para habilitar verificações semanais, adapte o exemplo inativo `weekly.cron.example` em um agendador local autorizado. Só considere o monitoramento ativo após confirmar uma execução bem-sucedida com a configuração atual no último intervalo programado. Remova o agendamento para desativá-lo. As verificações obrigatórias continuam. Para reverter a adoção, restaure em conjunto a versão exata anterior do provedor, o lock dos Standards, os manifestos, os locks de pacotes, o ambiente, o script de validação e o verificador de relatórios correspondente. Repita a validação e confira as proteções existentes.

## Revise os canais de comunicação

Compare os procedimentos aprovados do blog e da lista de emails com `specs/product/overview.md` ou equivalente. Preserve responsável e público de cada um. Com a ausência do CMS confirmada e com email disponível, proponha [Markdown e email](publish-product-documentation.pt.md). Se as instruções de envio divergirem, peça ao responsável que resolva o conflito antes do envio. Revise só as alterações necessárias. Preserve a configuração e as versões fixadas. Se a adoção falhar, restaure as referências aprovadas anteriores.

## Referências

- [Skill (inglês)](../../../skills/project-maintenance/SKILL.md)
- [Changelog (inglês)](../../../CHANGELOG.md)
- [Migration (inglês)](../../../project-templates/README.md)

[Início rápido](../quickstart.pt.md) · [Harness](../../../README.pt.md)
