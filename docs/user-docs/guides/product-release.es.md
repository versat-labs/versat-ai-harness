# Publicar una versión del producto

[English](product-release.md) | [Português](product-release.pt.md) | [Español](product-release.es.md)

Usa el proveedor exacto adoptado por el producto. Un servicio público de facturación puede declarar package.json y los campos correspondientes del archivo de bloqueo de npm. Un libro contable privado puede declarar VERSION. Adopta el contrato en un PR de bootstrap o mantenimiento y conserva las comprobaciones existentes.

Pide «Muéstrame la vista previa de la versión de facturación». Revisa la última etiqueta, los PR incluidos, el commit de destino, la compatibilidad y las notas. Una corrección compatible en 2.3.4 sugiere 2.3.5. Una nueva función sugiere 2.4.0. Pide «Prepara la 2.4.0» para abrir o retomar el PR. Tras confirmar la integración de una función del Harness, el agente puede ofrecer la preparación una vez. Responde «Más tarde» para aplazarla y retómala cuando quieras.

Para una exportación del Harness, enlaza el PR de origen, identifica a los mantenedores como destinatarios y muestra el primer comando de exportación de la guía. Para alertas de facturación, enlaza la decisión de la función, identifica a los operadores financieros y explica cómo activar las alertas. Si dependen de una bandera de despliegue, indica cuándo estarán disponibles. Conserva el borrador del canal financiero hasta el despliegue y la autorización de envío. El mantenimiento puede usar solo notas técnicas. Para funciones antiguas elige las notas, una guía existente o el aplazamiento.

Los proyectos públicos conservan las comprobaciones alojadas obligatorias. Los proyectos privados generan el informe local en la máquina de referencia y lo verifican contra el PR abierto. Tras la aprobación independiente, las comprobaciones y la integración, solicita la publicación por número de PR. Verifica la etiqueta anotada, el SHA de integración y la URL. Una nueva solicitud retoma una publicación parcial. La instalación y el despliegue de funciones se observan por separado.

La issue 24 trata la planificación, la incorporación de usuarios y el descubrimiento de funciones. La preparación de la versión aprovecha esas decisiones. [#24](https://github.com/versat-labs/versat-ai-harness/issues/24)

[CLI](../../../scripts/release/README.md)

## Etapa operativa

La publicación por sí sola conserva la etapa. Antes del primer destino productivo o uso real, confirma la transición y exige evidencias de producción, incluso sin una etiqueta nueva. Las pruebas de preproducción mantienen las obligaciones del servicio activo. El despliegue requiere autorización aparte.

## Consulta y comparte las notas de la versión

Compara los cambios desde la etiqueta anterior con `CHANGELOG.md`, incluidos los commits con títulos atípicos. Explica impacto, disponibilidad, acciones necesarias y enlaces útiles. Corrige omisiones o duplicados mediante la revisión habitual antes de preparar la versión. [Exporta la sección integrada](../../../scripts/release/README.md#export-the-verified-version) a una copia temporal de `docs/releases/<versión>.md`. Compárala con la vista previa y el contenido publicado. Deja los archivos derivados fuera del PR de publicación rutinaria.

En repositorios públicos personales o de organizaciones con [GitHub Free](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), publica con autorización las notas revisadas en GitHub Releases. Para [recibir solo avisos de versiones](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), elige **Watch → Custom → Releases**. Activa el correo para la actividad observada en la [configuración de notificaciones](https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications). Dar una estrella o seguir una cuenta no suscribe a las versiones. La recepción depende del acceso y las preferencias. En otros casos, confirma la gratuidad de cada función. Si hay dudas, ofrece el Markdown a lectores autorizados, registra la limitación y resuelve los conflictos de publicación con el responsable.

Una vez adoptado el nuevo Harness, indica a los responsables «Planifica la primera acción exitosa antes del desarrollo. Pide a Codex que planifique filtros guardados con [SDD](sdd-with-codex.es.md)». El operador enlaza las notas verificadas de esa versión. Reúne los elementos pertinentes en una [tarea de producción](publish-product-documentation.es.md) para el responsable del producto. El mantenimiento rutinario termina con las notas. Las notificaciones de GitHub son independientes del despliegue y del correo del producto.
