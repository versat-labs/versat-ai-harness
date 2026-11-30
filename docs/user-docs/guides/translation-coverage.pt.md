# Traduzir uma tela e um guia de usuário

[English](translation-coverage.md) | [Português](translation-coverage.pt.md) | [Español](translation-coverage.es.md)

Comece na raiz de uma cópia do Harness que inclua o validador, com Python 3.11 e os pacotes de `requirements-validation.txt` instalados no ambiente virtual ativo. Copie o exemplo para um diretório temporário. Os comandos abaixo operam sobre essa cópia.

## Verificar e corrigir o exemplo

```bash
provider="$(pwd)"
sample="$(mktemp -d)"
cp -R "$provider/tests/fixtures/localization/." "$sample/"
cd "$sample"
docs() { python "$provider/validators/localization/validate.py" docs --root . --directory guides; }
ui() { python "$provider/validators/localization/validate.py" ui --root . --en messages/en.json --es messages/es.json --pt messages/pt.json; }
for locale in en es pt; do python screen.py "$locale" Ada; done
docs
ui
```

A tela mostra um título e uma saudação para Ada no idioma selecionado. As duas verificações devem passar. Agora retire o documento em espanhol da área de publicação e a saudação em português do catálogo. Execute cada verificação separadamente.

```bash
mv guides/start.es.md start.es.backup
python -c 'import json, pathlib; p = pathlib.Path("messages/pt.json"); data = json.loads(p.read_text()); del data["welcome"]; p.write_text(json.dumps(data))'
docs
ui
python screen.py pt Ada
```

Você deve ver duas falhas. A primeira identifica `es` e `guides/start.es.md`. A segunda identifica `pt`, `messages/pt.json` e `welcome`. Ao selecionar português, a tela ainda exibe a saudação em inglês por fallback. Restaure as traduções e repita as duas verificações.

```bash
mv start.es.backup guides/start.es.md
cp "$provider/tests/fixtures/localization/messages/pt.json" messages/pt.json
docs
ui
cd "$provider"
```

## Aplicar em um projeto

Declare diretórios e documentos Markdown de acordo com o público. Um guia de usuário publicado tem versões em inglês, `.es.md` e `.pt.md`. Templates internos de PR e registros SDD mantêm seus idiomas definidos. Atualize o escopo ao criar uma área de publicação. Em telas novas, revise textos visíveis, rótulos acessíveis, erros e mensagens de validação. Um literal como `<button>Save</button>` ignora o catálogo e precisa de uma chave de tradução.

Quando o sentido do texto em inglês mudar, confira as duas traduções, os links, os parâmetros e as ações esperadas. Se uma frase em português continuar expressando a nova intenção, registre a razão no PR e revise o espanhol separadamente. As verificações automáticas conferem a cobertura. A revisão humana avalia o sentido.

[Adoção em projetos (inglês)](../../../project-templates/artifacts/validation/README.md#translation-checks) · [Padrão de idioma (inglês)](../../../standards/core/language.md) · [Guia de início](../quickstart.pt.md)
