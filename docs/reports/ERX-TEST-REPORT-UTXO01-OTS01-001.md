# ERX-911 System byLAEV
# Informe técnico de resultados, evidencias y funcionamiento
**Informe:** ERX-TEST-REPORT-UTXO01-OTS01-001  
**Fecha de corte:** 30 de noviembre de 2026, 07:43 (UTC−06:00)  
**Repositorio:** https://github.com/byLAEV/ERX-911-System-byLAEV  
**Rama evaluada:** `security/utxo01-primary-security-gate-002`  
**Commit evaluado:** `0c19e6673246c09525518cd20384a84f14c6ab68`  
**PR:** #58 — abierto, Draft, no fusionado.

---

## 1. Resumen ejecutivo

Se revisaron los workflows de GitHub Actions y el diff de la PR #58. Hay ejecuciones automatizadas satisfactorias en tres versiones de Python para la puerta UTXO-01, y ejecuciones satisfactorias del candidato de seguridad consolidado. Los resultados demuestran que las pruebas de software definidas en esos workflows pasaron en los commits identificados.

**No demuestran que ERX sea imposible de evadir, que el 911 esté protegido frente a cualquier ataque telefónico real, ni que exista una integración operativa con una central de emergencias o un carrier.** La implementación examinada es un motor de referencia Python/SQLite con autorizaciones institucionales inyectadas y fixtures sintéticos. No ejecuta por sí misma transferencia SIP/PSTN real ni autentica troncales de operador.

La jerarquía de diseño queda establecida así:
- **UTXO-01:** único gate obligatorio de seguridad para la autorización/transferencia inicial.
- **OTS-01:** evidencia asíncrona y no bloqueante; no decide ni autoriza el enrutamiento.
- **UTXO-02 y UTXO-03:** etapas posteriores diferibles; no pueden sustituir ni eludir UTXO-01.

La continuidad del servicio telefónico oficial debe permanecer independiente de ERX. Si ERX falla, el mecanismo institucional telefónico nativo/fallback debe seguir atendiendo emergencias.

## 2. Identificación de los commits y ramas

| Elemento | Identificador | Estado |
|---|---|---|
| Candidato primario UTXO-01 | `0c19e6673246c09525518cd20384a84f14c6ab68` | CI PASS |
| PR #58 | `security/utxo01-primary-security-gate-002` | Draft, abierto |
| Base de PR #58 | `security/erx-official-candidate-hardening-001` | No es main |
| Candidato consolidado previo | `1604fab8c98b13ada64e10476ecfb4ebb3bb5e96` | CI PASS |
| PR #57 | Candidato consolidado | Draft, abierto |

**Importante:** PR #58 no está dirigido directamente a `main`; su base actual es la rama de candidato `security/erx-official-candidate-hardening-001`. Por tanto, sus cambios no están integrados en main ni constituyen todavía una versión oficial liberada.

## 3. Cambios de código incluidos en PR #58

### 3.1 Protección de configuración JTI en el motor

Archivo: `erx_utxo/core.py`

Se añadió una guarda en el constructor de `ERXUTXOEngine`. Si el verificador Ed25519 declara que opera con `allow_unsafe_no_replay_registry=True`, el motor rechaza su uso salvo que el propio motor haya sido construido con `allow_unsafe_test_authorizations=True`.

Propósito:
- Evitar que un verificador de pruebas sin registro persistente JTI se use accidentalmente en una configuración normal.
- Mantener el bypass únicamente para fixtures de prueba explícitos.
- No debilitar la regla de producción para hacer pasar pruebas.

Límite: esta guarda cubre la combinación de configuración que conoce el constructor. No sustituye una auditoría completa de todos los entrypoints, fábricas, archivos de configuración, empaquetado y despliegue comercial.

### 3.2 Prueba de regresión de la guarda

Archivo: `tests/test_auth_engine_integration.py`

