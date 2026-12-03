# Auditoría operativa — evidencias y procedimiento

## 03/12/2026 — Pages: mitigación de desfase de derivados

[Informe integral, evidencia, cambio, riesgos, auditoría y reversión](INCIDENTE_PAGES_2026-12-03.md). Commit productivo 92c7900: selección de snapshot consistente, seis intentos y controles adicionales de conteos. No se cambiaron disparadores ni generador de derivados. Run #628 (47209318015) pendiente de revisión por instrucción del operador; no declarar recuperación ni prevención validada. No repetir ETL ni modificar MER.


## 26/11/2026 — colisión de publicación vespertina

ETL 16:00 terminó ORQUESTADOR OK 16:27:16, exportación 36ff8cdab: noviembre 27.917 procesos, 150.166 OC, 467 ofertas, 43 resultados. Run 45883764460/job 140129262208 validó derivados pero push rechazado 16:28:20 (main esperado b358e9386, real 090c6dfb), tras publicaciones concurrentes de participación y analítica. Pages run 45883873342 exitoso, pero búsqueda/perfiles del repositorio quedaron con 27.913 procesos y 118.574 OC; diferencias 4 y 31.592. API 16:15 run 45882218904 en curso al auditar. Supervisor matinal corregido run 45820050042 success.

Corrección autorizada ce718522: exclusivamente .github/workflows/publicacion-v2-post-etl.yml. Hasta cinco intentos de push; cada intento obtiene main remoto, regenera y valida derivados, preserva períodos autorizados acumulados, sin rebase de derivados obsoletos ni force push. Esperas 10/20/30/40 s; agotamiento explícito; errores de validación mantienen bloqueo. Reset hard únicamente en checkout efímero del runner. Push de workflow dispara recuperación de índices sin repetir ETL ni escribir Sheets. Se conserva horario y grupo de concurrencia. Pendiente confirmar ejecución corregida y coherencia catálogo/búsqueda/perfiles/Pages; no se garantiza ausencia de colisiones futuras ni recuperación ante fallos persistentes. Reversión: revertir ce718522 previa autorización.


## Incidente 25/11/2026 — ETL 16:00, timeout TLS

Journal local aportado: cron inició 16:00:01 y cerró 16:03:05; despacho 16:15 inició 16:15:01 y cerró 16:15:05 (no acredita finalización remota). Logs arranque/orquestador 160001: descarga licitaciones iniciada, descarga OC falló en handshake TLS tras timeout 180 s, URLError, CONTROL_SINCRONIZACION FALLIDA, etapa principal exit 1, orquestador exit 10. Ambas fuentes se preparan antes de escrituras MER: no se alcanzaron carga, conciliación ni publicación. No se acreditó relación causal con túnel MCP.

Corrección autorizada `98d7e2e7`: únicamente descargar() de scripts/etl_zip_dos_fuentes.py; tres intentos por ZIP, pausas 30/60 s para errores transitorios de red/TLS y HTTP 408/429/500/502/503/504; timeout por operación de red 180 s intacto, limpieza .part, validación CSV/CRC y reemplazo atómico. No reintenta certificados inválidos ni errores de integridad. Guardas ETL intactas. Cambio en main, pendiente sincronización local y prueba de ejecución autónoma. No relanzar hoy sin autorización, especialmente mientras corre AUX-1615. Reversión: revertir commit de código en caso de regresión, previa autorización.


## Actualización vigente — 25/11/2026, recuperación de la conciliación 09:00

Incidente #91: publicador rechazó el último período exportado (octubre histórico). Corrección autorizada `b25ee1246` en publicacion-v2-post-etl.yml; reconoce conciliación y regenera derivados de períodos afectados, manteniendo guardas para otros orígenes. Commit de recuperación `2a3f7b4ae` a las 09:33:06 acredita publicación de derivados junio–noviembre. Captura del operador confirma frontend con 26.838 procesos de noviembre y fecha de publicación 25/11 09:12; coincide con catálogo, analítica y dimensión de Sheets menos encabezado. Incidente recuperado; siguiente conciliación natural debe acreditar funcionamiento sin intervención. No repetir conciliación ni reparación. La comparación de snapshots nocturno `bce75616b` y matinal `844dd7b7f` muestra noviembre 27.232 → 26.838 (-394), históricos +134 (junio +2, julio +2, agosto +5, septiembre +21, octubre +104), total -260. El conciliador conserva PK históricas existentes y retira del operativo solo tras verificar presencia en destino; los 260 son compatibles con deduplicación, no confirmados individualmente. No afirmar pérdida ni ausencia de pérdida sin cotejo por PK o evidencia local. Referencia: [runbook 09:00](CONCILIACION_CRONOLOGICA_0900.md). La mitigación de artefacto Pages del 24/11 (`a06fbfde`) es independiente; sin log de espera/reintentos no certificar su eficacia frente a nueva demora. P2/P4 de auditoría cerrados; P1 favorable con limitaciones locales y P3 nocturno/fin de semana en seguimiento. No confundir códigos de auditoría con IDs de inventario.


