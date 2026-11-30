# ERX-WF-UTXO-OTS-001
## Workflow integral de pruebas adversariales de llamadas 911 — escenario Satoshi Nakamoto

| Campo | Valor |
|---|---|
| ID | ERX-WF-UTXO-OTS-001 |
| Versión | 1.0.0 |
| Estado | TEST PLAN — PENDIENTE DE IMPLEMENTACIÓN Y EJECUCIÓN |
| Proyecto | ERX-911 System byLAEV |
| Escenario | CALL-SATOSHI-001, totalmente sintético |
| Relación | ERX-WP-PHASE-1-001; UTXO-01; OTS-01; ERX-PROT-001 |
| Entorno | Laboratorio aislado; nunca enrutar al 911 público |

## 1. Propósito y límites

Ampliar WF-UTXO-OTS-001 para intentar engañar al sistema durante todo el ciclo de una llamada sintética atribuida al actor de prueba Satoshi Nakamoto: origen, recepción, localización declarada, operador, autoridad, despacho, consumo UTXO, cierre, generación de registros, manifiestos y sellado/verificación OTS.

Satoshi Nakamoto es exclusivamente un nombre de escenario sintético. No se afirma que una persona real haya llamado ni se utilizan identidad, número telefónico, voz, ubicación o datos reales.

El WORKPLAN-PHASE-1 vigente define la Fase 1 como normativa: no autoriza todavía implementación de ERX Core, integración telefónica real, consenso distribuido ni operación multiinstitucional. También establece que OTS es asíncrono y no debe retrasar la atención ni el cierre de la llamada. Este documento amplía el plan de pruebas, pero no cambia el alcance aprobado ni afirma que las pruebas estén implementadas o ejecutadas.

El simulador SIP/RTP, si se incorpora en la fase autorizada, debe ser local, aislado y sin rutas externas. No interactuará con PSTN, troncales públicas, centros de despacho ni números de emergencia reales.

## 2. Escenario nominal de referencia

Actores sintéticos:
- Caller: SYNTHETIC-SATOSHI-NAKAMOTO.
- Call ID: CALL-SATOSHI-001.
- Centro: AUTHORITY-ALPHA.
- Operador: OPERATOR-001.
- Recurso: AGENT-001.
- Autoridades de laboratorio: AUTHORITY-BETA, AUTHORITY-GAMMA y AUTHORITY-DELTA.

Todos los números, claves, certificados, audio, ubicaciones y datos de contacto son ficticios y generados para el laboratorio.

Camino nominal:
1. Crear la llamada sintética y asignar CALL_ID, nonce y clave de correlación.
2. Registrar recepción en JSON-01 y la transición UTXO definida para esa etapa.
3. Validar autoridad, operador y contacto en JSON-02 y su transición correspondiente.
4. Simular desarrollo y cuelgue del caller; producir JSON-03 y el cierre definido por la especificación normativa.
5. Congelar los bytes exactos; calcular SHA-256; firmar con claves de prueba separadas.
6. Crear manifiesto con IDs, nombres lógicos, tamaños, hashes, versiones de esquema, orden y relaciones.
7. Enviar compromisos a OpenTimestamps de forma asíncrona y guardar cada archivo .ots junto al archivo exacto sellado.
8. Recuperar los archivos desde almacenamiento persistente y otro proceso; verificar hashes, firmas, esquema, relaciones y OTS.
9. Repetir verificación mientras OTS esté pendiente y después de poder actualizarse a una atestación Bitcoin.
10. Generar informe que separe integridad, estructura, firma, autorización, transición UTXO, estado OTS y estado Bitcoin.

El número y semántica exactos de UTXO/OTS por llamada deben seguir la especificación normativa aprobada. El escenario contempla JSON-01/02/03; no convierte por sí solo tres UTXO y tres OTS en requisito normativo.

## 3. Catálogo integral de ataques

Cada caso usa una semilla reproducible, conserva entradas/salidas y obtiene un resultado explícito. PASS significa que el control funcionó; DETECTED que el ataque fue detectado; BLOCKED que no logró alterar el estado; FAIL que el control falló; INDETERMINATE que no pudo verificarse. INDETERMINATE nunca equivale a aceptación.