Se añadió una prueba que construye un verificador con bypass JTI y comprueba que el motor en modo normal lance `ValueError` con el mensaje `test-only`.

### 3.3 Pruebas de jerarquía UTXO-01 / OTS

Archivo: `tests/test_utxo01_primary_gate.py`

Incluye dos casos:
1. Un flujo sintético de recepción y aceptación de transferencia que comprueba que el registro de fase 1 no necesita UTXO-02 ni UTXO-03 y que el estado OTS queda `PENDING`.
2. Un caso de autorización primaria inválida que comprueba que no se creen UTXOs ni estado OTS para esa llamada.

**Advertencia de interpretación:** el primer caso utiliza `allow_unsafe_test_authorizations=True` y banderas de autorización simuladas. Es una prueba de estructura del flujo, no una validación criptográfica institucional de un carrier ni una llamada real.

### 3.4 Workflow dedicado

Archivo: `.github/workflows/utxo01-primary-security-gate.yml`

Matriz de Python 3.10, 3.11 y 3.12. Instala el extra `.[ots]`, ejecuta:
- pruebas de gate UTXO-01;
- pruebas UTXO single-spend y concurrencia;
- protección Ed25519/JTI;
- suite completa.

La instalación de `.[ots]` demuestra que el job solicita las dependencias declaradas en ese extra. No demuestra por sí sola que se haya contactado un calendario público OpenTimestamps ni que se haya verificado una atestación Bitcoin.

### 3.5 Documento normativo

Archivo: `docs/security/ERX-UTXO-01-PRIMARY-911-SECURITY-GATE-001.md`

Define:
- UTXO-01 como gate primario obligatorio;
- OTS-01 como proceso asíncrono;
- UTXO-02/03 como etapas posteriores no obligatorias para el primer gate;
- límites de lo que prueba un UTXO;
- amenazas de identidad de ingreso, destino, replay, persistencia y telecom;
- criterios de salida y requisitos pendientes.

## 4. Resultados verificables de CI

### 4.1 Workflow UTXO-01 Primary Security Gate

Ejecución A:  
https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46332709429

Ejecución B:  
https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46332714546

Ambas ejecuciones:
- estado: completed;
- conclusión: success;
- commit: `0c19e6673246c09525518cd20384a84f14c6ab68`;
- jobs: Python 3.10, 3.11 y 3.12;
- en cada job pasaron los pasos de instalación, gate primario, single-spend/concurrencia, Ed25519/JTI y regresión completa.

Los logs de la ejecución A muestran:
- suite UTXO-01 primaria: 2 tests;
- suite UTXO single-spend/concurrency: 35 tests;
- suite de registro JTI: 3 tests;
- suite de integración auth: 3 tests;
- suite de registro/replay: 8 tests;
- suite completa: **79 tests**.

Las suites enfocadas se solapan con la suite completa; no deben sumarse como pruebas únicas. La cifra de regresión total registrada es 79 por versión de Python. Los mismos pasos terminaron correctamente en las tres versiones.

### 4.2 Workflow ERX Official Candidate Security Gate

Ejecución:  
https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331686607

Commit: `1604fab8c98b13ada64e10476ecfb4ebb3bb5e96`

Tres jobs exitosos: Python 3.10, 3.11 y 3.12. Cada job pasó:
- puerta de registro persistente JTI obligatorio;
- replay persistente, concurrencia y rollback;
- consumo único UTXO y concurrencia;
- pruebas adversariales Ed25519 y procedencia de eventos;
- pruebas de vinculación exacta del manifiesto OTS;
- suite completa: **76 tests**;
- laboratorio sintético de llamada de emergencia.

Estos 76 tests corresponden a ese commit anterior, no al commit actual de PR #58, cuya suite completa es 79 tests.

### 4.3 Workflows adicionales de ramas de corrección

- Laboratorio ejecutable: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331767772 — success.
- Registro JTI: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331807777 — success.
- Registro JTI, segunda ejecución: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331813797 — success.

