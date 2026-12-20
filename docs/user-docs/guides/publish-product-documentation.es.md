# Publicar documentación de usuario y páginas de funcionalidades

[English](publish-product-documentation.md) | [Português](publish-product-documentation.pt.md) | [Español](publish-product-documentation.es.md)

Usa esta guía cuando la funcionalidad esté lista para sus lectores. La página de la funcionalidad les ayuda a decidir si resuelve su problema. La guía de usuario les permite completar la tarea y reconocer el resultado. Mantén ambos materiales alineados con el mismo comportamiento disponible y la misma revisión aprobada del contenido.

## Preparar y publicar

1. Designa a un responsable de producto para el contenido y a una persona encargada de publicar. Registra quién lo leerá, qué problema necesita resolver, cuándo ayuda la funcionalidad y qué acceso se prevé. Identifica una página de marketing y una guía de usuario para cada funcionalidad aplicable. Enlázalas desde la descripción general del producto o la guía de primeros pasos, según corresponda.
2. Elige destinos accesibles para el público previsto. El sitio de documentación, el centro de ayuda o el portal privado del producto pueden alojar las guías. El sitio de marketing aprobado o el catálogo del producto pueden alojar las páginas de funcionalidades. Registra las rutas de origen y la revisión que se publicará. Guarda las credenciales y las evidencias restringidas de descubrimiento en un lugar aprobado.
3. Escribe el material canónico en inglés y alinea las versiones en portugués y español. La página de la funcionalidad explica el beneficio y enlaza la guía correspondiente. La guía explica la preparación, una acción de ejemplo, el resultado esperado y los límites o pasos de recuperación pertinentes. Abre cada enlace de idioma y compara las afirmaciones, los pasos y los resultados. Indica cuando una referencia técnica solo esté disponible en inglés. Consulta la [validación del proyecto (en inglés)](../../guides/project-validation.md#documentation-reporting) para conocer el informe automático del PR.
4. Revisa la responsabilidad por el contenido, el público, la divulgación y los términos aplicables según el [Estándar de Licenciamiento y Publicación (en inglés)](../../../standards/core/licensing-publication.md). Obtén la aprobación aplicable del contenido y del acceso antes de divulgarlo. La persona autorizada revisa la vista previa y publica la revisión aprobada mediante el proceso habitual del destino elegido.
5. Verifica con el mismo nivel de acceso que tendrá el público previsto. Abre la descripción general, la página de la funcionalidad y la guía en cada idioma aplicable. Sigue sus enlaces, ejecuta la acción representativa y compara el resultado observado. Registra la revisión publicada, las direcciones y el resultado de la verificación. Si el resultado o el acceso son incorrectos, restaura la revisión aprobada anterior o retira las páginas afectadas, registra el problema y verifica la corrección.

Mantén la relación entre cada funcionalidad, su página y su guía, con el responsable y la revisión. Cuando cambie el comportamiento, actualiza el original y las traducciones juntos y repite las verificaciones afectadas. Si faltan la aprobación, el acceso o el destino, registra la publicación como pendiente, con el motivo, el responsable y el próximo paso. Registra el motivo cuando la publicación no sea aplicable.

## Ejemplos completos

**Funcionalidad publicable — exportación programada.** El equipo de Informes es responsable del contenido. Una revisión aprobada enlaza la página de la funcionalidad en el catálogo del producto con la guía del centro de ayuda en cada idioma. La página explica por qué la entrega programada ayuda a un equipo de informes. La guía indica cómo programar una exportación y confirmar que el calendario muestra la próxima ejecución. La persona encargada publica las versiones aprobadas y verifica los enlaces y el resultado con el acceso del lector. Si una traducción describe un resultado incorrecto, restaura la revisión aprobada anterior y coordina la corrección en todas las páginas afectadas.

**Funcionalidad restringida — reproducción de sesiones de soporte.** El equipo de Soporte necesita una guía para el personal autorizado, pero aún no se ha aprobado un destino restringido. Registra la publicación como pendiente, con el equipo de Soporte como responsable y la aprobación del destino y del acceso como próximo paso. Conserva el borrador en un lugar restringido aprobado. Después de la aprobación, verifica que el personal autorizado pueda abrirlo y que los lectores sin permiso no tengan acceso.

## Anuncios del producto

Para cambios pertinentes, prepara el texto antes de la integración. En la [revisión de la versión](product-release.es.md), agrupa los elementos por público. Registra una tarea operativa con versión, operador, fuente aprobada, condición de disponibilidad y ubicación de la evidencia. Comprueba el acceso en producción, los permisos y los enlaces finales para ese público antes de publicar o enviar. Usa las decisiones revisadas más recientes del producto.

| CMS del blog | Lista de correo | Acción |
| --- | --- | --- |
| Sí | Sí | Publica en el blog y envía el correo consolidado. |
| Sí | No | Publica en el blog y entrega el material para distribución manual. |
| No | Sí | Ofrece un Markdown separado en `docs/announcements/` y envía el correo. |
| No | No | Ofrece ese Markdown y entrega el material para distribución manual. |

**Ejemplo para operadores de Facturación cuando ambas funciones estén disponibles**

> **Dedica menos tiempo a preparar informes**
>
> Reutiliza tu búsqueda mensual. **Guarda un filtro** en la pantalla de resultados.
>
> Actualiza varios registros a la vez. **Selecciona los registros y elige Editar categoría.**
>
> [Lee las notas completas de la versión](https://example.invalid/releases/2.4.0).

Sustituye la dirección de ejemplo por el enlace verificado de las notas. Si los filtros son exclusivos del piloto, elimina el primer elemento para el público general. Envía como máximo un correo del producto por persona y versión. Antes de agrupar los elementos, excluye a quienes ya recibieron el correo de esa versión, incluso en el piloto o mediante envío manual. Si una etapa posterior habilita otro elemento para esas personas, actualiza el artículo y la ayuda del producto sin enviar otro correo. Espera la confirmación de los envíos inciertos. Para distribución manual, entrega al operador el asunto, texto final, público, momento y enlace para un canal aprobado de Slack, red social o lista privada.

Registra por separado la URL del artículo, la referencia del envío o la entrega del material. La entrega del material no demuestra el envío. La aceptación del proveedor no confirma la recepción. Si el artículo ya se publicó y el estado del correo es incierto, conserva el artículo, comprueba el envío con el responsable y repite solo las acciones pendientes confirmadas. Espera a resolver enlaces inaccesibles, fallos de servicio o permisos pendientes. Nunca traslades material privado a un destino público.
