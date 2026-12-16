# Validar el historial de migraciones por servicio

Borrador interno para [#30](https://github.com/versat-labs/versat-ai-harness/issues/30) en `codex/30-database-migration-standards`. No hay una historia de Shortcut asociada.

## Cambios

- Incorporar el estándar común al índice y conservar los controles de PostgreSQL. Cada consumidor adopta el proveedor y el archivo de bloqueo mediante revisión.
- Comparar dos revisiones de Git por servicio para detectar cambios en el historial, archivos ausentes y eliminación prematura. El consumidor conserva la herramienta, las pruebas del motor y la autoridad de despliegue.
- Documentar la integración y la recuperación en inglés, portugués y español.

## Verificación local

Pasaron [339 pruebas](CHECK-001.txt), incluidas las de [historial](CHECK-002.txt), [integración](CHECK-003.txt) y [recuperación](CHECK-004.txt). La [revisión de las guías](CHECK-005.md) reprodujo las mismas decisiones en los tres idiomas. El control SDD local de entrega aprobó los siete requisitos, 21 escenarios y nueve obligaciones de regresión.

## Límites y revisión

Revisar la selección de políticas, la declaración independiente de cambios y la separación entre comparación y ejecución. Las pruebas con SQLite y documentos JSON usan datos sintéticos. Cada consumidor debe demostrar compatibilidad y recuperación en su motor real. El [expediente SDD](../../../specs/archive/database-migration-standards/tasks.md) está archivado con `closure: prepared`. La revisión de los responsables y las comprobaciones remotas siguen siendo requisitos independientes.

Mensaje sugerido para la integración en un solo commit — `feat: validate service migration histories across database engines`
