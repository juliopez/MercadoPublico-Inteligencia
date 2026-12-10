## Actualización posterior 10/12/2026 — prevención consolidación mensual

Correcciones 7c94a9e, 843467b y ab5e8df publicadas e instaladas en Ubuntu (HEAD y origin/main confirmados por operador). Validación integral pendiente: laboratorio sin Git, sin evidencia reproducible de prueba concurrente exitosa. Pendientes OAuth, Pages y cierre administrativo. No repetir carga. Véase [incidente y actualización preventiva](INCIDENTE_CONSOLIDACION_MENSUAL_2026-12-10.md#actualización-posterior--corrección-preventiva-e-instalación-10122026). Esta actualización prevalece sobre estados anteriores.

## Actualización 10/12/2026 — consolidación mensual

[Incidente, evidencia y recuperación](INCIDENTE_CONSOLIDACION_MENSUAL_2026-12-10.md). Carga oficial noviembre verificada; divergencia Git bloqueó publicación 16:00. Histórico recuperado ddb23d5bae; Ubuntu sincronizado y publicación diaria recuperada 3f6eb1a731. Pendientes: verificación directa Pages, cierre administrativo, corrección preventiva y pruebas integrales. No repetir carga ni ETL. Primer rechazo de push sin log exacto; no certificar causa inmediata ni prevención implementada.

# Actualización 08/12/2026 — disparador nocturno Ubuntu

Disparo recuperado 22:44:58 tras hibernación, fallo conexión GitHub; solicitud manual aceptada 22:57:18. Corrección autorizada eb7dfc3, 7367a8d, pruebas 567e7fa (15/15 laboratorio). Cinco intentos GET, 30 s, timeout servicio 480 s; no repetir POST ambiguo. Pendiente instalación local y validación natural. [Incidente y reversión](../INSTALACION_DISPARADOR_API_GITHUB_UBUNTU.md#incidente-08122026--recuperación-tras-hibernación). No repetir jornada de hoy.

# Actualización 03/12/2026 — Compra Ágil nocturna

[Incidente #85 y corrección autorizada](INCIDENTE_API_NOCTURNA_2026-12-03.md). Commit 2b9ba07, control de pausa previo al lote; pruebas aisladas superadas, recuperación integral pendiente. Iniciar ejecución nueva desde main, no reintentar definición antigua.


## 03/12/2026 — Pages: mitigación de desfase de derivados

[Informe integral, evidencia, cambio, riesgos, auditoría y reversión](INCIDENTE_PAGES_2026-12-03.md). Commit productivo 92c7900: selección de snapshot consistente, seis intentos y controles adicionales de conteos. No se cambiaron disparadores ni generador de derivados. Run #628 (47209318015) pendiente de revisión por instrucción del operador; no declarar recuperación ni prevención validada. No repetir ETL ni modificar MER.

## 03/12/2026 — desfase de derivados durante licitaciones 16:15

Pages #627 run 47207813871, evento workflow_run, falló 18:34 Chile: analítica diciembre 3174 frente a catálogo 3574. Lotes licitaciones 1–4 publicados 16:50, 17:24, 17:58, 18:32; derivados intercalados 17:27. No atribuir a Compra Ágil ni afirmar pérdida de datos. El conector no identifica el workflow padre exacto. Corrección autorizada 92c7900 exclusivamente preview-frontend-v2.yml: hasta seis snapshots de main con espera 30 s, validación de fragmentos y analítica existente más conteos de búsqueda/perfiles/analítica de cuatro entidades por período, construcción desde el snapshot validado sin nuevo checkout. Reset hard solo en runner efímero. Se conservan disparadores, guardas y reintentos de artefacto; no se cambia captura, Sheets, cron ni rotación. Si no hay snapshot consistente se mantiene despliegue anterior y falla explícitamente. No garantiza recuperación si el generador no se ejecuta o falla. Run 47209318015 iniciado, resultado pendiente; comprobación exhaustiva por conector limitada por número de llamadas. Reversión: revertir 92c7900 previa autorización. No repetir ETL ni carga MER.

## Actualización 01/12/2026 — cruce nocturno

Corrección publicada: 5886511 selector puro, c9f4af6 motor Actions con bandera exclusiva nocturna, dd2a25a workflow con preflight y exportación del período fijo, 8bf2b4a pruebas unitarias añadidas (ejecución aún no acreditada). Se admite período objetivo operativo o histórico pendiente de conciliación con operativo siguiente; se conserva fecha objetivo tras medianoche. Exportación usa excepción acotada al período validado. Sin cambios de horarios, lotes, ETL Ubuntu ni conciliación oficial. Auditoría automática programada 04/01/2027 alrededor de 11:00 Chile. Pendiente comprobar pruebas y ejecución natural; no certificar éxito integral antes de evidencia. Reversión de cambios nocturnos en orden inverso si se detecta regresión, sin revertir datos.

## Actualización 01/12/2026 10:29 Chile

Evidencia terminal del propietario: calendario 2027 sincronizado en Ubuntu (9555d9454); timer respaldado e instalado, daemon-reload y restart exitosos. Loaded enabled, Active active (waiting), OnCalendar lunes a viernes 08:00 y 19:00, Persistent=true. Próximo disparo 01/12 19:00. OAuth propietario probado previamente. Quedan cerradas las tareas de instalación y sincronización del calendario; pendiente auditar rotación real diciembre/enero y tratamiento del cruce nocturno. No se acredita todavía ejecución integral desatendida. Esta actualización prevalece sobre pendientes anteriores de instalación. No se requieren más comandos del propietario en esta etapa.

# Actualización 01/12/2026 — recuperación publicada y verificada

**Ante un fallo de cambio de mes, comenzar por [RUNBOOK_RECUPERACION_CAMBIO_MES.md](RUNBOOK_RECUPERACION_CAMBIO_MES.md).** Recuperación diciembre confirmada 10:20 en frontend: noviembre 34.116 procesos, diciembre cero, total 453.646. Exportación 647dc1967, derivados fa255c6ec. OAuth propietario configurado y probado; no repetir configuración mensual. Jornada nocturna incompleta, sin cotejo individual de códigos. Pendientes preventivos: calendario 2027, instalación timer y cruce nocturno. No repetir recuperación. Esta actualización prevalece sobre pendientes históricos de recuperación de diciembre.

# Estado consolidado al 01/12/2026

## 01/12/2026 — rotación mensual recuperada, prevención pendiente

[Incidente, recuperación, commits y plan de cierre](INCIDENTE_ROTACION_2026-12-01.md). Fallo 403 de cuota de cuenta de servicio el 30/11 19:00; conciliación 09:00 bloqueada. Recuperación confirmada 01/12 09:20:33: noviembre histórico y diciembre único operativo. Se publicaron seis cambios de código/configuración; instalación, OAuth, calendario 2027, idempotencia y pruebas pendientes. No repetir recuperación ni declarar automatización validada.

## 29/11/2026 — recuperación fin de semana a las 16:00

Auditoría sábado: run 46220099818 inició domingo 00:22 por retraso del scheduler; seleccionó 02/11, cuatro lotes de 400 sin errores registrados, jornada incompleta, checkpoint conservado (límite anterior 14.400 s comprobado entre lotes). Catálogo 05:24: 31.222 procesos, 158.363 OC, 9.133 ofertas, 1.204 resultados; Pages 46242496889 verificó a las 05:28 en primer intento tras espera 30 s. Segundo disparo sábado omitido por selector. No certificar recuperación de Pages mediante reintentos sin incidente real.

Cambio autorizado: selector d1918671 y workflows domingo fd1c49a4, sábado 25652713; ambos 16:00 America/Santiago (19:00 UTC verano, 20:00 UTC invierno, selector valida offset y tolera retrasos). Desde domingo 29/11. Presupuesto nominal 18.000 s desde primer paso del job, timeout 360 min (runner hospedado); reserva nominal de una hora para publicar. Antes de cada lote calcular capacidad hasta 400 según tiempo restante, estimación 12 s/detalle +120 s de sobrecarga, detener si no cabe un detalle. Es estimación, no límite duro de consultas; latencia API, listados, cuotas y Sheets pueden superar presupuesto. El script ya admite 1–400 y conserva cursor de página incompleta. Se mantienen 10 s de intervalo, máximo 12 lotes, checkpoint y grupo de concurrencia. No se garantiza más de 1.600 registros por ejecución; objetivo es aprovechar presupuesto sin iniciar lote completo que no cabe. No se modifican procesos de lunes a viernes. Pendiente ejecución natural domingo: comprobar horario efectivo, lote adaptable, checkpoint y publicación. GitHub puede retrasar schedule; no se disparó manualmente.


## 27/11/2026 — recurrencia de disponibilidad transitoria del artefacto Pages

Run 46082016750/job 140783378577: carga exitosa 20:24:51.836, artefacto 15237394082 (320999505 bytes), API Actions disponible 20:24:52.275, deploy-pages encontró cero artefactos 20:24:52.632. Consulta posterior confirma artefacto existente y no expirado. La mitigación a06fbfde por consulta REST sola fue insuficiente; hipótesis de propagación inconsistente entre APIs, no causa interna confirmada. Run previo 46081915368 del mismo SHA e7271d7e1 verificó despliegue y catálogo público; noviembre 29.622 procesos y 158.363 OC según catálogo Git. No repetir ETL ni carga MER.

Corrección autorizada 68d102bb exclusivamente en .github/workflows/preview-frontend-v2.yml: conserva verificación REST previa, espera adicional 30 s, hasta tres invocaciones deploy-pages sobre mismo artefacto (esperas 30/60 s tras fallos); dos primeras toleran error solo para permitir reintento; tercera falla explícitamente si no logra desplegar, guardia de éxito y comprobación pública sin caché intactas. URL de entorno admite salida de cualquiera de tres intentos; timeout job 20→30 min. Sin cambios en horarios, grupos de concurrencia, ETL, datos o Sheets. Push activa workflow. Pendiente validar ejecución corregida y recuperación real ante nuevo fallo transitorio; no se garantiza recuperación frente a fallos persistentes. Reversión: revertir 68d102bb previa autorización.


## 26/11/2026 — colisión de publicación vespertina

ETL 16:00 terminó ORQUESTADOR OK 16:27:16, exportación 36ff8cdab: noviembre 27.917 procesos, 150.166 OC, 467 ofertas, 43 resultados. Run 45883764460/job 140129262208 validó derivados pero push rechazado 16:28:20 (main esperado b358e9386, real 090c6dfb), tras publicaciones concurrentes de participación y analítica. Pages run 45883873342 exitoso, pero búsqueda/perfiles del repositorio quedaron con 27.913 procesos y 118.574 OC; diferencias 4 y 31.592. API 16:15 run 45882218904 en curso al auditar. Supervisor matinal corregido run 45820050042 success.

Corrección autorizada ce718522: exclusivamente .github/workflows/publicacion-v2-post-etl.yml. Hasta cinco intentos de push; cada intento obtiene main remoto, regenera y valida derivados, preserva períodos autorizados acumulados, sin rebase de derivados obsoletos ni force push. Esperas 10/20/30/40 s; agotamiento explícito; errores de validación mantienen bloqueo. Reset hard únicamente en checkout efímero del runner. Push de workflow dispara recuperación de índices sin repetir ETL ni escribir Sheets. Se conserva horario y grupo de concurrencia. Pendiente confirmar ejecución corregida y coherencia catálogo/búsqueda/perfiles/Pages; no se garantiza ausencia de colisiones futuras ni recuperación ante fallos persistentes. Reversión: revertir ce718522 previa autorización.


## 26/11/2026 — validación autónoma 09:00 y corrección del supervisor

Ubuntu: CONCILIACION_PUBLICADA 09:09:42, commit 64e939f8b. Publicador corregido ayer: run 45817071270 success, derivados e13ab616 09:12:32, períodos julio–noviembre; Pages run 45817690689 success. Catálogo noviembre 27.913 procesos. Se valida operación autónoma de la corrección b25ee1246. Supervisor separado run 45817542363/job 139901053600 falló 09:13:37 por guardia de período histórico, y su código también exigía exportación posterior a 16:00 fuera de contexto. Corrección autorizada c6567efb exclusivamente en verificar-publicacion-diaria-v2.yml: reconoce origen conciliación por metadatos Git (no autenticación criptográfica), revisa períodos afectados y operativo, analítica, fragmentos, búsqueda y perfiles de cuatro entidades; conserva bloqueo de históricos no reconocidos y control de frescura vespertino para schedule (y manual desde 18h). El control horario por sí solo no distingue una exportación API de una exportación ETL. No modifica cron, publicador, MER ni datos. Push propio activa verificación. Pendiente acreditar resultado del nuevo supervisor y control programado de tarde; no repetir conciliación. Reversión: revertir c6567efb previa autorización.


## Incidente 25/11/2026 — ETL 16:00, timeout TLS

Journal local aportado: cron inició 16:00:01 y cerró 16:03:05; despacho 16:15 inició 16:15:01 y cerró 16:15:05 (no acredita finalización remota). Logs arranque/orquestador 160001: descarga licitaciones iniciada, descarga OC falló en handshake TLS tras timeout 180 s, URLError, CONTROL_SINCRONIZACION FALLIDA, etapa principal exit 1, orquestador exit 10. Ambas fuentes se preparan antes de escrituras MER: no se alcanzaron carga, conciliación ni publicación. No se acreditó relación causal con túnel MCP.

Corrección autorizada `98d7e2e7`: únicamente descargar() de scripts/etl_zip_dos_fuentes.py; tres intentos por ZIP, pausas 30/60 s para errores transitorios de red/TLS y HTTP 408/429/500/502/503/504; timeout por operación de red 180 s intacto, limpieza .part, validación CSV/CRC y reemplazo atómico. No reintenta certificados inválidos ni errores de integridad. Guardas ETL intactas. Cambio en main, pendiente sincronización local y prueba de ejecución autónoma. No relanzar hoy sin autorización, especialmente mientras corre AUX-1615. Reversión: revertir commit de código en caso de regresión, previa autorización.


## Actualización vigente — 25/11/2026, recuperación de la conciliación 09:00

Incidente #91: publicador rechazó el último período exportado (octubre histórico). Corrección autorizada `b25ee1246` en publicacion-v2-post-etl.yml; reconoce conciliación y regenera derivados de períodos afectados, manteniendo guardas para otros orígenes. Commit de recuperación `2a3f7b4ae` a las 09:33:06 acredita publicación de derivados junio–noviembre. Captura del operador confirma frontend con 26.838 procesos de noviembre y fecha de publicación 25/11 09:12; coincide con catálogo, analítica y dimensión de Sheets menos encabezado. Incidente recuperado; siguiente conciliación natural debe acreditar funcionamiento sin intervención. No repetir conciliación ni reparación. La comparación de snapshots nocturno `bce75616b` y matinal `844dd7b7f` muestra noviembre 27.232 → 26.838 (-394), históricos +134 (junio +2, julio +2, agosto +5, septiembre +21, octubre +104), total -260. El conciliador conserva PK históricas existentes y retira del operativo solo tras verificar presencia en destino; los 260 son compatibles con deduplicación, no confirmados individualmente. No afirmar pérdida ni ausencia de pérdida sin cotejo por PK o evidencia local. Referencia: [runbook 09:00](CONCILIACION_CRONOLOGICA_0900.md). La mitigación de artefacto Pages del 24/11 (`a06fbfde`) es independiente; sin log de espera/reintentos no certificar su eficacia frente a nueva demora. P2/P4 de auditoría cerrados; P1 favorable con limitaciones locales y P3 nocturno/fin de semana en seguimiento. No confundir códigos de auditoría con IDs de inventario.


## Actualización 25/11 — conciliación 09:00

[Diagnóstico y corrección del bloqueo multimes](CONCILIACION_CRONOLOGICA_0900.md#incidente-25112026--bloqueo-de-derivados-tras-conciliación-multimes): workflow #91 falló al rechazar octubre histórico; MER y exportación ya estaban actualizados. Corrección `b25ee1246` en main, sin repetir conciliación. Derivados y Pages confirmados posteriormente; noviembre 26.838 procesos según instantánea 09:12. No confundir con el incidente de artefacto del 24/11.


## Actualización vigente — 24/11/2026

[Incidente Pages, evidencia y corrección preventiva](AUDITORIA_GITHUB_ACTIONS_2026-11-23.md#actualización-24112026--incidente-pages-y-mitigación-preventiva-p3-de-auditoría): Compra Ágil nocturna del 23/11 publicó cuatro lotes (1.600 registros adicionales) en MER y GitHub, pero falló el despliegue por ausencia momentánea del artefacto recién cargado. Mitigación en `a06fbfde`: comprobar disponibilidad del artefacto antes del despliegue (12 intentos, intervalo 10 s). Frontend recuperado según captura del operador: 25.002 procesos en noviembre, fecha 24/11 03:15; coincide con el total de Sheets. **Incidente recuperado, prevención pendiente de validación autónoma; P3 de auditoría sigue en seguimiento**, incluida recuperación de fin de semana. P1 favorable con limitaciones de evidencia local; P2/P4 cerrados. Esta actualización prevalece sobre estados anteriores de auditoría, no cambia los identificadores de procesos históricos. Sin nuevas modificaciones productivas.


**Comenzar por [MEMORIA_OPERATIVA_CONSOLIDADA_2026-11-23.md](MEMORIA_OPERATIVA_CONSOLIDADA_2026-11-23.md).** Recoge arquitectura, decisiones, cron confirmado a las 16:00 L–V, 74 YAML inventariados, todos los workflows devueltos por API en estado `active`, problemas P1/P3 pendientes de ejecución natural y P2/P4 cerrados. **Las entradas históricas de este README que indiquen cron horario, P4 abierto o ausencia de validación de licitaciones 16:15 están superadas por esa memoria y las auditorías del 23/11.** No modificar producción sin autorización.

## Auditoría Ubuntu — 23/11/2026

[Inventario de seis automatizaciones y resultados verificados](AUDITORIA_UBUNTU_2026-11-23.md). Incluye tres tareas cron, tres timers systemd, enlaces con workflows GitHub, incidencias de publicación del ETL 16:00 (16, 19 y 20/11), y comprobaciones pendientes. **Auditoría de resultados parcial: no confundir dispatch o workflow success con carga y publicación completa.** No se modificaron procesos.

## Inventario y auditoría GitHub Actions — 23/11/2026

Documento de referencia: [AUDITORIA_GITHUB_ACTIONS_2026-11-23.md](AUDITORIA_GITHUB_ACTIONS_2026-11-23.md). Incluye 28 workflows identificados documentalmente, YAML examinados, ejecuciones verificadas, correcciones, limitaciones de cobertura y pendientes. **Estado: auditoría parcial; no declarar inventario exhaustivo ni ejecución de las 10:15 verificada.** Siguiente etapa: auditoría separada de cron y systemd instalados en Ubuntu, y luego inventario consolidado.

## Auditoría 23/11/2026 — continuidad del recuperador y conciliación matinal

**Evidencia GitHub Actions:** ejecución dominical `45105256358` (inicio 23/11 00:19 Chile) procesó el 01/11: 64 consultas, 64 procesos, 419 ofertas, 43 resultados, 0 errores finales; hubo un HTTP 429 con reintento. La jornada 01/11 quedó `completa=true`. Al avanzar al 02/11, el control de enfriamiento accedió directamente a `jornadas_actions['2026-11-02']` antes de que existiera el checkpoint y lanzó `KeyError`. Por la estructura `if` del workflow, el error no impidió el paso de exportación ni Pages, pero interrumpió la continuidad de jornadas. La exportación de esa ejecución verificó 22.781 procesos, 117.618 OC, 465 ofertas y 43 resultados; Pages informó `PAGES_VERIFICADO`.

**Corrección aplicada en main:** workflows sábado commit `132babdafde83cf81f38f2b00867ff7e8adb52d6` y domingo `84da57fcd3ca69be2852cc7b40d7f79d6b58dd25`. El control de `pausa_hasta` usa ahora `.get('jornadas_actions', {}).get(fecha, {})`, por lo que una jornada todavía sin checkpoint se trata como no pausada y el motor puede crearla en su primer lote. Sin cambios en los procesos diarios, ni en los mecanismos de API o escritura MER. **Validación de una ejecución posterior pendiente**.

**Diferencia de catálogo:** en la ejecución dominical Pages verificó 22.781 procesos, 117.618 OC, 465 ofertas y 43 resultados. La consulta posterior a `frontend-v2/data/catalogo-publico.json` en `main` indicó publicación `2026-11-23T12:11:48Z`, con 22.354 procesos, 103.092 OC, 465 ofertas y 43 resultados. Son dos instantáneas de momentos diferentes; **no atribuir automáticamente la diferencia a pérdida de datos**. Investigar las transferencias de conciliación 09:00 y comparar MER operativo e históricos con los índices de Pages antes de proponer restauraciones. La ejecución local de conciliación 09:00 del 23/11 aún no está auditada con su log.

## Incidente recuperación Compra Ágil fin de semana — 21–22/11/2026 (corrección 22/11)

**Evidencia:** ejecuciones de sábado `44977382632` (21/11 23:43 Chile) y `44983026915` (22/11 00:59 Chile) terminaron `success`, pero el selector devolvió `OBJETIVO SIN_AUTORIZACION_O_PENDIENTES` y todos los pasos de recuperación, checkpoints, exportación y Pages quedaron `skipped`. **No se recuperaron registros en estas dos ejecuciones**. El motivo acreditado es que GitHub retrasó los cron y el selector exigía `chile.weekday()` y `chile.hour == 20` al iniciar el runner.

**Corrección aplicada directamente a `main` (22/11):** `scripts/seleccionar_recuperacion_fin_semana.py` (commit `e4cf384978330c0c7928df8dda3c06340d8ebdc7`) y workflows `.github/workflows/compra-agil-recuperacion-sabado.yml` (`0cd5e312617f55a8f4fb6f8b8b053c7e63f3ba6a`) y `domingo.yml` (`b6ecdb2a19019e5e4491e7a48b423df851e27ff2`). Se pasa `github.event.schedule` mediante `MER_RECOVERY_SCHEDULE_CRON`, se identifica el horario UTC de verano/invierno y se toleran retrasos de hasta 36 horas, incluidos cruces de medianoche. Se conserva el filtro de mes operativo y de jornadas incompletas, checkpoints, reintentos y publicación existente. **No se modificaron cron ni workflows de lunes a viernes.**

**Limitaciones y auditoría pendiente:** los workflows tienen `timeout-minutes: 540` y el bucle de lotes reserva tiempo para exportación; no existe ejecución indefinida. La corrección está publicada, **pero no se ha verificado aún una recuperación efectiva tras el cambio**. Auditar el workflow de domingo por separado y, en la siguiente ejecución habilitada, comprobar `steps.ventana.outputs.ok`, lotes procesados, errores 429/5xx, checkpoint, escritura MER, catálogo y `PAGES_VERIFICADO`. Un resultado `success` con etapas `skipped` **no equivale a recuperación exitosa**. El doble cron UTC por estación puede producir un disparo alternativo que debe quedar omitido; no debe duplicar procesamiento.

## Validación del asistente Gemini — 14/11/2026

[Informe de las cinco pruebas funcionales, incidencia JSON_INVALIDO y límites de validación](VALIDACION_ASISTENTE_GEMINI_2026-11-14.md). Resultado: 5/5 consultas respondidas en frontend después de PR #19; valores aún sin auditoría independiente contra JSON de origen. No se modificaron procesos productivos de datos.

## Cierre operativo 12/11/2026 — disparos Ubuntu y ejecución GitHub

**Configuración confirmada por salida de terminal del usuario:** el instalador `scripts/instalar_cron_licitaciones_1615.sh` informó `CRON_INSTALADO` y mostró la entrada `15 16 * * 1-5` invocando `scripts/ubuntu_dispatch_licitaciones_1615.sh`. El cron anterior de recuperación local 16:15 fue sustituido por el disparador remoto. GitHub Actions contiene `.github/workflows/licitaciones-api-1615-actions.yml` en `main` y usa únicamente `workflow_dispatch`, sin horario `schedule` de GitHub. PR #13 fusionado. **No hay todavía evidencia de ejecución remota exitosa ni de publicación final en Pages para el nuevo proceso**.

**Los cuatro procesos dependen de que Ubuntu esté encendido al momento del disparo**, en horario de Chile y de lunes a viernes:

| Hora | Proceso | Dónde se ejecuta |
| --- | --- | --- |
| 09:00 | P7 conciliación cronológica MER | Ubuntu, proceso completo |
| 16:00 | P1 ETL ZIP licitaciones y OC | Ubuntu, proceso completo |
| 16:15 | AUX licitaciones API | Ubuntu dispara GitHub Actions; ejecución remota |
| 22:05 | P2 Compra Ágil API | Ubuntu dispara GitHub Actions; ejecución remota |

Una vez aceptado el disparo de las 16:15 o 22:05, el procesamiento remoto no necesita que Ubuntu permanezca encendido. El disparo de las 22:05 requiere que el temporizador local esté activo; su estado efectivo no queda acreditado por la instalación del cron 16:15.

**Primera comprobación pendiente 13/11:** verificar que el disparo 16:15 aparezca en Actions, que termine correctamente, que MER se actualice, que los derivados se publiquen y que el frontend muestre los datos. Conservar registro de errores sin presumir éxito. El cron 16:00 y los demás procesos no fueron modificados por el instalador 16:15.

# Punto de recuperación operativa — Observatorio de Mercado Público

**Última revisión documental:** 2026-11-11 (Chile). **Repositorio:** `juliopez/MercadoPublico-Inteligencia`, rama principal `main`.

**Actualización 11/11/2026:** [Incidente P7 09:00, recuperación P1/AUX y excepción Compra Ágil nocturna](INCIDENTE_CONCILIACION_2026-11-11.md). AUX-1615 finalizó 22:37:38 con cero pendientes y publicación en GitHub; workflows posteriores exitosos. El workflow remoto Compra Ágil #26 quedó en ejecución (última captura 22:54). **Pendiente 12/11:** validar P7 09:00, comprobar resultado nocturno y **reactivar el temporizador de usuario** `mercadopublico-api-github-dispatch.timer` para las 22:05. No afirmar que esté reactivado. Esta actualización prevalece sobre las previsiones históricas de primera ejecución que figuran más abajo.

> **Empezar aquí al abrir un nuevo chat.** Esta carpeta es el índice de continuidad; no reemplaza el código, los logs Ubuntu, los resultados de GitHub Actions ni la documentación protegida. Las afirmaciones de ejecución requieren evidencia reciente.

## Incidente publicación V2 del 10/11/2026 — mitigación incorporada a main

Consultar [INCIDENTE_PUBLICACION_V2_2026-11-10.md](INCIDENTE_PUBLICACION_V2_2026-11-10.md). Carga MER 16:02 verificada; publicador bloqueado por cuota Sheets 429; recuperación GitHub commit `cad2006aa`, Pages #371 timeout y #372 success; frontend actualizado. El PR #10 fue fusionado en `main` (commit `676e9cf4425cea95462b5d493be579801dadf3ab`): reintentos de lectura Sheets ante 429. **La instalación en Ubuntu depende de ejecutar `git pull --ff-only origin main`; no hay confirmación de esa actualización local.** No declarar automatización desatendida hasta validar recuperación de fallas y publicación final.

## Desarrollos experimentales abiertos

- [PR #1 — escritor protegido de Ofertas/Resultados](https://github.com/juliopez/MercadoPublico-Inteligencia/pull/1): pruebas aisladas con copia MER, sin API ni escritura operativa; falta CI/ensayo y rollback ante fallo parcial.
- [PR #9 — Ruta B Compra Ágil con Tordo](https://github.com/juliopez/MercadoPublico-Inteligencia/pull/9): piloto de extracción y staging, sin cron ni MER productivo; falta validar frescura, cobertura y semántica.
- [Registro de iniciativas](INICIATIVAS_EN_DESARROLLO.md): alcance, estado y condiciones para decidir integración.

## Incidente P4 del 10/11/2026 — cierre octubre recuperado

**Leer primero:** [INCIDENTE_CIERRE_2026-10_2026-11-10.md](INCIDENTE_CIERRE_2026-10_2026-11-10.md). La publicación histórica y la recuperación supervisada de octubre quedaron verificadas; la puerta devolvió `COMPLETADO` / `NINGUNA`. El timer Ubuntu fue reprogramado localmente a **10:15 America/Santiago**; la captura confirma la programación, una ejecución correcta a las 10:06 y **el disparo automático de las 10:15:54 con resultado `COMPLETADO` / `NINGUNA`**. No confundir recuperación manual con validación integral de automatización futura. No repetir carga ni publicación de octubre.

## Lectura obligatoria y orden

1. [ESTADO_ACTUAL.md](ESTADO_ACTUAL.md): qué sabemos, qué está pendiente y qué no se debe afirmar.
2. [INVENTARIO_PROCESOS.md](INVENTARIO_PROCESOS.md): disparadores, archivos, dependencias, controles y runbooks.
3. [AUDITORIA_OPERATIVA.md](AUDITORIA_OPERATIVA.md): evidencia documentada y protocolo de auditoría.
4. [INCIDENCIAS_PENDIENTES.md](INCIDENCIAS_PENDIENTES.md): riesgos abiertos y criterios de cierre.
5. [HISTORIAL_CAMBIOS.md](HISTORIAL_CAMBIOS.md): decisiones, cambios relevantes y referencias.
6. [Política maestra de protección](../POLITICA_PROTECCION_CUATRO_PROCESOS.md): **prevalece ante cualquier resumen**.

## Nuevo proceso: conciliación cronológica matinal 09:00 (2026-11-09)

**Documento operativo:** [CONCILIACION_CRONOLOGICA_0900.md](CONCILIACION_CRONOLOGICA_0900.md). El usuario confirmó con captura de `crontab -l` la entrada `0 9 * * 1-5` y etiqueta `MER_CONCILIACION_0900` en Ubuntu. El cron está **instalado**, pero su primera ejecución está prevista para **martes 10/11/2026, 09:00 Chile** y **no ha sido validada**. Clasifica por fecha propia las hojas Procesos, OrdenesCompra, Ofertas y Resultados; deja Proveedores y VinculosCOT_OC sin traslado automático. Respalda, escribe en MER histórico, verifica, retira del operativo y exporta los períodos afectados. **Es distinto del proceso P4 de conciliación oficial del mes vencido**.

## Hito operativo: cron de licitaciones API 16:15 (2026-11-09)

**Evidencia:** salida de terminal Ubuntu aportada el 9 de noviembre de 2026: `git pull --ff-only origin main` completado hasta `e643fa688`; `bash scripts/instalar_cron_licitaciones_1615.sh` informó `CRON_INSTALADO`; `crontab -l | grep MER_LICITACIONES_API_1615` confirmó la entrada `15 16 * * 1-5`. Huso horario local validado por el instalador: `America/Santiago`.

**Estado:** código actualizado, cron **instalado y programado**; **sin evidencia todavía de ejecución productiva, carga MER ni publicación V2**. Primera ejecución prevista: **martes 10 de noviembre de 2026, 16:15 (Chile)**.

**Contrato aprobado:** consultar el listado API del **día de ejecución** y recuperar **todos** sus códigos, incluso cuando la publicación original corresponda a octubre u otro mes. Sin cuota diaria de 400. Procesar en lotes de 200 detalles, con pausa API, reintentos y checkpoint SQLite. Cargar registros nuevos en **Procesos del MER operativo vigente**, sin alterar los MER históricos y conservando fecha original. Respaldar/verificar la escritura y publicar V2 después de cada lote. La tarea es independiente de cron 16:00 y Compra Ágil nocturna.

**Archivos:** `scripts/ubuntu_recuperar_licitaciones_1615.sh`, `scripts/recuperar_licitaciones_api.py`, `scripts/cargar_licitaciones_api_mer.py`, `scripts/instalar_cron_licitaciones_1615.sh`, `deploy/cron/licitaciones-api-1615.example`.

**Primera auditoría (10/11):** contrastar listado y códigos únicos del día, detalles recuperados/fallidos, checkpoint, respaldo y lectura posterior MER, resultado de publicación, duración, locks y convivencia con otros procesos. Consultar `logs/licitaciones_api_1615.log` en Ubuntu. No confundir instalación exitosa con ejecución exitosa.

## Línea base API de licitaciones — 1 al 9 de noviembre de 2026

Consulta manual de solo lectura ejecutada en Ubuntu el **09/11/2026**, contra `/servicios/v1/publico/licitaciones.json?fecha=DDMMYYYY`. Las primeras consultas tuvieron errores HTTP 429 por falta de pausa; se repitieron únicamente los días 2, 6 y 7 con espera y reintentos. La tabla recoge **nueve respuestas exitosas** y el campo `Cantidad` de cada respuesta.

| Fecha | Cantidad API | Acumulado |
|---|---:|---:|
| 2026-11-01 | 6 | 6 |
| 2026-11-02 | 1.469 | 1.475 |
| 2026-11-03 | 1.149 | 2.624 |
| 2026-11-04 | 1.169 | 3.793 |
| 2026-11-05 | 1.295 | 5.088 |
| 2026-11-06 | 1.385 | 6.473 |
| 2026-11-07 | 29 | 6.502 |
| 2026-11-08 | 3 | 6.505 |
| 2026-11-09 | 1.697 | **8.202** |

**Interpretación:** 8.202 es la suma de cantidades diarias, **no un conteo de códigos únicos ni necesariamente de licitaciones publicadas en noviembre**. Una consulta anterior reportó 8.165 entradas y 8.124 códigos únicos; existe una diferencia de 37 entradas entre mediciones que requiere cotejo de listados/códigos, no suposición de equivalencia. Esta línea base sirve para contrastar la ejecución del cron del 10/11; no demuestra por sí sola carga al MER.


## Cierre operativo del 17/11/2026 — conciliación 09:00 y API nocturna 22:05

**P7, conciliación 09:00 (Ubuntu).** El cron de las 09:00 se inició pero se detuvo por `GIT_NO_LIMPIO` en el árbol de desarrollo (modificación rastreada del adaptador del asistente IA). PR [#22](https://github.com/juliopez/MercadoPublico-Inteligencia/pull/22) integrado: runtime Git aislado y locks compartidos. Se actualizó el cron en Ubuntu y se ejecutó recuperación manual con resultado `CONCILIACION_PUBLICADA 2026-11-17T10:21:43-03:00`. Se verificó árbol rastreado limpio tras respaldo del cambio en stash, actualización de `main` y conservación de archivos no rastreados. La próxima ejecución autónoma y la visibilidad en Pages se verifican por separado. Detalle: [CONCILIACION_CRONOLOGICA_0900.md](CONCILIACION_CRONOLOGICA_0900.md).

**P2, API Compra Ágil 22:05 (Ubuntu dispara; Actions ejecuta).** La jornada del lunes 16/11, [run 43992911275](https://github.com/juliopez/MercadoPublico-Inteligencia/actions/runs/43992911275), terminó `cancelled` alrededor de las 04:06 del 17/11, con cuatro lotes completos de 400 consultas (1.600), checkpoints enviados a `main`, y artifact de respaldo `api-dia-43992911275`. El quinto lote se interrumpió. Exportación/indexación y Pages se omitieron; **no confundir checkpoints con publicación visible**. No se demostró causa de cancelación. PR [#23](https://github.com/juliopez/MercadoPublico-Inteligencia/pull/23), fusionado a `main` (commit `181b52ece27bf0246677e4711804a5ef76acbdf1`): reservar tiempo para publicar, exportar MER confirmado también ante fallo de lotes y desplegar si exportación exitosa. Una cancelación global todavía puede impedir pasos posteriores. Próxima ejecución y publicación parcial **pendientes de validación**. Detalle: [INSTALACION_DISPARADOR_API_GITHUB_UBUNTU.md](../INSTALACION_DISPARADOR_API_GITHUB_UBUNTU.md).

**Alcance del cierre:** cambios de código fusionados y documentación actualizada; no se reejecutó la API ni se modificaron manualmente los datos MER para reparar la publicación nocturna. Las verificaciones futuras deben contrastar estado Actions, `control/ultimo_reporte_api_mer.json`, catálogo/fragmentos, despliegue Pages y datos efectivamente visibles.

## Cómo reanudar una auditoría

1. Leer estos documentos y la política maestra.
2. Inspeccionar el **estado real** de `main`, workflows, últimos runs, scripts, catálogo y artefactos públicos.
3. Solicitar o revisar evidencia de Ubuntu cuando no esté disponible desde GitHub (timers, `journalctl`, cron, logs, checkpoints). **No inferir el estado de Ubuntu a partir del código**.
4. Distinguir `documentado`, `implementado`, `instalado`, `ejecutado`, `validado` y `pendiente`.
5. Auditar en orden: cron 16:00 → disparador/API nocturna → rotación → conciliación → publicación → índices → frontend.
6. Proponer correcciones solo ante problemas verificados. **No modificar** ETL, API, timers, locks, workflows productivos ni contratos sin autorización expresa y análisis de impacto.
7. Al finalizar, actualizar estado, auditoría, incidencias e historial **solo con evidencia obtenida**, incluyendo fecha, commit y resultados.

## Prompt para una conversación nueva

> Continuemos la auditoría operativa del Observatorio de Mercado Público, repositorio `juliopez/MercadoPublico-Inteligencia`. Lee primero `docs/continuidad/README.md`, sus cinco documentos vinculados y `docs/POLITICA_PROTECCION_CUATRO_PROCESOS.md`. Contrasta el estado documentado con el código y las últimas ejecuciones de GitHub Actions; para Ubuntu, identifica qué evidencia local falta. Audita cron, API nocturna, rotación, conciliación, publicación e índices. No modifiques procesos protegidos sin mi aprobación expresa. Al cerrar, actualiza la documentación de continuidad.

## Documentación pública y técnica

- [README principal](../../README.md) · [Arquitectura](../ARQUITECTURA.md) · [Modelo de datos](../MODELO_DATOS.md).
- [Operación](../OPERACION.md) · [Automatización](../AUTOMATIZACION.md) · [Índice documental completo](../INDICE_DOCUMENTACION.md).
- [Mapa de workflows](../GITHUB_ACTIONS_MANTENIMIENTO.md).

**Nota de alcance:** esta carpeta está en un repositorio público. No incluir secretos, tokens, rutas locales sensibles, identificadores privados ni logs con datos personales.


## Actualización de evidencia Ubuntu — 10/11/2026, tarde

- `journalctl`: cron 16:00 inició a las 16:00:01; AUX-1615 inició 16:15:01 y cerró sesión 16:48:32 (Chile). El cierre de sesión no certifica por sí mismo éxito de cada etapa.
- `logs/licitaciones_api_1615.log`: 975 códigos únicos listados, 201 detalles guardados, 774 pendientes, 196 registros nuevos en MER, 0 modificados y 0 errores declarados; respaldo verificado y `CARGA_LICITACIONES_API_VERIFICADA`. El informe previo a la carga señalaba `escritura_mer:false` y `publicacion:false`, sin contradecir la carga posterior.
- La publicación automática de AUX-1615 terminó con `BLOQUEADO: cambios locales rastreados`. El `git status` posterior mostró únicamente archivos no rastreados; las comprobaciones de cambios rastreados y preparados dieron 0. **No se ha establecido la causa del estado distinto a las 16:48**; no atribuirlo a un defecto del script.
- A las 18:35:22 Chile el HEAD local fue `676e9cf` (PR #10, mitigación 429). La salida posterior de `git pull` durante la publicación manual avanzó hasta `d5b20cb37`; no confundir la mitigación 429 de P1/PUB-V2 con la causa del bloqueo de AUX-1615.
- Ejecución manual `bash scripts/ubuntu_publicar_v2_post_etl.sh --aplicar`: `EXPORTACION_V2_VERIFICADA`, 5.857 procesos de noviembre, 49.866 OC, 4.915 documentales MER, 2.111 nuevos y 6.326 vínculos publicados; commit `c8303ef3c` enviado a `main`, con `CATALOGO_PUBLICO_ACTUALIZADO`. **Esto acredita publicación en repositorio, no todavía éxito de Actions/Pages ni visibilidad individual de las 196 licitaciones**.
- Pendiente: verificar despliegue Pages y conciliación por identificadores de las 196; observar el siguiente ciclo autónomo 16:15 para comprobar que publica sin intervención. No repetir carga MER ni alterar procesos protegidos.