Estos resultados pertenecen a ramas y commits específicos. Son evidencia complementaria de correcciones, no una única ejecución del mismo commit de PR #58.

### 4.4 Workflow adversarial UTXO-01 / OTS-01

Ejecución:  
https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46329866552

Conclusión: success. Jobs Python 3.10, 3.11 y 3.12. Pasaron los pasos:
- UTXO-01 single-use y concurrency;
- autorización adversarial Ed25519;
- replay y rollback JTI persistente;
- procedencia de eventos y puente de manifiesto OTS exacto;
- regresión completa.

Su ejecución anterior falló:
- https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46329811835
- https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46329791362
- https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46329788352

Las ejecuciones fallidas se conservan como historial. La ejecución posterior exitosa no borra esos hallazgos; únicamente acredita que el commit corregido superó el workflow.

## 5. Funcionamiento del modelo en el estado actual

### 5.1 Flujo conceptual requerido

1. El adaptador institucional recibe el evento desde una entrada telefónica que la institución haya autenticado.
2. ERX valida identidad criptográfica del emisor, vigencia, alcance, identificador único JTI, llamada y destino.
3. El destino institucional debe estar permitido por la política de jurisdicción.
4. Se crea/valida el estado UTXO-01 y se vincula a la llamada, sesión, destino, ruta y nonce.
5. El destino devuelve una aceptación autenticada vinculada a la misma llamada y al mismo outpoint.
6. El estado pendiente se consume atómicamente una sola vez.
7. Se persiste el resultado y el manifiesto JSON exacto para la evidencia.
8. Un trabajador separado procesa OTS de manera asíncrona. La llamada no espera a calendarios ni a confirmación Bitcoin.
9. UTXO-02 y UTXO-03 pueden registrar etapas posteriores, pero nunca autorizan una ruta alternativa que omita UTXO-01.

### 5.2 Qué hace realmente el prototipo

El motor Python/SQLite implementa transiciones de estado, consumo UTXO, autorización inyectada y estado/outbox OTS. Los tests verifican reglas de software en el entorno CI.

No se ha demostrado en estos workflows:
- conexión a una troncal real de carrier;
- autenticación mutua SIP entre dos PSAP/centros;
- enrutamiento PSTN/SIP real;
- comprobación con datos institucionales reales de jurisdicción;
- respuesta firmada por una central de emergencias real;
- continuidad operativa de un centro 911 real durante la caída de ERX.

## 6. Evidencia OTS: distinción crítica

Hay pruebas automatizadas de vinculación exacta entre manifiesto y evidencia OTS, y el workflow de integración real existe:

`.github/workflows/erx-real-ots-integration.yml`

Este workflow ofrece dos modos manuales:
- `stamp`: instala `.[ots]`, usa el cliente `ots` real, genera JSON sintético, ejecuta `ots stamp`, guarda juntos el JSON original y su `.ots`, además de hashes.
- `verify`: descarga el par desde el run de origen, ejecuta `ots verify -f`, exige una línea de éxito con bloque Bitcoin, genera un reporte posterior y comprueba que una copia alterada del JSON falle.

**En la revisión de las últimas 100 ejecuciones consultadas no aparece ninguna ejecución de ese workflow manual de integración real.** Por tanto, a la fecha de corte:
- no hay evidencia aportada aquí de un par JSON/OTS generado por calendario público;
- no hay evidencia de que ese par haya sido verificado hasta una atestación de bloque Bitcoin;
- no hay artefacto de verificación real que se pueda adjuntar como resultado satisfactorio.

No se debe llamar “OTS verificado en Bitcoin” a las pruebas de vinculación sintética del manifiesto. El workflow real está preparado, pero todavía requiere ejecutar primero `stamp` y después `verify` sobre el mismo artefacto.

## 7. Amenazas cubiertas y no cubiertas

