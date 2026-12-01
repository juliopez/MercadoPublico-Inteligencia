# Incidente P3 — cambio noviembre/diciembre 2026

## Evidencia y recuperación (Chile)
- 30/11 ETL 16:00 exitoso 16:05:35: 4 procesos nuevos, 607 actualizados, 23.361 OC nuevas, 8.334 actualizadas, 668 proveedores; exportación 7b3f95ab4 16:08:28: 32.467 procesos y 166.067 OC. Disparo 16:15 confirmado, no equivale a finalización remota.
- Timer mensual activo: inició 30/11 19:00:50, falló 19:01:11 en g.create(title), HTTP 403 Service Accounts do not have storage quota. Conciliación 01/12 09:00 bloqueada por MER operativo no autorizado.
- Se creó MER_2026_12_OPERATIVO mediante identidad propietaria, en carpeta operativa, con seis hojas SCHEMA. Operador confirmó lectura por cuenta de servicio y una fila de encabezado por hoja.
- Registro temporal del destino en catálogo: 0ff9a35ef398dd7fe2ee41fb211921a3254aa6dd. Primer intento de recuperación falló por catálogo local desactualizado. Tras git pull --ff-only origin main, servicio confirmó ROTACION_OPERATIVA_CONFIRMADA 2026-11 siguiente 2026-12 a las 09:20:33.
- Verificación independiente Drive y catálogo remoto: noviembre histórico, cierre_operativo_pendiente_conciliacion_oficial; diciembre único operativo, preparado_vacio_para_2026-12. No repetir rotación. No confundir con consolidación oficial del día 10. Conciliación matinal y ETL vespertino posteriores no acreditados en esta sesión.

## Cambios autorizados publicados en main
| Commit | Archivo | Cambio |
|---|---|---|
| a2f1f8e | scripts/ubuntu_rotacion_mensual.sh | git pull --ff-only bajo lock antes de evaluar |
| 2132349 | scripts/rotar_mes_operativo.py | reconocer catálogo ya rotado |
| be5f1cb | deploy/systemd/mercadopublico-rotacion.timer | añadir 08:00 L–V, conservar 19:00 y Persistent |
| 427ba3f | scripts/rotar_mes_operativo.py | crear destino con OAuth propietario en carpeta operativa; comprobar acceso por cuenta de servicio |
| ae6e458 | scripts/rotar_mes_operativo.py | omitir ejecución matinal del último hábil hasta 19:00 |
| 2ee0170 | scripts/autorizar_rotacion_oauth.py | autorización interactiva local, token offline, permisos 0600 |

No se modificaron los otros horarios ni procesos productivos. Consulta local git_estado posterior a las primeras cuatro correcciones mostró HEAD 0ff9a35 y archivos no rastreados; no se ha acreditado instalación posterior ni pruebas de ejecución de las mejoras.

## Pendientes y criterios de cierre
1. Confirmar cliente OAuth de escritorio, APIs Drive/Sheets habilitadas y configuración de consentimiento compatible con renovación duradera (modo Testing externo puede caducar a siete días). Instalar dependencia google-auth-oauthlib en .venv si falta. Guardar cliente como ~/.config/mercadopublico/rotacion-cliente-oauth.json; ejecutar script de autorización con .venv/bin/python; token en ~/.config/mercadopublico/rotacion-oauth.json. Nunca subir secretos ni imprimirlos. Verificar renovación y creación aislada, acceso de servicio y esquema; no tocar MER productivo en prueba.
2. Revisar idempotencia real: si falla tras crear archivo antes de registrar catálogo, el código actual puede duplicar destino; si falla tras mover origen antes de actualizar catálogo, guardia de carpeta puede bloquear recuperación. Resolver ambos antes de instalar. Validar capacidad de edición y evidencia ETL antes de crear; revisar persistencia de credenciales renovadas y sincronización posterior del catálogo. La guardia de rotación ya completada solo verifica catálogo, no Drive.
3. Verificar fuentes oficiales e incorporar calendario 2027 (actualmente solo 2026 autorizado). Considerar feriados regionales y transición anual.
4. Probar sintaxis, casos de fechas, reintentos y fallos parciales en entorno aislado. Instalar versión final y timer systemd de usuario, daemon-reload y verificar próximos disparos. 08:00 es intento de recuperación, no garantía de finalizar antes de 09:00; Persistent depende de disponibilidad Ubuntu. Lock ocupado actualmente devuelve éxito sin reintento inmediato.
5. Auditar próxima ejecución natural, incluyendo cierre diciembre y apertura enero, Drive, catálogo, logs y publicación. Reversión de código/timer solo con autorización; no revertir catálogo de diciembre ni mover hojas recuperadas.
 
