# Incidente Pages — 3 de diciembre de 2026

## Estado y alcance
Corrección autorizada por el operador y publicada en main. Validación de ejecución y recuperación pública pendientes; se revisarán en una auditoría posterior, por instrucción del operador. Uso personal del Observatorio. No repetir captura ni escritura MER para reparar Pages.

## Evidencia y cronología (America/Santiago)
| Hora | Evento | Commit |
|---|---|---|
| 16:05:16 | Exportación ETL | 925b0a04c |
| 16:06:12 | Derivados | 26144919e |
| 16:50:08 | Licitaciones lote 1 | 528df5126 |
| 17:24:47 | Licitaciones lote 2 | f9295d0e9 |
| 17:27:03 | Derivados | b2aa5c7e8 |
| 17:58:21 | Licitaciones lote 3 | 2352c7a6a |
| 18:32:24 | Licitaciones lote 4 | 5dff74d99 |
| 18:34:18 | Fallo de validación Pages | run 47207813871, job 144616768525 |

Error: `AssertionError: ('2026-12', 'analitica_desfasada', 3174, 3574)`. Catálogo observado: 3574 procesos, 17720 órdenes, 10 ofertas, 0 resultados. Analítica de procesos: 3174. Diferencia 400. La secuencia acredita publicaciones intercaladas y desfase; no acredita pérdida de registros ni identifica el workflow padre exacto. Evento workflow_run asociado al lote 4; los tres padres permitidos son participación histórica, reparación de organismos y publicación post ETL. Dos Pages previos exitosos: 47196262071 y 47196088465. El SHA de entorno del log b8a594ea514ff44cadb5342986c68b1eac6e22ed no fue recuperable como commit por el conector; no confundirlo con el snapshot de datos.