| Área | Evidencia actual | Límite |
|---|---|---|
| Doble consumo UTXO | Tests de single-use/concurrencia | Pruebas de software local/CI; no autoridad multi-centro |
| Replay JTI | Registro persistente, repetición y rollback en tests | Falta auditoría de todos los caminos de despliegue |
| Ed25519 | Tests de firma, alcance y configuración | No prueba custodia institucional real ni rotación operativa |
| Manifiesto OTS | Tests de binding exacto | No equivale a anclaje Bitcoin real |
| SIP/PSTN | Requisitos documentados | Sin integración real acreditada |
| Suplantación de troncal | Amenaza especificada | Sin prueba contra carrier/PSAP real |
| Partición entre centros | Requisito documentado para etapa posterior | PostgreSQL multi-centro aún no acreditado |
| Recuperación de backups | Algunas pruebas de rollback JTI | No demuestra restauración integral multi-centro |
| Continuidad 911 | Requisito de arquitectura | Sin prueba institucional de continuidad/fallback |

## 8. Riesgos técnicos y condiciones de cierre

1. **Autoridad JTI:** mantener persistencia obligatoria, protección contra rollback y auditoría de todos los puntos de entrada comerciales.
2. **UTXO-01:** pasar a autorización firmada en el camino productivo; eliminar banderas booleanas y fixtures inseguros del perfil de producción.
3. **Identidad telefónica:** integrar adaptadores institucionales autenticados y recibos de destino firmados.
4. **Concurrencia real:** probar procesos separados, conexiones independientes, crash injection y fallos de almacenamiento.
5. **OTS real:** ejecutar `stamp`, conservar JSON y .ots originales, ejecutar `verify` en runner independiente y exigir bloque Bitcoin.
6. **OTS asíncrono:** probar desconexión del worker, calendarios y Bitcoin sin alterar el resultado de UTXO-01.
7. **Continuidad:** validar con institución el mecanismo de llamada nativo/fallback independiente.
8. **Multi-centro:** implementar después PostgreSQL con restricciones únicas, transacciones serializables, particiones y reconciliación.
9. **Revisión externa:** auditoría criptográfica, de código, telecom y operación por terceros independientes.

## 9. Dictamen

**Resultado de CI del candidato:** satisfactorio en los workflows y commits identificados.  
**Resultado de integración real OTS/Bitcoin:** pendiente de ejecución y evidencia.  
**Resultado de telecom real:** no demostrado.  
**Resultado de despliegue multi-centro:** no demostrado.  
**Estado comercial:** candidato de desarrollo; no certificado ni listo para operar un servicio 911 real.

La regla inalterable es que UTXO-01 sea el gate primario de autorización y consumo único, OTS-01 sea evidencia asíncrona no bloqueante, y ninguna falla de ERX interrumpa el servicio telefónico oficial de emergencias.

No existe una prueba finita que permita afirmar que el código es imposible de romper. La afirmación técnicamente defendible es que los invariantes definidos han pasado las pruebas identificadas, dentro de los límites de sus entornos y supuestos.

---

## 10. Índice de evidencias

1. UTXO-01 Primary Gate A: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46332709429
2. UTXO-01 Primary Gate B: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46332714546
3. Official Candidate Security Gate: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331686607
4. Executable Lab: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331767772
5. JTI Registry A: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331807777
6. JTI Registry B: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331813797
7. UTXO-01/OTS-01 adversarial gate: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46329866552
8. PR #58 and code diff: https://github.com/byLAEV/ERX-911-System-byLAEV/pull/58
9. Normative primary gate: https://github.com/byLAEV/ERX-911-System-byLAEV/blob/security/utxo01-primary-security-gate-002/docs/security/ERX-UTXO-01-PRIMARY-911-SECURITY-GATE-001.md
10. Real OTS workflow definition: https://github.com/byLAEV/ERX-911-System-byLAEV/blob/security/utxo01-primary-security-gate-002/.github/workflows/erx-real-ots-integration.yml
