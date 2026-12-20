# Iniciar un proyecto

[English](project-bootstrap.md) | [Português](project-bootstrap.pt.md) | [Español](project-bootstrap.es.md)

Usa bootstrap para un proyecto nuevo o vacío. Proporciona propósito, responsable, perfil, visibilidad, criticidad, tecnologías y proveedor exacto del Harness. Los repositorios existentes con contenido usan mantenimiento.

El bootstrap genera el manifiesto del proyecto en la versión 3 y el lock en la versión 1. Registra el contexto de negocio en la descripción general del producto. El proveedor selecciona las reglas comunes, de perfil, tecnologías y criticidad. Para proyectos existentes, consulta la [guía de migración](project-maintenance.es.md#actualizar-al-esquema-3-del-proyecto).

## Pruébalo

Solicitud ilustrativa; reemplaza el ID o proporciona los datos reales del proyecto:

```text
Usa $project-bootstrap en este repositorio vacío. Reutiliza el brief del producto, pregunta por la identidad faltante y presenta una estructura y contexto de producto para revisión. No crees repositorios remotos ni PRs.
```

## Resultado esperado

Espera una estructura compuesta de base/perfil, specs/product/overview.md con vacíos de evidencia, .versat/project.yaml, .versat/standards.lock exacto y un cambio SDD project-bootstrap. El índice del proveedor resuelve Standards; los usuarios no eligen un subconjunto de políticas obligatorias. Revisa las hipótesis del producto antes de tratarlas como requisitos.

## Recuperación y límites

Una estructura vacía no demuestra una aplicación utilizable. Registra las comprobaciones de ejecución no disponibles y evita guías vacías o pasos ejecutables ficticios. Si hay contenido existente en conflicto, detente y clasifica el repositorio antes de componer plantillas.

## Seguridad de repositorios públicos en GitHub

Use el [procedimiento de seguridad del proveedor exacto (inglés)](../../guides/public-repository-security.md). Prepare los archivos con `python scripts/bootstrap/public_security.py --output /tmp/public-security-staging` y ejecute `python validators/security/validate.py --repository owner/repository --live --output /tmp/public-security-report.json` desde ese proveedor. Para consumidores instalados, añada `--project-root /absolute/consumer` con el lock exacto correspondiente. Revise las diferencias y preserve checks más fuertes y conflictos de ownership; solo operaciones administrativas autorizadas aplican la configuración.

La preparación pública exige una verificación actual y completa en modo live con `public_ready: true`. Un esqueleto local, check de política, snapshot guardado o código de salida 0 aislado es insuficiente. Los permisos u observaciones ausentes siguen sin verificar. La auditoría no autoriza ediciones; el mantenimiento verifica correcciones autorizadas y nunca elige `latest` silenciosamente. Una aprobación de CODEOWNER elegible satisface la regla básica, aunque ambos hayan recibido una solicitud de review. Los contribuidores externos usan forks y PRs; el CI de forks no recibe credenciales administrativas. La publicación de releases y su adopción siguen separadas.

## Validación en proyectos privados y públicos

Consulta la visibilidad antes de componer los archivos de validación. En un repositorio privado, instala el comando compartido y configura la máquina local de referencia. El agente omite la pregunta sobre runners y los workflows de validación de Actions. En un repositorio público, la configuración pública permite validar el PR con runners alojados. Confirma la visibilidad remota antes de declarar lista la configuración.

[Procedimiento técnico](../../guides/project-validation.md#private-pre-pr-validation)

## ¿Quién publica las novedades?

En `specs/product/overview.md`, registra por separado el CMS del blog y la lista de correo. Reutiliza la información recibida o enlaza el procedimiento aprobado. Identifica servicio, público y responsable sin direcciones ni credenciales. Por ejemplo, Marketing administra el blog para operadores y Soporte aún debe confirmar el acceso a la lista. Pide el procedimiento a Soporte y deja el envío pendiente. La ausencia confirmada permite las [alternativas](publish-product-documentation.es.md). Revisa el borrador antes de adoptarlo. No se configura ningún servicio.

## Referencias

- [Skill (inglés)](../../../skills/project-bootstrap/SKILL.md)
- [Templates (inglés)](../../../project-templates/README.md)
- [Project schema (inglés)](../../../schemas/project.schema.yaml)

[Inicio rápido](../quickstart.es.md) · [Harness](../../../README.es.md)

## Etapa operativa

Pide al responsable que confirme `project.lifecycle_stage`. Usa `development` antes del uso real, `production` en operación, incluso para un MVP interno, y `deprecated` durante la retirada. Conserva los controles de producción hasta verificar el cierre. Mantén la criticidad independiente.

Un sitio que gestiona un CMS y una lista de correo declara `terraform` incluso sin base de datos. Registra responsables y verificaciones aplazadas con motivos y condiciones para retomarlas. Un entorno de desarrollo puede bastar. Consumir únicamente el servicio de otro equipo no exige Terraform. Revisa los cambios de uso, destino o compromisos.