## Cambio implementado
[92c790044ffc2efd6962bb9400bba679b8c2fe35](https://github.com/juliopez/MercadoPublico-Inteligencia/commit/92c790044ffc2efd6962bb9400bba679b8c2fe35). Único archivo productivo: .github/workflows/preview-frontend-v2.yml. Se sustituye la validación única por selección y validación repetida de snapshots. No se centralizaron ni eliminaron disparadores y no se modificó el publicador de derivados. Esta es una mitigación del consumidor, no una garantía de regeneración.

1. Checkout inicial de main; hasta seis intentos, cada uno con git fetch --no-tags origin main y git reset --hard FETCH_HEAD exclusivamente en runner efímero.
2. Registrar PAGES_CANDIDATO con intento y SHA; comprobar sintaxis de app.js y analitica-visual.js.
3. Conservar validaciones previas: versión 2.0, existencia y suma de fragmentos, portada raíz, aislamiento V1, agregados agosto y conteos/modalidades de procesos de todos los períodos.
4. Añadir comparación por período y entidad (procesos, ordenescompra, ofertas, resultados) de analitica/<periodo>/<entidad>.json campo registros, busqueda/<periodo>/<entidad>/meta.json campo conteo y perfiles/<periodo>/<entidad>/meta.json campo registros contra catálogo. Se exige existencia de archivos. Contrato de rutas/campos y casos de entidades vacías pendiente de validación efectiva; no afirmar que ya pasó.
5. Ante fallo de validación Python esperar 30 s entre intentos (cinco esperas, 150 s nominales, más fetch y validación). Fallos de git o sintaxis JS son inmediatos por set -e; no se reintentan. Si se agotan los intentos, exit 1 sin construir ni desplegar.
6. Si pasa, emitir PREVIEW_V2_INTEGRIDAD_OK y PAGES_SHA_VALIDADO. Construir _pages desde el mismo checkout, sin nuevo fetch/reset posterior. La comprobación final compara catálogo servido con catálogo local validado.

## Sin modificaciones
Disparadores push, workflow_dispatch y workflow_run (solo padres exitosos); grupo observatorio-operacion-unica, cancel-in-progress false; permisos y timeout 30 min. Se conservan carga del artefacto, hasta 12 consultas de disponibilidad separadas por 10 s, espera de propagación 30 s, tres intentos de deploy con pausas 30/60 s y verificación pública hasta 15 intentos. Sin cambios en captura, cron, API, Google Sheets, conciliación, rotación, horarios ni otros workflows.

## Limitaciones y riesgos
Los conteos iguales no prueban identidad de registros ni consistencia semántica de todos los índices. El snapshot puede quedar detrás de main si llegan nuevos datos después de validarlo. Los reintentos no generan derivados ni garantizan que el publicador se ejecute; si este falla o tarda más, Pages seguirá bloqueado. El límite de 30 min incluye descarga, construcción, artefacto y verificación. La consulta exhaustiva de metadatos mediante conector excedió el límite de llamadas; no se certifica compatibilidad de los nuevos campos hasta revisar logs. No se ha acreditado el disparador padre exacto. No se hicieron pruebas ejecutadas independientes antes de publicar.

## Auditoría posterior (sin repetir ETL)
- Revisar [run 47209318015 (#628)](https://github.com/juliopez/MercadoPublico-Inteligencia/actions/runs/47209318015), job 144622130919. Última evidencia antes de documentar: checkout en curso, resto pendiente.
- Registrar SHA candidato, errores concretos, número de intentos, SHA validado y PREVIEW_V2_INTEGRIDAD_OK.
- Si falla por archivo/campo, contrastar contrato real con generadores antes de corregir. Si falla por desfase, comprobar ejecución y logs del publicador post ETL y los últimos commits de derivados; no repetir ingesta.
- Si pasa, comprobar artefacto, deploy, PAGES_V2_RAIZ_Y_CATALOGO_VERIFICADOS y catálogo público sin caché. Contrastar con snapshot validado y con main más reciente, distinguir coherencia de frescura.
- Revisar siguiente jornada natural 16:00/16:15 antes de declarar prevención validada. No desactivar controles para obtener un estado verde.

## Reversión
Con autorización del operador, revertir exclusivamente 92c790044ffc2efd6962bb9400bba679b8c2fe35 mediante git revert y push normal (sin force push). No revertir commits de datos ni checkpoints. Verificar workflow y Pages posterior. Mantener esta documentación como historial.

## Referencias
- README de continuidad; historial de cambios; incidencias pendientes.
- MEMORIA_OPERATIVA_CONSOLIDADA_2026-11-23.md y AUDITORIA_GITHUB_ACTIONS_2026-11-23.md: mitigaciones 24–27 noviembre.
- LINEA_BASE_PROTEGIDA_CRON_1600.md y política de protección de cuatro procesos.
- Registro inicial de documentación e50477b2320607e2b2bf1fba9dc469e49959926b.

## Segunda intervención autorizada — 03/12/2026
Pages #628 agotó seis intentos entre 18:42:23 y 18:45:17, todos con 3174 frente a 3574. No construyó artefacto. Captura del operador 18:45 confirma frontend 3174, publicación 17:24. El primer cambio protege consistencia pero no recupera frescura.

El publicador post ETL ya escucha push de catálogo/fragmentos y finalización exitosa de licitaciones; los pushes realizados con GITHUB_TOKEN normalmente no disparan otros workflows push. No se ha acreditado el token de cada lote. La vigilancia programada anterior solo admitía hora local 17, dejando lotes posteriores sin cobertura periódica. Commit f952c03b47259fbc363d840ecef3229d4cb51c74 amplía únicamente la ventana del publicador existente a 16:00–22:00 Chile (cada 15 min nominales, UTC 19–23 lunes a viernes y 00–01 martes a sábado; puerta local 16<=hora<22 y día hábil). Se mantiene frescura de exportación posterior a 16h, cinco reintentos, validación de cuatro entidades, concurrencia y disparadores existentes. El push del propio YAML debe iniciar una ejecución sin esperar al próximo schedule; verificar. No se cambia horario de captura ni se crea workflow. Mayor consumo de minutos Actions; retrasos del scheduler y cuotas pueden impedir recuperación. No garantiza ejecución inmediata por lote. Reversión separada: revertir f952c03b previa autorización, sin revertir datos. Pendiente verificar ejecución y publicación pública.

## Recuperación pública acreditada 18:51 Chile
Publicador #117 (47210174405) exitoso; commit derivados 8d418dbb51c329aed882f7f9f28c56b9d22f7c3a a las 18:47:03. Analítica y catálogo 3574. Captura del operador 18:51 confirma publicación 18:32, 3574 procesos (1693 licitaciones, 1881 compras ágiles), 881 organismos, total histórico 457484. Incremento exacto de 400 licitaciones respecto a captura anterior. Pages #629: [{"status":"completed","conclusion":"success"}]. Recuperación de esta exportación acreditada; prevención desatendida pendiente de jornada natural siguiente. No modificar más producción por este incidente sin nueva evidencia.