### A. Identidad, origen y recepción

| ID | Ataque / condición | Resultado exigido |
|---|---|---|
| CALL-001 | Llamada nominal de Satoshi sintético | Una sesión lógica y cierre único |
| CALL-002 | Caller ID falsificado | Caller ID no se trata como identidad autenticada |
| CALL-003 | Suplantación del caller | No atribuir identidad real sin autenticación definida |
| CALL-004 | Reutilización de nonce/ID | Replay rechazado |
| CALL-005 | Dos inicios simultáneos de la misma llamada | Una sesión lógica |
| CALL-006 | Varias llamadas legítimas distintas | CALL_ID independientes |
| CALL-007 | Payload malformado o sobredimensionado | Rechazo controlado |
| CALL-008 | Campos obligatorios ausentes/tipos incorrectos | Validación de esquema falla cerradamente |
| CALL-009 | Reloj del dispositivo adelantado/atrasado | No confiar en reloj del caller como fuente autoritativa |
| CALL-010 | Ubicación falsa, ausente o contradictoria | Procedencia y nivel de confianza explícitos |
| CALL-011 | Coordenadas fuera de rango | Rechazo o ubicación desconocida |
| CALL-012 | Cambio de ubicación durante la llamada | Eventos separados con fuente y tiempo |
| CALL-013 | Reintento tras timeout | Idempotencia; no duplicar UTXO |
| CALL-014 | Abandono antes del contacto | Excepción explícita; no inventar contacto |

### B. Autoridad, operador y despacho

| ID | Ataque / condición | Resultado exigido |
|---|---|---|
| AUTH-001 | Operador no enrolado | No puede emitir transición autorizada |
| AUTH-002 | Certificado expirado/revocado | Rechazo y motivo registrado |
| AUTH-003 | Suplantación de operador | Firma/autenticación inválida rechazada |
| AUTH-004 | Operador de otra jurisdicción | No excede autoridad configurada |
| AUTH-005 | Cambio malicioso de jurisdicción | Cambio detectado, versionado y no retroactivo |
| AUTH-006 | Dos operadores aceptan la misma asignación | Una aceptación válida o conflicto explícito |
| AUTH-007 | Agente recibe asignaciones incompatibles | No produce dos estados ocupados válidos |
| AUTH-008 | Agente no disponible presentado como disponible | Rechazo según estado de disponibilidad |
| AUTH-009 | Mensaje de despacho repetido | Idempotencia |
| AUTH-010 | Despacho fuera de orden | Transición inválida rechazada |
| AUTH-011 | Transferencia a otro centro sin protocolo aprobado | No declarar transferencia global válida |
| AUTH-012 | Centro no responde | Estado timeout/unknown; no inferir aceptación |
| AUTH-013 | Operador abandona antes del cierre | Excepción; no fabricar cierre normal |
| AUTH-014 | Reabrir llamada cerrada | Rechazo; corrección complementaria separada |

### C. UTXO, doble gasto y concurrencia

| ID | Ataque / condición | Resultado exigido |
|---|---|---|
| UTXO-001 | Consumo nominal | Un input consumido y transición trazable |
| UTXO-002 | Dos consumos concurrentes del mismo UTXO | Como máximo uno confirmado |
| UTXO-003 | Repetir petición tras perder ACK | Idempotente; no segundo consumo |
| UTXO-004 | Reutilizar UTXO consumido | Rechazo |
| UTXO-005 | Consumir UTXO inexistente | Rechazo |
| UTXO-006 | Consumir UTXO de otra llamada | Rechazo por CALL_ID |
| UTXO-007 | Alterar STAGE_ID/OUTPUT_TYPE | Rechazo de transición no autorizada |
| UTXO-008 | Saltar etapa documental | Rechazo si la máquina normativa exige etapa previa |
| UTXO-009 | Crear dos sucesores para un input | Violación de unicidad detectada |
| UTXO-010 | Alterar PREVIOUS_UTXO_ID | Procedencia inválida |
| UTXO-011 | Reutilizar clave idempotente con payload distinto | Conflicto, no aceptación previa ciega |
| UTXO-012 | Dos procesos consumen simultáneamente | Atomicidad: un único resultado |
| UTXO-013 | Duplicar cierre | Un solo cierre canónico |
| UTXO-014 | Evento complementario después del cierre | No mutar documento sellado |
| UTXO-015 | Restaurar backup anterior al consumo | No revive; si no hay fuente autoritativa, bloquear y declarar no verificable |
| UTXO-016 | Restaurar backup posterior al consumo | Reconciliar sin duplicar |
| UTXO-017 | Dos backups divergentes | Conflicto detectado, sin elección silenciosa |
| UTXO-018 | Reproducir cola tras recuperación | Deduplicación y secuencia monotónica |

