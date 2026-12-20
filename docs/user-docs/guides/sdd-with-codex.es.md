# SDD con Codex

[English](sdd-with-codex.md) | [Português](sdd-with-codex.pt.md) | [Español](sdd-with-codex.es.md)

Usa esta ruta para convertir una historia en especificaciones revisadas y retomar el trabajo entre chats. Comienza con un repositorio preparado, sus instrucciones, una issue real cuando exista y la versión seleccionada del Harness.

## Pruébalo

Solicitud ilustrativa; reemplaza el ID o proporciona los datos reales del proyecto:

```text
Usa $versat-sdd para inspeccionar el cambio <change-id> e informar su fase, aprobaciones, bloqueos y próxima acción permitida. No modifiques archivos.
```

## Resultado esperado

El informe identifica el mismo expediente y la evidencia de cada aprobación. En una planificación nueva, espera primero Proposal/Requirements; Design y Tasks siguen después de las aprobaciones correspondientes. Tras revisar Tasks, solicita explícitamente la implementación. Para pedir correcciones junto con validación, inclúyelo en la solicitud.

## Recuperación y límites

Si falta evidencia de revisión, revisa la versión presentada en lugar de recrear aprobaciones. Un requisito modificado reabre los gates afectados. Al retomar, conserva el ID del cambio; su ubicación en archivo no demuestra entrega.

## Referencias

- [SDD (inglés)](../../../sdd/README.md)
- [Process (inglés)](../../../sdd/process.md)
- [Metadata (inglés)](../../../sdd/metadata.md)

[Inicio rápido](../quickstart.es.md) · [Harness](../../../README.es.md)

## Etapa operativa

Un sitio que gestiona un CMS y una lista de correo declara `terraform` incluso sin base de datos. Registra responsables y verificaciones aplazadas con motivos y condiciones para retomarlas. Un entorno de desarrollo puede bastar. Consumir únicamente el servicio de otro equipo no exige Terraform. Revisa los cambios de uso, destino o compromisos.

La publicación por sí sola conserva la etapa. Antes del primer destino productivo o uso real, confirma la transición y exige evidencias de producción, incluso sin una etiqueta nueva. Las pruebas de preproducción mantienen las obligaciones del servicio activo. El despliegue requiere autorización aparte.