Estado: recuperación de diciembre confirmada; prevención definitiva en desarrollo, no validada. No ejecutar nuevamente la rotación de noviembre ni declarar funcionamiento desatendido.


## Verificación de antecedentes OAuth — 01/12/2026 09:32 Chile
- Historial octubre: ebf6dcf verifica libro noviembre; 6b71526 documenta permisos; c36b2e5 certifica rotación; 48ae298 actualiza catálogo. No acredita creación autónoma de libro nuevo.
- Captura terminal: ~/.config/mercadopublico contiene api.env y servicio-google.json; no contiene cliente ni token OAuth de rotación. No se leyeron secretos.
- Captura Google Cloud, proyecto mercadopublico-inteligencia: Google Auth Platform sin configurar. Se inició asistente de configuración; todavía no se creó cliente ni token.
- Restricción explícita del propietario: costo cero; no habilitar facturación ni contratar servicios.
- Configuración propuesta: nombre Observatorio Mercado Público, correo de propietario como asistencia; pendiente completar consentimiento y cliente escritorio. OAuth limitado a creación del MER; mantener autenticación existente del ETL.
- Antes del próximo cierre: verificar renovación duradera del token, creación aislada, permisos, idempotencia, calendario 2027 y despliegue local; no considerar resuelto hasta pruebas satisfactorias. Registrar cada paso y resultado aquí sin secretos.

## Avance OAuth — 01/12/2026 09:44 Chile
- Google Cloud confirma cuenta sin Workspace: público Interno no disponible; seleccionado Externo.
- Marca Observatorio Mercado Público configurada con correo propietario. Cliente escritorio Observatorio - Rotacion mensual creado 09:37:55, opción agente IA desmarcada.
- Se indicó reemplazar secreto mostrado accidentalmente; reemplazo y descarga segura aún no verificados. No registrar secretos.
- Público sigue en Prueba, cero usuarios, botón Publicar app deshabilitado por información de marca incompleta incluso tras recarga. Propuesta: usar URL GitHub Pages existente y dominio juliopez.github.io si Google lo acepta, sin contratar dominio. Aceptación aún pendiente.
- No generar token definitivo hasta resolver publicación y verificar renovación. No se ha certificado automatización ni modificado ETL en esta etapa.

## Marca OAuth — avance posterior
- Página principal y dominio juliopez.github.io registrados sin error visible; publicación sigue deshabilitada según operador.
- Propietario autorizó páginas independientes frontend-v2/privacidad.html (cb19d45) y frontend-v2/condiciones.html (42eddd1), sin modificar frontend principal ni contratar servicios.
- Pendiente comprobar despliegue Pages, registrar ambas URL en marca, guardar y comprobar publicación. No se acredita todavía aceptación de Google, renovación de token ni reemplazo de secreto.

## OAuth en producción — 01/12/2026 09:53 Chile
- Captura 09:52 confirma cambios de marca guardados y botón Publicar app habilitado tras incorporar las páginas de privacidad y condiciones.
- Captura 09:53 confirma estado En producción, usuarios externos, 0 de 100 usuarios OAuth. Se supera la restricción de siete días propia de Testing para nuevos tokens; no implica garantía de renovación indefinida ni verificación de scopes.
- Sin contratación de servicios ni habilitación de facturación observada. Pendiente confirmar reemplazo del secreto expuesto, instalación segura del JSON, autorización local y pruebas de renovación/creación aislada. No repetir rotación diciembre ni modificar ETL.

