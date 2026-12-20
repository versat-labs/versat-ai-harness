# Propuesta de revisión interna

**Título sugerido** · Guiar el primer uso y consolidar los anuncios por versión

[Issue #24](https://github.com/versat-labs/versat-ai-harness/issues/24) · Rama `codex/24-feature-adoption`. Sin historia de Shortcut identificada. Asunto sugerido para squash en inglés `feat: guide first use and consolidate product announcements by release`.

## Alcance

- Incorporar al flujo SDD la ayuda contextual accesible, la lista opcional de inicio y la recuperación de acciones. Excluir recorridos obligatorios y reservar los banners para situaciones críticas.
- Registrar por separado el CMS y la lista de correo durante el descubrimiento y el mantenimiento del proyecto.
- Derivar las notas del historial aprobado. Preparar un anuncio solo ante una función relevante, una mejora significativa de la experiencia o una acción requerida.
- Separar la preparación previa al merge de la publicación y el envío en producción. Comprobar el acceso y el historial por destinatario y versión incluso en despliegues graduales.

## Verificación local

[Informe de validación](review.md) con seis controles, 359 pruebas de la suite completa en una copia Git, 17 pruebas específicas repetidas, siete ejercicios supervisados y cinco familias de guías en tres idiomas. Se corrigió un posible segundo envío en la transición del piloto al despliegue general y se repitieron los controles.

## Pendiente

El [expediente](../../../specs/archive/feature-adoption/tasks.md) está en `specs/archive/feature-adoption/` con `closure: prepared`. Se mantienen la revisión humana y los controles remotos. Los proyectos y servicios de los ejercicios son simulados. No se modificaron productos consumidores ni se realizaron envíos.
