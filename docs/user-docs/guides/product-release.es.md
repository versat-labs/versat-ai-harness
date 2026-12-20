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