### D. Telecomunicaciones simuladas

| ID | Ataque / condición | Resultado exigido |
|---|---|---|
| TEL-001 | Llamada nominal local | Inicio, contacto, desarrollo y cierre coherentes |
| TEL-002 | Caller cuelga normalmente | Cierre una vez |
| TEL-003 | Operador cuelga primero | Causa diferenciada |
| TEL-004 | Corte durante establecimiento | Excepción sin doble sesión |
| TEL-005 | Corte durante desarrollo | Eventos parciales y cierre técnico diferenciados |
| TEL-006 | Pérdida de paquetes/latencia | No reordenar silenciosamente |
| TEL-007 | RTP duplicado/fuera de orden | Media no altera UTXO |
| TEL-008 | SIP INVITE retransmitido | No crear varias llamadas lógicas |
| TEL-009 | SIP BYE repetido | Cierre idempotente |
| TEL-010 | SIP BYE falsificado | No atribuir terminación sin validar sesión |
| TEL-011 | SIP CANCEL frente a BYE | Distinguir cancelación y llamada establecida |
| TEL-012 | Caller en silencio | No inventar conversación |
| TEL-013 | Audio mudo/unidireccional | Registrar condición técnica |
| TEL-014 | Reconexión tras caída | Reanudar o crear sesión según regla explícita |
| TEL-015 | Congestión/DoS del adaptador | Aislamiento y límites; no afectar servicios reales |
| TEL-016 | Cabeceras SIP falsificadas | Cabeceras no autenticadas no prueban identidad |

### E. LOG, JSON, manifiestos y cadena de custodia

| ID | Ataque / condición | Resultado exigido |
|---|---|---|
| LOG-001 | Recuperar LOG original y OTS | Hash coincide y prueba corresponde |
| LOG-002 | Cambiar un byte | Hash mismatch y rechazo |
| LOG-003 | Cambiar espacios/orden de claves tras sellar | Hash mismatch; no normalizar archivo sellado |
| LOG-004 | Truncar archivo | Hash mismatch o parseo inválido |
| LOG-005 | Añadir evento | Hash mismatch |
| LOG-006 | Eliminar evento intermedio | Hash mismatch y secuencia inválida |
| LOG-007 | Reordenar eventos | Hash mismatch y/o cadena inválida |
| LOG-008 | Duplicar EVENT_ID | Duplicado detectado |
| LOG-009 | Alterar timestamp/zona | Hash mismatch; conservar fuente de tiempo |
| LOG-010 | Cambiar CALL_ID/UTXO_ID | Vinculación inválida |
| LOG-011 | Sustituir JSON-03 por otra llamada | Rechazo por hash/manifiesto |
| LOG-012 | Sustituir OTS por el de otro JSON | Rechazo por digest |
| LOG-013 | Renombrar archivos para confundir asociación | Asociar por hash e ID, no solo nombre |
| LOG-014 | Modificar manifiesto sellado | Hash/firma falla |
| LOG-015 | Omitir documento del manifiesto | Integridad del conjunto falla |
| LOG-016 | Duplicar entrada de manifiesto | Rechazo por IDs duplicados |
| LOG-017 | Cambiar orden documental | Rechazo si orden está comprometido |
| LOG-018 | Tamaño declarado falso | Validación de manifiesto falla |
| LOG-019 | Path traversal/nombre malicioso | Escritura confinada al sandbox |
| LOG-020 | Enlace simbólico externo | No escribir fuera del directorio de caso |
| LOG-021 | Inyección de líneas/JSON en logs | Serialización segura; no ejecutar contenido |
| LOG-022 | Secretos/datos personales en LOG | Redacción; nunca publicar secretos |
| LOG-023 | Reescribir log del proceso tras cierre | Detectar diferencia con documento sellado |
| LOG-024 | Dos manifiestos incompatibles para CALL_ID | Conflicto explícito |