**Registro inicial:** 2026-11-06. **Este documento no declara una nueva auditoría en vivo**; consolida evidencias documentadas y establece el método para la siguiente.

## Evidencia disponible al corte

| Componente | Evidencia documentada | Límite |
|---|---|---|
| Cron 16:00 | [Línea base protegida](../LINEA_BASE_PROTEGIDA_CRON_1600.md) | No se adjuntó en esta actualización el último log local |
| API lote 400 | [Línea base](../LINEA_BASE_VALIDADA_API_COMPRA_AGIL_400.md) y confirmación del disparador nocturno | Verificar run reciente y checkpoint antes de certificar una noche específica |
| Rotación | [Inventario P3](../INVENTARIO_PROCESO_3_CAMBIO_MES.md): octubre→noviembre corroborado | Próxima ejecución autónoma pendiente |
| Conciliación | [Inventario P4](../INVENTARIO_PROCESO_4_CONSOLIDACION_HISTORICA.md): instalación documentada | Primera ejecución integral pendiente |
| Índices | [Auditoría de participación 06/11](../AUDITORIA_PARTICIPACION_2026-11-06.md) | Revisar sincronía de la publicación específica |
| Frontend | Responsable confirmó consultas y barras funcionales el 06/11 | Prueba de interfaz no reemplaza auditoría de integridad |

## Protocolo para la próxima auditoría

1. Registrar **fecha y hora de Chile**, rama y SHA de `main`.
2. Obtener últimos runs de Actions: ID, workflow, inicio, conclusión, commit y logs relevantes.
3. Obtener evidencia local Ubuntu: estado de timers, última/ próxima activación, `journalctl`, cron, checkpoints, locks y errores.
4. Cruzar por período: fuentes descargadas → registros MER → exportación → catálogo/fragmentos → índices → Pages.
5. Revisar integridad: seis hojas MER, cuatro entidades públicas, conteos, claves, duplicados, cobertura y montos.
6. Para rotación: verificar **único** MER operativo, histórico conservado, Drive, catálogo, fecha de ejecución y disparador real.
7. Para conciliación: verificar ZIP/CRC/SHA, respaldos, diferencias, escritura, constancia terminal y consulta HTTP posterior.
8. Clasificar cada hallazgo como `verificado`, `parcial`, `pendiente de evidencia` o `fallido`.
9. Registrar incidencias con evidencia y **pedir autorización antes de corregir componentes protegidos**.

## Plantilla de registro de auditoría

```text
Fecha/hora Chile:
Auditor / fuente de evidencia:
Commit main:
Período:
Proceso y disparador:
Run ID / journal / log:
Inicio y fin:
Registros leídos, escritos, publicados:
Checkpoint y reintentos:
Catálogo e índices verificados:
Resultado: verificado | parcial | pendiente | fallido
Incidencia y prioridad:
Acción autorizada:
Commit de corrección:
Prueba de regresión y reversión:
```

No registrar como éxito un proceso solo porque el timer está `enabled` o Actions reporta `success`.

## Auditoría de contraste — 2026-11-06, 16:22 Chile (19:22 UTC)

**Alcance:** lectura de documentación protegida, catálogo versionado y commits recientes de GitHub. No se obtuvo acceso a la lista de ejecuciones de GitHub Actions ni a los journals del Ubuntu real. Por tanto, **no se certifican runs, timers ni ejecución local** en esta revisión.

