# Incidente de consolidación mensual — 10/12/2026

Estado: recuperación de publicación realizada; código preventivo instalado; cierre administrativo y validación integral pendientes. Horas America/Santiago.

## Cronología y evidencia
- 09:00: conciliación cronológica verificada, 827 procesos y 13.874 OC trasladados. Commit 195b5c522dfece21591594cf74a57ac35f02ce15. Pages run 48542818383 falló por búsqueda agosto (83983 frente a 83986); run 48543629489 recuperó el despliegue.
- 10:15: consolidación mensual de noviembre. Constancia local CARGA_VERIFICADA para seis tablas. Respaldo SHA256 d24f3e28b6dc5a22ffd3435eb4cb89a9a8ba5a6a0d978befaf073798fbdf3f67.
- 11:19: commit local c5d77ad14208ce59ca4ffb5b6813d76aebc9636d no publicado. No se dispone del mensaje exacto del primer push fallido.
- 16:00: ETL actualizó Sheets; publicación falló a las 16:07 con git pull --ff-only (fatal: no es posible hacer fast-forward). 1795 vínculos nuevos con COT verificada. Respaldo ETL SHA256 a36a75ba862295de071fdc3624b5fdfea175fef7b311d1bd7ba00af30c85da04.
- 16:15: licitaciones independientes, run 48625872883. Lote 7 publicado 19:52, commit 99a743e3ddb5890278c5200a5272bdb26cd53ab0; derivados 19:53 e0983bb24d8f00617af8a354fef4db1cd3ccdf7d. Estado terminal no comprobado al redactar.
- 18:35: reintento mensual falló por timeout de transporte OAuth Google (120 s), no por credenciales inválidas demostradas.

## Diagnóstico
Divergencia local/remota confirmada (tras fetch, 1 commit local y 11 remotos). El publicador histórico usa rama local productiva, no sincroniza antes de generar, hace push sin recuperación de rechazo y vuelve a exportar incluso cuando existe constancia de carga. El orquestador repite preparación y diagnóstico antes de comprobar dicha constancia. La divergencia bloqueó el publicador diario. La concurrencia es una explicación consistente, pero el primer rechazo no está acreditado por su log exacto. No hay evidencia de pérdida de datos.

## Recuperación ejecutada
1. Preservar commit original en rama local respaldo/cierre-2026-11-20261210-184320.
2. Crear worktree aislado $HOME/recuperacion-mer-2026-11 desde 38768a54598b5e6fcdd7ce7f9fd0271a8c835f89.
3. Restaurar desde c5d77ad142 exclusivamente frontend-v2/data/partes/{procesos,ofertas,resultados,ordenescompra}/2026-11, analitica/2026-11, busqueda/2026-11, perfiles/2026-11, relaciones-procesos/2026-11 e indices/2026-11.json bajo frontend-v2/data. Integrar exclusivamente entrada noviembre del catálogo público, preservando otras entradas.
4. Ejecutar scripts.publicar_cierre_historico_v2.verify("2026-11"), comprobar otros períodos intactos. Commit ddb23d5bae51eab73eaabf963931873df21b3b65 publicado sin force push. Pages #706 y #709 exitosos según evidencia del operador; comprobación directa del sitio pendiente.
5. En repositorio Ubuntu /home/julio/Julio Lopez/chilecompra/MercadoPublico-Inteligencia, bajo flock exclusivo logs/.mer_escritura_compartida.lock, ejecutar git fetch origin main, verificar rama respaldo y git reset --keep origin/main. Se preservaron archivos no rastreados; sincronización confirmada en ese momento.
6. Ejecutar bash scripts/ubuntu_publicar_v2_post_etl.sh --aplicar. EXPORTACION_V2_VERIFICADA: diciembre 15222 procesos, 52028 OC; VINCULOS_PUBLICOS_GENERADOS 12449. Push 3f6eb1a731cef6ba31d68b805abce8e76d3a9c26 exitoso. No repetir ETL ni carga oficial.