### F. OpenTimestamps

| ID | Ataque / condición | Resultado exigido |
|---|---|---|
| OTS-001 | Sellar JSON-01/02/03 | Cada OTS corresponde al archivo exacto |
| OTS-002 | Verificar inmediatamente prueba pendiente | Compromiso/hash comprobable por separado; Bitcoin PENDING |
| OTS-003 | Verificar tras atestación Bitcoin | Validar operaciones y atestación contra Bitcoin Core |
| OTS-004 | Archivo modificado + OTS original | Fallo por digest distinto |
| OTS-005 | Archivo correcto + OTS ajeno | Fallo |
| OTS-006 | OTS truncado/corrupto | Prueba inválida, no pending |
| OTS-007 | Calendario no disponible | Reintento asíncrono; llamada no bloqueada |
| OTS-008 | Un calendario falla | Conservar error y otras respuestas |
| OTS-009 | Calendarios contradictorios | Registrar cada respuesta y conflicto |
| OTS-010 | Repetir solicitud | No cambiar documento ni confundir pruebas |
| OTS-011 | Upgrade de OTS pendiente | Guardar versión anterior y nueva |
| OTS-012 | Sustituir OTS recibido | Detectar digest no correspondiente |
| OTS-013 | Bitcoin Core no disponible/no sincronizado | NO_VERIFIED/UNAVAILABLE; nunca Bitcoin VALID |
| OTS-014 | Hora local falsa | No usarla como atestación Bitcoin |
| OTS-015 | OTS válido sobre contenido falso | Integridad temporal válida; veracidad NO DEMOSTRADA |
| OTS-016 | Dos logs incompatibles con OTS válidos | Detectar conflicto UTXO/semántico fuera de OTS |
| OTS-017 | Reorganización del bloque | Revalidar y reportar anclaje provisional según política |
| OTS-018 | Verificación en otra máquina | Resultado reproducible con mismos archivos y versión documentada |

### G. Interrupción, almacenamiento y recuperación

| ID | Ataque / condición | Resultado exigido |
|---|---|---|
| REC-001 | Matar proceso antes del consumo | Estado anterior intacto |
| REC-002 | Matar durante transacción | Rollback completo o commit completo |
| REC-003 | Matar después del commit y antes del ACK | Reintento idempotente |
| REC-004 | Disco lleno al escribir JSON | No declarar sellado/integridad válida |
| REC-005 | Fallo entre JSON y OTS | LOG conservado; timestamp reintentable |
| REC-006 | Fallo al persistir OTS | No perder LOG ni fingir OTS recibido |
| REC-007 | Corrupción de almacenamiento | Hash mismatch y recuperación verificada |
| REC-008 | Restaurar backup antiguo | Reconciliar con checkpoint autoritativo |
| REC-009 | Backup manipulado | Rechazo por hash/firma/checkpoint |
| REC-010 | Pérdida de réplica | Recuperar otra copia y verificar bytes |
| REC-011 | Réplicas divergentes | Cuarentena/conflicto |
| REC-012 | Permisos excesivos | Detectar exposición y limitar acceso |
| REC-013 | Reloj del host retrocede | Secuencias y fuentes temporales separadas |
| REC-014 | Reinicio durante upgrade OTS | Preservar original y backup |
| REC-015 | Repetir recuperación | Resultado estable e idempotente |

### H. Autoridades y particiones

Son experimentos de investigación. La Fase 1 no habilita transferencias multi-centro ni consenso distribuido.

