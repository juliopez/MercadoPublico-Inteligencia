# Runbook — recuperación de cambio de mes
Validado parcialmente con el incidente 01/12/2026. Aplicar al próximo cierre sustituyendo los períodos; no repetir acciones ya completadas. Costo cero. No cambiar cron, ETL ni workflows durante la recuperación sin autorización. Referencia: [incidente y evidencias](INCIDENTE_ROTACION_2026-12-01.md).

## 1. Diagnóstico
Desde el repositorio Ubuntu:
```bash
systemctl --user status mercadopublico-rotacion.timer mercadopublico-rotacion.service
journalctl --user -u mercadopublico-rotacion.service -n 80 --no-pager
git pull --ff-only origin main
gh run list --limit 30 --json databaseId,workflowName,createdAt,status,conclusion
```
Revisar config/catalogo_sheets.json y Drive: exactamente un operativo vigente, anterior histórico en carpeta correcta. Revisar logs/conciliacion_mer_0900.log y logs nocturnos Actions. No confundir fallo de exportación con pérdida de datos. Si el servicio ya completó rotación, saltar paso 2.

## 2. Recuperar rotación
Si falla creación 403 por cuota de cuenta de servicio, comprobar OAuth propietario ya configurado (cliente y token en ~/.config/mercadopublico/, permisos 600). No volver a configurar Google Cloud salvo necesidad comprobada. Si falla renovación, diagnosticar y ejecutar .venv/bin/python scripts/autorizar_rotacion_oauth.py solo si procede. Verificar calendario del nuevo año y evidencia ETL de cierre. Buscar primero libro destino existente en Drive; no crear duplicados. Si falta y creación automática sigue fallando, crear con propietario en carpeta operativa, seis hojas y encabezados exactos según SCHEMA del código, verificar acceso de servicio y registrar ID en catálogo conforme al procedimiento del incidente. No alterar históricos ya cerrados. Sincronizar local antes de iniciar:
```bash
git pull --ff-only origin main
systemctl --user start mercadopublico-rotacion.service
journalctl --user -u mercadopublico-rotacion.service -n 80 --no-pager
```
Exigir ROTACION_OPERATIVA_CONFIRMADA o comprobar rotación ya completada contra Drive y catálogo. No forzar guardas ni repetir una rotación exitosa.

## 3. Conciliación y noche
Si conciliación 09:00 falló y no hay otra ejecución activa:
```bash
bash scripts/ubuntu_conciliar_mer_0900_aislado.sh
```
SIN_TRASLADOS y SIN_CAMBIOS_GIT son válidos con operativo vacío. Auditar run nocturno, checkpoints y artifact. No relanzar consultas ya efectuadas; jornada incompleta no significa pérdida de lotes. Si exportación nocturna falló por cruce de mes, continuar al paso 4.

## 4. Recuperar exportación e índices
Solo si catálogo/fragmentos/derivados desactualizados. Verificar ausencia de procesos concurrentes y árbol Git limpio (incluido staging); no descartar cambios. Ejemplo para enero 2027: ANTERIOR=2026-12 y NUEVO=2027-01. Adaptar al incidente. Exportador lee Sheets, no escribe. Ejecutar en repositorio Ubuntu:
```bash
(
set -e
ANTERIOR=2026-12
NUEVO=2027-01
export GOOGLE_APPLICATION_CREDENTIALS="$HOME/.config/mercadopublico/servicio-google.json"
export MER_CONCILIACION_PERIODOS=1
test -z "$(git status --porcelain --untracked-files=no)"
git pull --ff-only origin main
for periodo in "$ANTERIOR" "$NUEVO"; do
  .venv/bin/python scripts/exportar_mer_operativo_v2.py --periodo "$periodo" --aplicar --incluir-api
  for entidad in procesos ordenescompra ofertas resultados; do
    .venv/bin/python scripts/indexar_busqueda_frontend_v2.py --periodo "$periodo" --entidad "$entidad"
    .venv/bin/python scripts/generar_perfiles_v2.py --periodo "$periodo" --entidad "$entidad"
    .venv/bin/python scripts/generar_analitica_v2.py --periodo "$periodo" --entidad "$entidad"
  done
  .venv/bin/python scripts/indexar_relaciones_frontend_v2.py --periodo "$periodo"
  .venv/bin/python scripts/indexar_relaciones_procesos_v2.py --periodo "$periodo"
done
git add frontend-v2/data/
git diff --cached --check
if ! git diff --cached --quiet; then
  git commit -m "data(v2): recuperar exportacion y derivados cambio de mes"
  git push origin main
fi
)
```
Esta secuencia combina los dos comandos exitosos del 01/12; no ha sido ejecutada como bloque único. No ejecutar si solo falta Pages: verificar workflow de despliegue y recuperar únicamente esa etapa. Si push falla por concurrencia, detener y revisar, no force push.

## 5. Cierre
Comparar catálogo, fragmentos, analítica, perfiles e índices de ambos períodos. Revisar Actions y Pages, abrir https://juliopez.github.io/MercadoPublico-Inteligencia/ y confirmar fecha y conteos. Registrar evidencia, commits, errores y pendientes en continuidad. No confundir publicación visible con cotejo individual de registros ni con jornada completa.

## Pendientes preventivos al 01/12
OAuth creación y renovación probadas; calendario 2027, instalación efectiva del timer y tratamiento de cruce nocturno pendientes. No declarar automatización integral validada. No ampliar desarrollos excepcionales sin autorización del propietario.