- **Referencia Git observada:** commit `bc65f4fac6bffacbec3d71077511411f39d9052b` (2026-11-06 19:04:37 UTC), actualización de índices/agregados de noviembre. Precedido por `0477f68f14d0b01c076d880043e536e296ea0f95` (19:04:07 UTC), actualización de extractos MER.
- **Evidencia concreta de publicación versionada:** en el diff del catálogo público del commit `0477f68`, el número de registros `ordenescompra` del período `2026-11` pasó de **16.197 a 32.345**; se incorporaron fragmentos `0018.json` a `0033.json`. La marca `ultima_exportacion.fecha_utc` pasó a `2026-11-06T19:03:55.489596+00:00`.
- **Evidencia de índices:** el commit posterior `bc65f4f` modificó agregados de `ordenescompra` de noviembre de 16.197 a 32.345 registros. Se observa secuencia de commits de datos → índices, **sin comprobación HTTP de Pages ni prueba de integridad de todos los fragmentos**.
- **Catálogo operativo versionado:** `config/catalogo_sheets.json` identifica `2026-11` como operativo y `2026-10` como histórico pendiente de conciliación oficial. Sus campos `actualizado: 2026-10-30`, `estado: preparado_vacio_para_2026-11` y `filas: 0` no reflejan por sí solos los extractos publicados en noviembre. **Posible desactualización de metadatos**, no evidencia de que MER esté vacío.
- **Discrepancia documental:** `docs/continuidad/ESTADO_ACTUAL.md` indica disparador Ubuntu 22:05 reportado funcionando; la política maestra todavía dice «pendiente de instalación». Requiere cotejo con `systemctl --user`, `journalctl --user` y un run identificado, antes de resolver cuál es el estado real.
- **Cron 16:00:** la publicación de las 16:04 Chile es compatible temporalmente con el horario del cron, pero **no demuestra causalidad ni éxito del cron** sin log local.
- **API nocturna, rotación y conciliación:** sin nuevos run IDs, journals ni checkpoints verificables en esta sesión. Se mantienen sus validaciones abiertas.

**Clasificación:** publicación Git = **parcial verificada**; correspondencia Pages = **pendiente**; cron Ubuntu = **pendiente de evidencia**; API nocturna = **pendiente de evidencia**; rotación autónoma = **pendiente**; conciliación integral = **pendiente**.

**Acciones realizadas:** actualización exclusivamente documental. No se ejecutaron ni modificaron ETL, scripts, workflows, timers, locks, catálogo ni frontend.