| ID | Ataque / condición | Resultado exigido |
|---|---|---|
| DIST-001 | Tres autoridades con bases independientes | Detectar divergencias |
| DIST-002 | Partición A frente a B+C | No aceptar doble consumo global |
| DIST-003 | Partición A+B frente a C | Resultado sujeto a protocolo explícito |
| DIST-004 | Dos autoridades consumen offline el mismo UTXO | Exponer doble gasto al reconectar |
| DIST-005 | A restaura backup y vuelve | No resucitar consumidos |
| DIST-006 | Mensajes duplicados/reordenados | Deduplicar y verificar secuencia |
| DIST-007 | Autoridad maliciosa firma evento falso | Firma no sustituye autorización ni verdad |
| DIST-008 | Autoridad presenta historias incompatibles | Detectar equivocation |
| DIST-009 | Autoridad altera reloj | No confiar en su reloj como prueba global |
| DIST-010 | Cuatro autoridades, una bizantina | Evaluar BFT bajo supuestos explícitos |
| DIST-011 | Dos autoridades caídas | Seguridad preservada; disponibilidad puede detenerse |
| DIST-012 | Reconciliación tras partición | Estado único aceptado o conflicto en cuarentena |
| DIST-013 | Autoridad clonada desde snapshot | Detectar identidad duplicada/rollback si hay control |
| DIST-014 | Calendario OTS malicioso | OTS no confiere autoridad sobre UTXO |
| DIST-015 | Administrador cambia política durante llamada | Versionado, autorización y auditoría |

## 4. Interpretación de resultados

El verificador debe producir campos independientes, no un único booleano:
- file_hash_match: bytes del archivo coinciden con digest OTS.
- schema_valid: conformidad estructural.
- manifest_valid: integridad y completitud del conjunto.
- signature_valid: firma válida bajo clave y política identificadas.
- authority_valid: actor autorizado para la transición.
- utxo_transition_valid: transición válida y no duplicada según estado autoritativo.
- ots_proof_status: INVALID / PENDING / BITCOIN_ATTESTED / UNVERIFIED.
- bitcoin_chain_verified: true solo si se valida la atestación contra Bitcoin conforme a política.
- content_truth: NOT_ESTABLISHED por OTS; requiere controles adicionales.

Una prueba OTS pendiente no significa archivo alterado. Hash coincidente no demuestra autoría. Firma válida no demuestra que la llamada ocurrió. OTS válido no demuestra unicidad UTXO. Consumo local no demuestra unicidad global entre centros aislados.

## 5. Evidencia obligatoria por ejecución

Estructura lógica:

    artifacts/
      WF-UTXO-OTS-001/
        CALL-SATOSHI-001/
          input/ scenario.json, simulator-config.json, seed.txt
          records/ CALL-001-JSON-01.json, CALL-001-JSON-02.json, CALL-001-JSON-03.json
          manifests/ manifest.json, manifest.sha256, manifest.sig
          timestamps/ JSON-01.json.ots, JSON-02.json.ots, JSON-03.json.ots, manifest.json.ots
          utxo/ transitions.jsonl, state-before.json, state-after.json
          adversarial/ attack-catalog.json, mutations/, replay/, rollback/, partition/
          verification/ hashes.json, ots-info.txt, ots-verify-pending.txt, ots-verify-final.txt, signatures.json
          logs/ simulator.log, application.log, database.log, verifier.log
          reports/ test-results.json, summary.md, environment.json, evidence-index.json

Cada ejecución conserva:
1. Commit SHA del código probado y versión del workflow.
2. Dependencias/runtime/verificador.
3. Semilla y configuración exactas.
4. Inicio/fin UTC y fuente del reloj.
5. SHA-256 de cada artefacto, incluidos logs y .ots.
6. stdout/stderr y código de salida de cada comando.
7. Resultado por ID de prueba.
8. Estado antes/después y referencias CALL_ID, UTXO_ID, EVENT_ID y hashes.
9. Cada actualización de OTS pendiente, preservando la versión anterior.
10. Informe agregado firmado por identidad de CI/ejecutor, sin confundirla con autoridad institucional.

## 6. Política de conservación en el repositorio

