# Mantener un proyecto existente

[English](project-maintenance.md) | [Português](project-maintenance.pt.md) | [Español](project-maintenance.es.md)

Usa mantenimiento para actualizaciones o desviaciones en un repositorio existente. Proporciona identidad/lockfile actual, release destino explícita, adaptaciones locales y comandos de validación mantenidos.

## Pruébalo

Solicitud ilustrativa; reemplaza el ID o proporciona los datos reales del proyecto:

```text
Usa $project-maintenance para comparar este repositorio con la release destino exacta del Harness que proporcioné. Conserva los cambios locales, presenta conflictos de migración y un plan de rollback, y no publiques cambios remotos.
```

## Resultado esperado

Espera un diff revisable de snapshots de Standards, plantillas, referencias de capacidades y metadatos. Clasifica los artefactos del consumidor antes de moverlos. Conserva wrappers y pruebas propios. Valida con el proveedor destino; registra la versión exacta adoptada y los resultados de integración.

## Recuperación y límites

Si no se proporcionó un destino, resuélvelo antes de cambiar pins; nunca uses latest. Expón los conflictos en lugar de sobrescribirlos. Revierte configuración y referencias del proveedor juntas y ejecuta la suite original restaurada.

## Actualizar al esquema 3 del proyecto

Conserva el proveedor y los archivos anteriores hasta decidir la actualización. Los proyectos que usan la versión anterior pueden seguir con ella.

1. Verifica el proveedor anterior y guarda la versión exacta, el commit, el manifiesto, el lock, las copias de los estándares y las referencias de los workflows. Revisa los controles siguientes según las actividades del proyecto. Documenta dónde cubren las especificaciones o políticas cada obligación aplicable. Resuelve las brechas antes del cambio.
2. Pide al responsable que confirme `project.lifecycle_stage`. Usa `development` antes del uso real, `production` en operación, incluso para un MVP interno, y `deprecated` durante la retirada. Conserva los controles de producción hasta verificar el cierre. Mantén la criticidad independiente. En un único cambio revisado, fija la versión de destino y el commit completo. Define `schema_version: 3` en `.versat/project.yaml`, elimina `project.domain` y conserva los demás ajustes. Mantén `internal` si es la visibilidad del repositorio.
3. Vuelve a generar todo el archivo `.versat/standards.lock` en formato 1. Usa el índice de destino en versión 2 para incluir reglas comunes, perfil, todas las tecnologías declaradas y criticidad. Registra cada ruta una sola vez con la versión y el hash SHA-256. Actualiza las copias de los estándares y las referencias de los workflows en conjunto.
4. Desde la copia limpia del proveedor de destino, ejecuta `python scripts/testing/provider.py --root <consumer>`. El código 0 confirma la selección. Si el código 2 indica el campo anterior, revisa el paso 2. Para una ruta obsoleta en `domains/`, repite el paso 3. Ejecuta la validación completa según la visibilidad del proyecto. Para revertir, restaura el proveedor anterior y todos los archivos guardados en conjunto y repite la verificación y la suite original.

### Controles que se deben revisar antes de actualizar

- **Finanzas** — Mantén los cálculos reproducibles y sujetos a revisión independiente. Exige aprobación humana para transacciones relevantes y envíos externos. Conserva entradas, reglas, responsable y resultado en la pista de auditoría según la política de retención.
- **Marketing** — Usa fuentes aprobadas para las afirmaciones y los materiales de marca. Registra destino, público, responsable y procedimiento de corrección o reversión de la publicación. Respeta el consentimiento y la retención de datos personales.
- **Ventas** — Conserva origen, responsable y clasificación de acceso de los datos de clientes y oportunidades. Respeta aprobación, consentimiento y límites de frecuencia en los contactos. Vincula compromisos con los términos aprobados.
- **Éxito del cliente** — Restringe el acceso al contexto del cliente y consérvalo solo el tiempo necesario. Define criterios de escalamiento y responsables de las respuestas automáticas. Mantén la trazabilidad de los compromisos con clientes.

## Seguridad de repositorios públicos en GitHub

Use el [procedimiento de seguridad del proveedor exacto (inglés)](../../guides/public-repository-security.md). Prepare los archivos con `python scripts/bootstrap/public_security.py --output /tmp/public-security-staging` y ejecute `python validators/security/validate.py --repository owner/repository --live --output /tmp/public-security-report.json` desde ese proveedor. Para consumidores instalados, añada `--project-root /absolute/consumer` con el lock exacto correspondiente. Revise las diferencias y preserve checks más fuertes y conflictos de ownership; solo operaciones administrativas autorizadas aplican la configuración.

La preparación pública exige una verificación actual y completa en modo live con `public_ready: true`. Un esqueleto local, check de política, snapshot guardado o código de salida 0 aislado es insuficiente. Los permisos u observaciones ausentes siguen sin verificar. La auditoría no autoriza ediciones; el mantenimiento verifica correcciones autorizadas y nunca elige `latest` silenciosamente. Una aprobación de CODEOWNER elegible satisface la regla básica, aunque ambos hayan recibido una solicitud de review. Los contribuidores externos usan forks y PRs; el CI de forks no recibe credenciales administrativas. La publicación de releases y su adopción siguen separadas.

## Validación en proyectos privados y públicos

Si un repositorio privado ya usa Actions, revisa en conjunto la versión exacta del proveedor, los comandos personalizados, los workflows opcionales y heredados, las protecciones y la reversión. Si solo cambia la ejecución del check aprobado, reabre el Diseño y luego las Tareas. Si los Requisitos exigen CI, reábreles la revisión primero. Conserva las aprobaciones y los resultados anteriores y ejecuta el plan local revisado.

[Procedimiento técnico](../../guides/project-validation.md#private-pre-pr-validation)

## Actualizaciones opcionales

Prueba el [ejemplo de propuesta](../../guides/project-validation.md#managed-dependencies) en una copia limpia. Revisa el parche local y el resultado de la validación completa. Agrupa actualizaciones compatibles, separa cambios de versión mayor o anteriores a 1.0 y prioriza las correcciones de seguridad. Si falla la resolución, revisa las restricciones y los wheels aprobados antes de repetir.

Para habilitar controles semanales, adapta el ejemplo inactivo `weekly.cron.example` en un programador local autorizado. Solo considera activo el monitoreo tras confirmar una ejecución correcta con la configuración actual en el último intervalo programado. Elimina la tarea programada para desactivarlo. Los controles obligatorios continúan. Para revertir la adopción, restaura juntos la versión exacta anterior del proveedor, el lock de los Standards, los manifiestos, los locks de paquetes, el entorno, el script de validación y el verificador de informes correspondiente. Repite la validación y comprueba las protecciones existentes.

## Revisa los canales de comunicación

Compara los procedimientos aprobados del blog y de la lista de correo con `specs/product/overview.md` o su equivalente. Conserva el responsable y el público de cada uno. Si se confirma que no hay CMS y el correo funciona, propón [Markdown y correo](publish-product-documentation.es.md). Si las instrucciones de envío difieren, pide al responsable que resuelva el conflicto antes de enviar. Revisa solo los cambios necesarios. Conserva la configuración y las versiones fijadas. Si falla la adopción, recupera las referencias aprobadas anteriores.

## Referencias

- [Skill (inglés)](../../../skills/project-maintenance/SKILL.md)
- [Changelog (inglés)](../../../CHANGELOG.md)
- [Migration (inglés)](../../../project-templates/README.md)

[Inicio rápido](../quickstart.es.md) · [Harness](../../../README.es.md)
