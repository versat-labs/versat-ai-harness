# Validação e avaliações

[English](validation-and-evaluations.md) | [Português](validation-and-evaluations.pt.md) | [Español](validation-and-evaluations.es.md)

Escolha a verificação conforme o repositório e o resultado: consistência do pacote Harness, suítes da aplicação consumidora ou comportamento supervisionado de Skills. Prepare Python 3.11+ e as dependências de validação do provedor; dependências da aplicação são separadas.

## Experimente

Pedido ilustrativo; substitua o ID ou forneça os dados reais do projeto:

```text
Use $versat-sdd para validar <change-id> conforme o plano aprovado. Informe evidências reais e lacunas. Não corrija arquivos do produto neste pedido somente de validação.
```

## Resultado esperado

Na raiz do Harness, `./scripts/validate/run.sh --quality-base origin/main` verifica pacote, registros SDD e regressões mantidas. Ele não executa testes da aplicação de outro projeto. Execução de consumidores e avaliação supervisionada dos guias especializados são capacidades de fonte ainda não lançadas: use um provedor exato que as contenha e siga os pré-requisitos de adoção. Suítes obrigatórias completas, execuções direcionadas e observações supervisionadas têm limites de evidência distintos.

## Recuperação e limites

Espere pass, fail ou unable-to-verify com contagens/resultados reais e entradas testadas. Preserve tentativas falhas; falta de acesso, testes vazios ou observações indisponíveis não comprovam sucesso. Avalie cada obrigação de aceitação e regressão; sucesso estrutural não comprova aceitação semântica, identidade humana nem merge remoto.

## Validação em projetos privados e públicos

Em um projeto privado, use a máquina de referência preparada e o checkout exato do provedor. Execute o comando abaixo após commitar o arquivo documental. Em caso de sucesso, ele informa o caminho do JSON compartilhável e o SHA-256. Se a máquina estiver indisponível, restaure o ambiente e execute novamente no local. Preserve a tentativa que falhou.

```sh
bash scripts/validate/run.sh --pre-pr --target origin/main --change example-change
```

[Procedimento técnico](../../guides/project-validation.md#private-pre-pr-validation)

## Migrações de banco de dados

Quando o serviço altera dados persistentes, revise uma versão exata do provedor e atualize o arquivo de bloqueio dos padrões. Siga a [configuração](../../guides/project-validation.md#database-migrations) para verificar o estado inicial e registrar o serviço. Na raiz do consumidor, confira uma nova entrada de `.versat/migrations/orders.json` com os commits de referência e candidato verificados.

```sh
"$PYTHON" "$VERSAT_HARNESS_ROOT/validators/migrations/validate.py" --root . --base "$BASE_OID" --candidate "$CANDIDATE_OID" --service orders --expect-change
```

Se a verificação estrutural passar, `appended` incluirá `address-v2`. Uma mudança declarada sem nova entrada gera `migration-required`. Rejeite a renomeação direta na revisão. Remover o campo antigo na mesma versão em que se adiciona o novo gera `premature-contract`. Se faltarem evidências, recupere o histórico Git e repita a verificação.

Em uma tabela, adicione uma coluna de entrega. Em um documento, adicione um campo de endereço aninhado. Nos dois casos, teste leituras e gravações das duas versões no motor escolhido, retome uma migração de dados interrompida e reconcilie edições concorrentes. O pipeline do consumidor verifica a versão e o destino antes de aplicar as mudanças pendentes com acesso exclusivo. Mantenha a reversão da aplicação segura até retirar os clientes antigos e as versões de retorno. Só então autorize a remoção em uma versão posterior, com recuperação testada. Em caso de falha parcial, pare, confira o estado persistido e aplique uma correção ou restaure os dados preservando as gravações posteriores. A validação estrutural sozinha não autoriza o deploy.

## Pacotes gerenciados

Escolha uma versão exata do provedor que contenha o recurso, atualize o lock dos Standards e preserve as verificações personalizadas. Siga a [configuração Python](../../guides/project-validation.md#managed-dependencies) para autorizar nomes públicos e preparar os wheels aprovados. Para uma atualização compatível, altere a versão direta em `requirements.in`, regenere `requirements.txt` com hashes e execute `bash scripts/validate/run.sh --quality-base origin/main`. Uma versão divergente causa falha. Reconcilie as restrições, regenere o arquivo e repita. Use verificações locais aprovadas para pacotes privados. Em projetos privados, mantenha a validação pré-PR local.

Exija Mac e Linux juntos apenas na homologação inicial e em alterações relevantes de compatibilidade. Use Linux nativo ou um contêiner Linux no Docker local, inclusive no Windows. Não é preciso provisionar VMs.

## Referências

- [Project validation (inglês)](../../guides/project-validation.md)
- [Skill evaluations (inglês)](../../guides/skill-evaluations.md)
- [SDD validation (inglês)](../../../validators/sdd/README.md)

[Início rápido](../quickstart.pt.md) · [Harness](../../../README.pt.md)

## Fase operacional

Para recursos gerenciados, incorpore a suíte Terraform revisada, preserve as verificações próprias e inclua inventário, fontes, locks, decisão e roteiro de operação. Execute o comando completo abaixo. Um teste simulado valida apenas o exemplo. Pare diante de plano vencido, provedor sem suporte ou evidência ausente. Em repositórios privados, remova os jobs de validação conflitantes mediante revisão, confira exigências herdadas e restaure o ambiente local fixado antes de repetir. Nunca substitua a execução local por Actions.

```sh
bash scripts/validate/run.sh --quality-base origin/main
```
