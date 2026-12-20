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

## Planifica la primera acción útil

Pide «Planifica filtros guardados para operadores de facturación. La exportación cambió de lugar. Muestra cómo terminan su trabajo los usuarios nuevos y habituales». Revisa dónde descubren la función, el beneficio, el primer resultado y cómo corregir errores junto con la guía inicial.

En la vista vacía, ofrece **Guardar filtro** para reutilizar la búsqueda. Si falta configuración, enlaza al paso pendiente. Presenta la función una vez por usuario y mantén accesible la ayuda. Permite abrir y cerrar la ayuda opcional de fecha con teclado, toque o puntero y devuelve el foco al botón. En la ubicación anterior de la exportación, indica el nuevo comando. Muestra «Todas las cuentas» antes de cada exportación completa y el enlace de descarga al finalizar. Evita recorridos y banners de novedades. Retira el aviso urgente de interrupción cuando vuelva el servicio.

En Inicio, prueba con dos usuarios una lista opcional con acciones reales. Uno la oculta y vuelve a entrar después de añadir un elemento. Solo su lista sigue oculta. Restáurala en Configuración y comprueba que se conserva el progreso. En una CLI puede bastar un ejemplo de ayuda.

Un filtro nuevo y útil que además ahorra mucho tiempo genera una tarea de preparación. Por ejemplo, «Prepara el mensaje del piloto, confirma la disponibilidad con Facturación y enlaza las notas de la versión». Una reconexión obligatoria también justifica un anuncio por sí sola. Un retoque de una etiqueta no lo requiere. Deja el envío en las [instrucciones de puesta en producción](product-release.es.md), fuera de la lista previa a la integración.

## Referencias

- [SDD (inglés)](../../../sdd/README.md)
- [Process (inglés)](../../../sdd/process.md)
- [Metadata (inglés)](../../../sdd/metadata.md)

[Inicio rápido](../quickstart.es.md) · [Harness](../../../README.es.md)

## Etapa operativa

Un sitio que gestiona un CMS y una lista de correo declara `terraform` incluso sin base de datos. Registra responsables y verificaciones aplazadas con motivos y condiciones para retomarlas. Un entorno de desarrollo puede bastar. Consumir únicamente el servicio de otro equipo no exige Terraform. Revisa los cambios de uso, destino o compromisos.

La publicación por sí sola conserva la etapa. Antes del primer destino productivo o uso real, confirma la transición y exige evidencias de producción, incluso sin una etiqueta nueva. Las pruebas de preproducción mantienen las obligaciones del servicio activo. El despliegue requiere autorización aparte.