## Conteos noviembre
| Entidad | Antes | Después |
|---|---:|---:|
| Procesos | 34379 | 106042 |
| Ofertas | 17246 | 484190 |
| Resultados | 2326 | 64228 |
| OrdenesCompra | 178816 | 186312 |

Constancia de seis tablas: Procesos 106042, Ofertas 484190, Resultados 64228, OrdenesCompra 186312, Proveedores 32499, VinculosCOT_OC 69763 (sumas de categorías de la constancia). No confundir las últimas dos con entidades públicas.

## Pendientes y criterios de aceptación
- Verificar sitio Pages directamente y estado terminal licitaciones.
- Cerrar catálogo privado noviembre (cerrado_tras_carga_oficial_verificada) y estado local CONCILIACION_HISTORICA_VERIFICADA solo con evidencia de publicación y constancia válida; no repetir carga.
- Implementar publicación histórica aislada, integración acotada al período, reintentos desde remoto actualizado sin force push, reanudación desde constancia y tolerancia a fallos transitorios de conexión/Pages. Corregir mensaje horario obsoleto del publicador diario.
- Probar concurrencia real, preservación de otros meses, recuperación tras rechazo, idempotencia y fallos transitorios. No se dispone de artefactos reproducibles de pruebas preventivas previas; no certificar implementación.
- Mantener protegidos horarios, captura, Sheets y procesos diarios. No ejecutar cambios productivos concurrentes sin verificar estado y bloqueos.

## Reversión
Conservar rama de respaldo y constancia. No revertir datos históricos ni usar force push como medida de recuperación. Si se requiere revertir una futura corrección de código, hacerlo de forma acotada y autorizada, preservando datos. La recuperación manual no constituye una solución preventiva.

Documento reconstruido a partir de evidencia operativa de la sesión y commits; no sustituye los logs originales. No se modifican scripts ni datos con esta actualización.

## Actualización posterior — corrección preventiva e instalación, 10/12/2026

- 7c94a9e0cdd23c9fdb610c0dee54fedbfa5d1f3a: el orquestador omite preparación, diagnóstico y carga cuando existe constancia; conserva comprobación de informe, CSV, identidad, respaldo y seis tablas.
- 843467b7358c505334edeaf2875625fc8cdf4603: publicación en worktree temporal separado; reintentos de Git. El rebase inicial no resuelve conflictos persistentes del catálogo.
- ab5e8df14d98a069b6b33ffe040606a8e2777442: sustituye rebase por integración selectiva desde origin/main, restaura exclusivamente rutas del período, integra su entrada de catálogo, conserva otros períodos y valida antes de push normal. Cierre privado actualiza solo estado del período, comprobando identidad. Cinco intentos ante errores de subprocess; no force push.
- Instalación: operador ejecutó pull --ff-only bajo flock compartido y aportó salida HEAD -> main, origin/main, origin/HEAD en ab5e8df14d. Archivos locales no rastreados preservados. Confirmación válida para ese instante, anterior a esta actualización documental.

### Evidencia de pruebas y límites
Laboratorio Ubuntu job 8802103b59084939a1b90dbf100b15e2, código 1: compilación del publicador superada, prueba Git bloqueada por FileNotFoundError: git. La conversación posteriormente informó una prueba Git exitosa, pero no existe salida de herramienta que la acredite; no se certifica ese resultado. Pendientes prueba reproducible de concurrencia, rechazo de push, eliminación de fragmentos obsoletos, idempotencia, cambios concurrentes del mismo período y validación integral Sheets/Pages. El timeout OAuth no tiene todavía corrección específica certificada. Revisar además espera Pages por SHA cuando otro commit lo supera y sincronización del checkout operativo tras publicación aislada. No declarar garantía de ejecución desatendida.

### Estado y próximo control
Código preventivo publicado e instalado, validación integral pendiente. Próxima ventana prevista 11/01/2027, sujeta al calendario y puerta de ejecución. No repetir carga de noviembre. Pendientes administrativos y verificación directa del sitio indicados arriba siguen abiertos hasta evidencia. Reversión de código mediante commits acotados, sin revertir datos ni forzar push. Esta actualización modifica documentación exclusivamente.
