# Adopción de la publicación de versiones

El proveedor histórico v0.6.0 carece de la Skill `project-release`. Además, el proyecto tiene un ejemplo de configuración en la raíz y le falta el contrato versionado `.versat/release.yaml`. La vista previa del proyecto se detuvo al comprobar ese archivo.

Para habilitarla, abre un PR de mantenimiento que fije una versión compatible del proveedor y su commit exacto, actualice el script de validación correspondiente y registre el contrato del propio producto. Verifica en el PR el repositorio `example/billing`, la rama `main`, el patrón `bill-{version}`, la etiqueta publicada de partida y los archivos `VERSION` y `CHANGELOG.md`. Conserva las suites existentes, la validación privada en la máquina de referencia y los controles independientes. Tras la revisión e integración del PR, ejecuta la vista previa con el proveedor fijado.
