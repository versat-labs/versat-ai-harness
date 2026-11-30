# Traducir una pantalla y una guía de usuario

[English](translation-coverage.md) | [Português](translation-coverage.pt.md) | [Español](translation-coverage.es.md)

Empieza en la raíz de una copia del Harness que incluya el validador, con Python 3.11 y los paquetes de `requirements-validation.txt` instalados en el entorno virtual activo. Copia el ejemplo a un directorio temporal. Los comandos siguientes operan sobre esa copia.

## Verificar y reparar el ejemplo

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

La pantalla muestra un título y un saludo a Ada en el idioma elegido. Ambas verificaciones deben pasar. Ahora retira el documento en español del área de publicación y el saludo en portugués del catálogo. Ejecuta cada verificación por separado.

```bash
mv guides/start.es.md start.es.backup
python -c 'import json, pathlib; p = pathlib.Path("messages/pt.json"); data = json.loads(p.read_text()); del data["welcome"]; p.write_text(json.dumps(data))'
docs
ui
python screen.py pt Ada
```

Se esperan dos fallos. El primero identifica `es` y `guides/start.es.md`. El segundo identifica `pt`, `messages/pt.json` y `welcome`. Al elegir portugués aún aparece el saludo en inglés por el mecanismo de respaldo. Restaura las traducciones y repite ambas verificaciones.

```bash
mv start.es.backup guides/start.es.md
cp "$provider/tests/fixtures/localization/messages/pt.json" messages/pt.json
docs
ui
cd "$provider"
```

## Aplicarlo a un proyecto

Declara los directorios y documentos Markdown según su público. Una guía de usuario publicada tiene versiones en inglés, `.es.md` y `.pt.md`. Las plantillas internas de PR y los registros SDD conservan sus idiomas asignados. Actualiza el alcance cuando añadas un área de publicación. En las pantallas nuevas revisa el texto visible, las etiquetas accesibles, los errores y los mensajes de validación. Un literal como `<button>Save</button>` elude el catálogo y necesita una clave de traducción.

Cuando cambie el significado en inglés, revisa ambas traducciones, los enlaces, los parámetros y las acciones esperadas. Si una frase en portugués sigue expresando la nueva intención, explica la decisión en el PR y revisa el español por separado. Las verificaciones automáticas comprueban la cobertura. La revisión humana evalúa el significado.

[Adopción en proyectos (inglés)](../../../project-templates/artifacts/validation/README.md#translation-checks) · [Estándar de idioma (inglés)](../../../standards/core/language.md) · [Guía de inicio](../quickstart.es.md)