## Autorización local — 01/12/2026 09:56 Chile
- Operador confirmó reemplazo del secreto expuesto. Instaló JSON cliente con permisos 600 y ejecutó autorizar_rotacion_oauth.py; navegador confirmó fin del flujo.
- Prueba local: Credenciales guardadas: True; Permisos: 0o600; Token de renovación disponible: True; Renovación exitosa: True (refresh explícito mediante google.auth.transport.requests.Request).
- Evidencia de renovación inmediata, no garantía indefinida. Pendiente creación aislada en carpeta operativa y comprobación de acceso de cuenta de servicio, sin repetir rotación real. No registrar secretos.

## Prueba aislada de creación OAuth — 01/12/2026
Evidencia textual entregada por el operador: Creación mediante OAuth: OK; Lectura y escritura cuenta de servicio: OK; Libro temporal eliminado: OK. Se utilizó un nombre aleatorio PRUEBA_OAUTH_ en la carpeta operativa, escritura y lectura A1 por cuenta de servicio y eliminación mediante propietario. No se modificaron libros MER existentes. Queda acreditada la solución al impedimento de creación por cuota de cuenta de servicio, no la rotación integral. Pendientes: idempotencia ante fallos parciales, calendario 2027, pruebas aisladas del flujo completo e instalación/verificación del timer. No repetir rotación diciembre. Sin contratación de servicios.

## Procedimiento reproducible y estado vigente
OAuth ya configurado: NO repetir asistente ni autorización mensual. Proyecto mercadopublico-inteligencia, marca Observatorio Mercado Público, cliente escritorio Observatorio - Rotacion mensual, público externo En producción, dominio juliopez.github.io, página principal frontend-v2/ y enlaces privacidad.html y condiciones.html bajo esa misma ruta. Solo si se revoca o falla el token, diagnosticar y reautorizar con scripts/autorizar_rotacion_oauth.py. Dependencia google-auth-oauthlib en .venv. Cliente y token en ~/.config/mercadopublico/ con modo 600; no publicar contenido. Validación explícita de refresh y prueba temporal de creación/escritura/eliminación superadas. Costo adicional cero.

## Endurecimiento posterior
- 5491df5: evidencia ETL exigida antes de crear destino; permite continuar si origen ya está en histórico con nombre esperado y destino registrado; verifica ID y tipo del destino remoto antes de cerrar catálogo. Publicado en main, todavía sin pruebas aisladas ni instalación local acreditada.
- Pendiente: recuperación de creación no registrada sin duplicados, pruebas de fallos parciales, calendario 2027 y timer. No ejecutar rotación real para probar.

## Recuperación operativa 01/12
Run nocturno 46550521479: dos lotes de 400 sin errores API, checkpoint final e6fe186a2 y artifact 15449917277; bloqueo por mes atrasado y exportación rechazada. Jornada incompleta. Conciliación manual 10:06 reconoce diciembre y SIN_TRASLADOS/SIN_PUBLICACION/SIN_CAMBIOS_GIT. Exportación manual de noviembre y diciembre con MER_CONCILIACION_PERIODOS=1 e incluir-api: ambas EXPORTACION_V2_VERIFICADA; noviembre 34116 procesos, 166067 OC, 17246 ofertas, 2326 resultados; diciembre cero en las cuatro entidades. Push confirmado 647dc1967. No repetir consultas API ni exportación sin nueva evidencia. Pendiente verificar derivados y Pages; no se acredita cotejo individual de 800 registros. Propietario acotó prevención a OAuth ya probado, calendario 2027 e instalación timer, sin desarrollos adicionales de idempotencia.

## Confirmación frontend 01/12 10:20 Chile
Regeneración manual de derivados noviembre, commit fa255c6ec; verificación remota de búsqueda: procesos 34116, OC 166067, ofertas 17246, resultados 2326. Capturas del operador 10:20 confirman catálogo público actualizado 10:07, noviembre 34116 (9804 licitaciones, 24312 compras ágiles), diciembre visible con cero, total 453646. Recuperación de publicación visible confirmada; no cotejo individual de códigos ni verificación del SHA exacto desplegado. Jornada nocturna incompleta. No repetir recuperación. Pendiente prevención cambio de mes: calendario 2027, instalación timer y tratamiento del cruce nocturno de mes.