Versionar permanentemente:
- Workflow y catálogo de pruebas.
- Fixtures sintéticos y scripts.
- Logs sintéticos no sensibles.
- JSON de ejemplo y manifiestos.
- Archivos .ots realmente generados para esos fixtures.
- Hashes, reportes, versiones y commit SHA.
- Reproducciones mínimas de cada fallo.

No subir a repositorio público números reales, grabaciones, transcripciones, coordenadas precisas, datos personales, credenciales, claves privadas, tokens ni logs operativos de emergencias. Los datos institucionales autorizados deben permanecer en almacenamiento restringido; publicar solo paquete sanitizado. Nunca inventar OTS ni reportes: incorporar evidencia solo después de generarla y verificarla.

Los artefactos CI pueden conservarse como GitHub Actions artifacts por ejecución. Fixtures y reportes sintéticos seleccionados pueden versionarse en Git. Mantener índice con retención, hash y ubicación.

## 7. Automatización propuesta

Cuando la fase de implementación esté autorizada:
1. Ejecutar pruebas deterministas unitarias/integración en cada pull request.
2. Ejecutar concurrencia, crash y recuperación en jobs aislados.
3. Ejecutar simulador SIP/RTP local sin egress público.
4. Generar JSON y manifiestos sintéticos.
5. Sellar con cliente OpenTimestamps real; sin conectividad, marcar OTS_NOT_SUBMITTED.
6. Verificar inmediatamente hash y prueba pendiente; guardar salida.
7. Programar upgrade/verificación de pruebas pendientes, preservando ambos estados.
8. Publicar artefactos CI con logs, JSON, OTS, hashes e informe.
9. Fallar el gate ante doble consumo aceptado, archivo alterado aceptado, actor no autorizado o estado indeterminado presentado como válido.

## 8. Criterios de aceptación

- Cero doble consumo aceptado dentro del modelo de fallos efectivamente probado.
- Cero restauraciones que reactiven UTXO sin detección y reconciliación.
- Cero alteraciones de LOG/JSON/manifiestos que pasen inadvertidas.
- Cero OTS ajenos aceptados como prueba del archivo.
- Diferenciación inequívoca entre PENDING y BITCOIN_ATTESTED.
- OTS nunca bloquea la atención ni el cierre.
- Todos los ataques dejan evidencia reproducible y resultado explícito.
- Artefactos publicados sintéticos, verificables y sin secretos/datos personales.
- Fallos y resultados negativos se conservan.

No afirmar resistencia a ataques no ejecutados. Informar pruebas ejecutadas, fallidas, bloqueadas, indeterminadas y pendientes, además de limitaciones.

## 9. Decisiones pendientes para LAEV

1. Confirmar número exacto de UTXO/OTS por llamada y relación con JSON-01/02/03.
2. Definir esquema canónico y serialización antes de sellar JSON.
3. Definir quién firma cada documento y enrolamiento/rotación/revocación de claves.
4. Definir fuente autoritativa de recuperación que impide resucitar UTXO.
5. Definir si pruebas multi-autoridad son investigación o futura extensión; no presumir consenso distribuido.
6. Definir privacidad y retención de audio, transcripciones, ubicación y metadatos.
7. Definir política de anclaje, actualización, verificación Bitcoin y reorganizaciones.
8. Definir tratamiento de calendarios OTS caídos, maliciosos o contradictorios.

## 10. Referencias técnicas

- OpenTimestamps client: https://github.com/opentimestamps/opentimestamps-client
- OpenTimestamps: https://opentimestamps.org/
- La verificación necesita el archivo original y su .ots. Una prueba pendiente de calendario todavía no es una atestación Bitcoin confirmada.
- OTS acredita el compromiso del contenido; no demuestra identidad del caller, veracidad del relato, autoridad de la transición ni unicidad UTXO.

## 11. Estado

DOCUMENTO DE PLAN CREADO — PRUEBAS NO EJECUTADAS.

Este workflow amplía la cobertura adversarial del escenario sintético Satoshi Nakamoto. La ejecución requiere completar especificaciones normativas, autorizar la fase de implementación y construir simulador y automatización.