**Referencias:** [commit MER](https://github.com/juliopez/MercadoPublico-Inteligencia/commit/0477f68f14d0b01c076d880043e536e296ea0f95) · [commit índices](https://github.com/juliopez/MercadoPublico-Inteligencia/commit/bc65f4fac6bffacbec3d71077511411f39d9052b).

### Evidencia Ubuntu aportada por el responsable — 2026-11-06

Salida local de `journalctl -t CRON` para 15:55–16:30 Chile: sesión del usuario `julio` abierta 16:00:01; comando `scripts/ubuntu_cron_integrado.sh --cron` iniciado 16:00:01; sesión cerrada 16:04:11. **Verificado: disparo y finalización de sesión cron (~4m10s); no consta código de salida del ETL ni éxito de cada etapa.** La proximidad con commits de datos e índices de 16:04 es evidencia temporal compatible, no trazabilidad causal completa.

Salida de `systemctl --user list-timers --all`: `mercadopublico-rotacion.timer` última 05/11 19:00:48, próxima 06/11 19:00; `mercadopublico-api-github-dispatch.timer` última 05/11 22:05:11, próxima 06/11 22:05; `mercadopublico-conciliacion.timer` última 06/11 16:00:14, próxima 07/11 10:00. **Verificado: timers reconocidos y activaciones registradas; no verificado: resultados de servicios.** La activación de conciliación a las 16:00:14 coincide temporalmente con el cron y requiere inspección del journal del servicio para determinar si solo evaluó la puerta de calendario. No asumir ejecución de conciliación ni colisión de escrituras.

Pendiente: `systemctl --user status` y `journalctl --user -u` de los tres servicios; log de ETL y estado final; identificación de run de Actions correspondiente al disparo 05/11 22:05. Evidencia de Ubuntu provista como captura de terminal por el responsable, no acceso remoto directo.

### Journals de servicios Ubuntu aportados — 2026-11-06

Captura de `journalctl --user` (desde 05/11 18:30 Chile), proporcionada por el responsable:

- **Rotación P3:** 05/11 19:00:48, `NO_CORRESPONDE_ROTACION 2026-11-05 ultimo_habil 2026-11-30`; servicio `Finished`. **Verificado:** evaluación de calendario y salida sin rotación; no prueba la futura rotación del 30/11.
- **API P2:** 05/11 22:05:11 `DISPARADOR_UBUNTU ... autorizado=True`; 22:05:12 `ESTADO_GITHUB DISPARO_PENDIENTE`; 22:05:15 `WORKFLOW_DISPATCH_SOLICITADO jornada=2026-11-05`; servicio `Finished`. **Verificado:** solicitud local de workflow_dispatch, no ejecución o conclusión en Actions. La política maestra aún contiene texto anterior de instalación pendiente; este journal acredita ejecución del disparador en Ubuntu.
- **Conciliación P4:** 06/11 12:40:56 y 12:50:44 `NO_CORRESPONDE`, con `habil_desde=2026-11-10`, período `2026-10`; servicios `Finished`. **Verificado:** puerta de calendario evaluada y sin conciliación anticipada.
- **Conciliación P4 a las 16:00:14:** `MER ocupado: conciliación pendiente para siguiente intento`; servicio `Finished`. **Verificado:** detección de recurso ocupado mientras cron de 16:00 estaba activo; no prueba que se haya producido una colisión de escritura ni que un reintento futuro se complete. Inspeccionar lógica de reintento y journal del 10/11 antes de cerrar VAL-03.

**Conclusión:** timers y servicios efectivamente disparados; resultados locales de rotación y puerta de calendario congruentes. Solicitud de API confirmada solo hasta el disparador. No modificar procesos protegidos.


### Verificación directa del ZIP oficial de licitaciones — 06/11/2026

**Evidencia:** captura de terminal Ubuntu aportada por el responsable, con descarga HTTP y lectura del ZIP mediante Python `requests` y `zipfile`.

- URL consultada: `https://transparenciachc.blob.core.windows.net/lic-da/2026-11.zip`.
- Encabezado HTTP `Last-Modified`: `Fri, 06 Nov 2026 12:54:09 GMT` (09:54:09 Chile).
- Tamaño de descarga: **872 bytes**.
- Miembro del ZIP: `lic_2026-11.csv`.
- Líneas del CSV: **1**; registros de datos observados: **0** (solo cabecera).

**Conclusión acotada:** al momento de la consulta, el ZIP oficial mensual de licitaciones para noviembre estaba vacío de filas de datos. Esto explica que el ETL diario no obtenga nuevas licitaciones **desde ese ZIP**, aunque sí publique órdenes de compra. No acredita inexistencia de licitaciones reales en ChileCompra ni excluye que la fuente se actualice posteriormente. Tampoco certifica por sí solo el código de salida completo del ETL. **No se modifica el proceso productivo.**

### Historial de GitHub Actions aportado por GitHub CLI — 2026-11-06, ~19:02 Chile

Captura de `gh run list --limit 20 --json databaseId,name,event,status,conclusion,createdAt,startedAt` facilitada por el responsable. Timestamps de GitHub en UTC; **17:00Z = 14:00 Chile** y **19:04Z = 16:04 Chile**.

- `42276360735` **Publicación V2 posterior al ETL Ubuntu**, evento `push`, `completed/success`, 19:04:14Z (16:04:14 Chile).
- `42276360739` **Publicar participación histórica V2**, `push`, `completed/success`, 19:04:14Z.
- `42276435424` **Reparar analítica de organismos por período**, `workflow_run`, `completed/success`, 19:04:44Z.
- `42276435425` **Supervisar publicación diaria MER V2**, `workflow_run`, `completed/success`, 19:04:44Z.
- `42276523390` **Observatorio - vista previa frontend MER v2**, `workflow_run`, `completed/success`, 19:05:18Z.
- Entre 17:00Z y 17:02Z (14:00–14:02 Chile), varias validaciones V2 `push` terminaron `success`, con una vista previa `cancelled` (`42257769547`). No son ejecuciones a las 17:00 Chile.

**Verificado:** las ejecuciones listadas terminaron con los estados indicados y los eventos `push`/`workflow_run` mostrados. **No verificado:** pasos internos, cobertura de datos, ni existencia/identidad de un proceso a las 17:00 Chile (20:00Z), porque la captura de 19:02 Chile es anterior a esa hora. No atribuir función detallada de cada workflow sin leer YAML y logs. No se observa en esta captura una ejecución nocturna de API del 05/11, pues el listado solo muestra los 20 runs más recientes.

### Incidencia confirmada — API nocturna 06/11 22:05 Chile

- Ubuntu: `WORKFLOW_DISPATCH_SOLICITADO` a las 22:05:58 Chile (captura local).
- GitHub Actions: [run 42322149976](https://github.com/juliopez/MercadoPublico-Inteligencia/actions/runs/42322149976), job `jornada` ID `128248976601`, `failure`, ~36 s.
- Pasos exitosos: checkout, validación de ventana, setup Python, dependencias/preflight. Falló paso **Ejecutar lotes y guardar checkpoints sin repetir detalles**.
- Error literal en log: `ValueError: Esquema incompatible Resultados`, `scripts/mer_api_actions_diaria.py` línea 92, comparación `existing[k][0] != SCHEMA[k]`. La hoja privada `Resultados` no coincide exactamente con el encabezado esperado por `SCHEMA`; falta comparar ambos encabezados para identificar columnas concretas y origen del desajuste.
- Paso de resguardo de estado completado: artifact `api-dia-42322149976`, ID `13553242297`. Exportación e índices y despliegue Pages fueron omitidos. No consta procesamiento de lotes en este run.
- **Estado:** falla productiva de API nocturna confirmada; alcance limitado al run, sin afirmar que otros procesos fallaron. **No se modificó código, esquema, workflows ni configuración.** Cualquier corrección requiere autorización expresa y evaluación de impacto con P1/P3/P4.


## Auditoría 10/11/2026 — ETL correcto, publicación recuperada

- Estado de sincronización MER `EXITOSA` 16:02:48 Chile, código 0; publicador falló por HTTP 429 de cuota de lecturas Google Sheets.
- API licitaciones 16:15: 975 códigos únicos listados, 201 detalles guardados, 774 pendientes; 196 nuevos confirmados en MER, sin errores declarados.
- Publicación manual controlada: 57 JSON sintácticamente válidos; commit `cad2006aa`. GitHub Pages #371 timeout; #372 success.
- Frontend observado: 5.661 registros (1.263 licitaciones, 4.398 Compra Ágil), +78 respecto de captura anterior.
- PR #10 fusionado, commit `676e9cf`: reintentos ante 429 solo para exportaciones de lectura; **no hay evidencia de instalación Ubuntu ni validación desatendida**. Ver [incidente](INCIDENTE_PUBLICACION_V2_2026-11-10.md).


## Actualización de evidencia Ubuntu — 10/11/2026, tarde

- `journalctl`: cron 16:00 inició a las 16:00:01; AUX-1615 inició 16:15:01 y cerró sesión 16:48:32 (Chile). El cierre de sesión no certifica por sí mismo éxito de cada etapa.
- `logs/licitaciones_api_1615.log`: 975 códigos únicos listados, 201 detalles guardados, 774 pendientes, 196 registros nuevos en MER, 0 modificados y 0 errores declarados; respaldo verificado y `CARGA_LICITACIONES_API_VERIFICADA`. El informe previo a la carga señalaba `escritura_mer:false` y `publicacion:false`, sin contradecir la carga posterior.
- La publicación automática de AUX-1615 terminó con `BLOQUEADO: cambios locales rastreados`. El `git status` posterior mostró únicamente archivos no rastreados; las comprobaciones de cambios rastreados y preparados dieron 0. **No se ha establecido la causa del estado distinto a las 16:48**; no atribuirlo a un defecto del script.
- A las 18:35:22 Chile el HEAD local fue `676e9cf` (PR #10, mitigación 429). La salida posterior de `git pull` durante la publicación manual avanzó hasta `d5b20cb37`; no confundir la mitigación 429 de P1/PUB-V2 con la causa del bloqueo de AUX-1615.
- Ejecución manual `bash scripts/ubuntu_publicar_v2_post_etl.sh --aplicar`: `EXPORTACION_V2_VERIFICADA`, 5.857 procesos de noviembre, 49.866 OC, 4.915 documentales MER, 2.111 nuevos y 6.326 vínculos publicados; commit `c8303ef3c` enviado a `main`, con `CATALOGO_PUBLICO_ACTUALIZADO`. **Esto acredita publicación en repositorio, no todavía éxito de Actions/Pages ni visibilidad individual de las 196 licitaciones**.
- Pendiente: verificar despliegue Pages y conciliación por identificadores de las 196; observar el siguiente ciclo autónomo 16:15 para comprobar que publica sin intervención. No repetir carga MER ni alterar procesos protegidos.
