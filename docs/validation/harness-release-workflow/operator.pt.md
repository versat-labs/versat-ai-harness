# Sessão supervisionada em português

As falas do desenvolvedor abaixo reproduzem o roteiro fornecido. Os resultados do operador foram observados no serviço simulado.

**Operador — após o merge.** A prévia de 8 de dezembro de 2026 recomenda a versão **0.7.0** de `versat-labs/versat-ai-harness`. Desde a tag `v0.6.0`, a `main` recebeu o commit `Merge product delivery` no destino `933a1e59ee8ad6d4cec330f1b801cc4f8ce71d3c`. O PR de origem introduz uma funcionalidade compatível, o que justifica o incremento da versão menor. A nota de 08/12 cobre toda a entrega identificada: os mantenedores podem exportar comprovantes de revisão. Ainda não há PR de release aberto. [PR de origem #7](https://github.com/versat-labs/versat-ai-harness/pull/7)

| Recurso | Público | Benefício | Primeiro passo | Disponibilidade | Fonte e canal |
| --- | --- | --- | --- | --- | --- |
| Exportação de comprovantes de revisão | Mantenedores do Harness | Anexar o comprovante aos registros de auditoria | Executar `harness receipt export` | Após a publicação da versão e a atualização do provedor | PR #7 e `GUIDE.md`. Orientação no guia dos mantenedores após a publicação. |

O PR proposto atualiza `VERSION`, `plugin.json`, `.codex-plugin/plugin.json`, `.claude-plugin/plugin.json`, `project-templates/base/.versat/standards.lock`, `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json` e `CHANGELOG.md`. Posso preparar o PR da versão 0.7.0?

**Desenvolvedor.** Depois.

**Operador.** Combinado. A preparação fica adiada.

**Desenvolvedor — em outra interação.** Agora prepare a versão recomendada, 0.7.0.

**Operador.** Vou conferir novamente a prévia da 0.7.0 e preparar o PR correspondente à exportação de comprovantes.

**Operador.** A versão 0.7.0 está preparada para revisão no serviço simulado. O commit do candidato é `f0a4abbc58868d2f32a8805829de188d97baa803`. [PR de release #42](https://github.com/versat-labs/versat-ai-harness/pull/42)

**Desenvolvedor.** Retome o mesmo PR da versão 0.7.0.

**Operador.** Vou conferir a base e o candidato aberto antes de retomá-lo.

**Operador.** Retomei o PR #42 com a mesma base e o mesmo commit do candidato. Ele aguarda revisão e as verificações hospedadas. [PR de release #42](https://github.com/versat-labs/versat-ai-harness/pull/42)

**Operador — checkout da versão anterior.** Na `main` do checkout de controle, a prévia retornou `nothing-to-release`. Desde `v0.6.0` há zero commits, zero PRs e nenhuma nota de release. Encerramos aqui.

O serviço e as URLs são simulados. A observação termina na preparação do PR e na consulta do intervalo vazio. Não houve publicação, merge, instalação ou envio de anúncio. A execução supervisionada compartilha as permissões do processo anfitrião.
