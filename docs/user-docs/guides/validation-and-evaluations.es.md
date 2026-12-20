# Validación y evaluaciones

[English](validation-and-evaluations.md) | [Português](validation-and-evaluations.pt.md) | [Español](validation-and-evaluations.es.md)

Elige la verificación según el repositorio y el resultado: consistencia del paquete Harness, suites de la aplicación consumidora o comportamiento supervisado de Skills. Prepara Python 3.11+ y las dependencias de validación del proveedor; las dependencias de la aplicación son independientes.

## Pruébalo

Solicitud ilustrativa; reemplaza el ID o proporciona los datos reales del proyecto:

```text
Usa $versat-sdd para validar <change-id> según el plan aprobado. Informa evidencia real y vacíos. No corrijas archivos del producto en esta solicitud de solo validación.
```

## Resultado esperado

En la raíz del Harness, `./scripts/validate/run.sh --quality-base origin/main` verifica paquete, registros SDD y regresiones mantenidas. No ejecuta pruebas de la aplicación de otro proyecto. La ejecución de consumidores y evaluación supervisada de las guías especializadas son capacidades de código fuente aún no publicadas: usa un proveedor exacto que las contenga y sigue los prerrequisitos de adopción. Suites obligatorias completas, ejecuciones dirigidas y observaciones supervisadas tienen límites de evidencia distintos.

## Recuperación y límites

Espera pass, fail o unable-to-verify con conteos/resultados reales y entradas probadas. Conserva intentos fallidos; falta de acceso, pruebas vacías u observaciones no disponibles no demuestran éxito. Evalúa cada obligación de aceptación y regresión; el éxito estructural no demuestra aceptación semántica, identidad humana ni merge remoto.

## Validación en proyectos privados y públicos

En un proyecto privado, usa la máquina de referencia preparada y el checkout exacto del proveedor. Ejecuta el comando siguiente después de confirmar el archivo documental en Git. Un resultado satisfactorio muestra la ruta del JSON que se puede compartir y su SHA-256. Si la máquina no está disponible, restaura el entorno y vuelve a ejecutar la validación local. Conserva el intento fallido.

```sh
bash scripts/validate/run.sh --pre-pr --target origin/main --change example-change
```

[Procedimiento técnico](../../guides/project-validation.md#private-pre-pr-validation)

## Migraciones de bases de datos

Cuando un servicio modifica datos persistentes, revisa una versión exacta del proveedor y actualiza el archivo de bloqueo de estándares. Sigue la [configuración](../../guides/project-validation.md#database-migrations) para verificar el estado inicial y registrar el servicio. Desde la raíz del consumidor, comprueba una nueva entrada en `.versat/migrations/orders.json` con los commits de referencia y candidato verificados.

```sh
"$PYTHON" "$VERSAT_HARNESS_ROOT/validators/migrations/validate.py" --root . --base "$BASE_OID" --candidate "$CANDIDATE_OID" --service orders --expect-change
```

Si la comprobación estructural pasa, `appended` incluirá `address-v2`. Un cambio declarado sin entrada nueva genera `migration-required`. Rechaza el cambio directo de nombre durante la revisión. Eliminar el campo anterior en la misma versión que incorpora el nuevo genera `premature-contract`. Si faltan evidencias, recupera el historial de Git y repite la comprobación.

En una tabla, agrega una columna de entrega. En un documento, agrega un campo de dirección anidado. En ambos casos prueba lecturas y escrituras de ambas versiones en el motor elegido, reanuda una migración de datos interrumpida y concilia las ediciones concurrentes. El proceso de despliegue del consumidor verifica la versión y el destino antes de aplicar los cambios pendientes con acceso exclusivo. Mantén segura la reversión de la aplicación hasta retirar los clientes antiguos y las versiones de retorno. Solo entonces autoriza la eliminación en una versión posterior con recuperación probada. Ante un fallo parcial, detén el despliegue, comprueba el estado persistido y aplica una corrección o restaura los datos conservando las escrituras posteriores. La validación estructural por sí sola no autoriza el despliegue.

## Paquetes gestionados

Elige una versión exacta del proveedor que incluya la función, actualiza el lock de los Standards y conserva los controles personalizados. Sigue la [configuración de Python](../../guides/project-validation.md#managed-dependencies) para autorizar nombres públicos y preparar los wheels aprobados. Para una actualización compatible, cambia la versión directa en `requirements.in`, regenera `requirements.txt` con hashes y ejecuta `bash scripts/validate/run.sh --quality-base origin/main`. Una versión discrepante produce un fallo. Concilia las restricciones, regenera el archivo y repite. Usa controles locales aprobados para paquetes privados. En proyectos privados, mantén la validación previa al PR en local.

Exige Mac y Linux juntos solo en la homologación inicial y en cambios relevantes de compatibilidad. Usa Linux nativo o un contenedor Linux en Docker local, incluso en Windows. No hace falta aprovisionar máquinas virtuales.

## Referencias

- [Project validation (inglés)](../../guides/project-validation.md)
- [Skill evaluations (inglés)](../../guides/skill-evaluations.md)
- [SDD validation (inglés)](../../../validators/sdd/README.md)

[Inicio rápido](../quickstart.es.md) · [Harness](../../../README.es.md)

## Etapa operativa

Para recursos gestionados, incorpora la suite de Terraform revisada, conserva los controles propios e incluye inventario, fuentes, locks, decisión y guía operativa. Ejecuta el comando completo de abajo. Una prueba simulada valida solo el ejemplo. Detente ante un plan vencido, proveedor incompatible o evidencia ausente. En repositorios privados, elimina mediante revisión los trabajos de validación en conflicto, comprueba los requisitos heredados y restaura el entorno local fijado antes de repetir. Nunca sustituyas la ejecución local por Actions.

```sh
bash scripts/validate/run.sh --quality-base origin/main
```
