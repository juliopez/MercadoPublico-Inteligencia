#!/usr/bin/env python3
"""Compra Ágil MER: lotes incrementales configurables, con control de cola y cuota."""
import datetime as dt,json,os,pathlib,time,urllib.error,urllib.parse,urllib.request
from zoneinfo import ZoneInfo
from adaptar_detalle_compra_agil_mer import adaptar_detalle
from importador_historicos_v2 import SCHEMA
from normalizar_procesos_api_mer import proceso as normalizar_proceso, completar_proceso

ROOT=pathlib.Path(__file__).resolve().parents[1]
STATE=ROOT/"control"/"cola_api_mer.json"
# Variante GitHub Actions; el original Ubuntu NO se modifica.
TARGET_ENV="MER_API_FECHA_OBJETIVO"
TZ=ZoneInfo("America/Santiago")
class LimiteAPI(Exception):
 pass
class IndisponibilidadAPI(Exception):
 pass

_LAST_HTTP=[0.0]
def fetch(url,ticket):
 spacing=float(os.getenv("MER_API_DELAY_SECONDS","10"))
 elapsed=time.monotonic()-_LAST_HTTP[0]
 if elapsed<spacing:time.sleep(spacing-elapsed)
 for attempt in range(3):
  _LAST_HTTP[0]=time.monotonic()
  try:
   return _fetch_once(url,ticket)
  except urllib.error.HTTPError as exc:
   if exc.code not in (429,502,503,504):raise
   if attempt==2:
    if exc.code==429:raise LimiteAPI("HTTP 429 tres veces; reanudar en una hora") from exc
    raise IndisponibilidadAPI("HTTP "+str(exc.code)+" tres veces; reanudar en una hora") from exc
   print("HTTP_"+str(exc.code)+"_REINTENTO",attempt+1,"de 2; espera 10 segundos",flush=True)
   time.sleep(max(10,spacing))
 raise AssertionError("reintentos agotados")

def _fetch_once(url,ticket):
 req=urllib.request.Request(url,headers={"ticket":ticket,"Accept":"application/json","User-Agent":"Observatorio-MER-GHA/2"})
 with urllib.request.urlopen(req,timeout=35) as resp:
  raw=resp.read(2000001)
  if len(raw)>2000000:raise ValueError("respuesta demasiado extensa")
  return json.loads(raw)

def period_ok(obj,code,period):
 p=obj.get("payload")
 if not isinstance(p,dict) or p.get("codigo")!=code:raise ValueError("codigo respuesta incompatible")
 date=str((p.get("fechas") or {}).get("fecha_publicacion") or "")
 if not date.startswith(period):raise ValueError("fecha publicación fuera del mes")
 return p,date

def main():
 import gspread
 from google.oauth2.service_account import Credentials
 now=dt.datetime.now(TZ)
 target=os.getenv(TARGET_ENV,"").strip()
 if not target:raise SystemExit("BLOQUEO: falta fecha objetivo diaria")
 try:target_date=dt.date.fromisoformat(target)
 except ValueError:raise SystemExit("BLOQUEO: fecha objetivo inválida")
 if target_date>now.date() or (now.date()-target_date).days>3:raise SystemExit("BLOQUEO: fecha fuera de ventana")
 if os.getenv("MER_API_RUN_NOW")!="1" and (now.weekday()>4 or now.hour!=20):
  print("SKIP: fuera de las 20 horas America/Santiago");return
 ticket=os.getenv("CHILECOMPRA_TICKET","").strip()
 secret=os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON","").strip()
 credential_path=os.getenv("GOOGLE_APPLICATION_CREDENTIALS","").strip()
 if not ticket or not (secret or (credential_path and pathlib.Path(credential_path).is_file())):raise SystemExit("BLOQUEO: falta ticket API o credencial Google Sheets")
 maximum=int(os.getenv("MER_API_MAX_DETAIL","200"))
 if maximum<1 or maximum>400:raise SystemExit("BLOQUEO: lote fuera de rango 1..400")
 delay=float(os.getenv("MER_API_DELAY_SECONDS","10"))
 if delay<10:raise SystemExit("BLOQUEO: pausa mínima 10 segundos")
 cat=json.loads((ROOT/"config/catalogo_sheets.json").read_text())
 calendar_period=now.strftime("%Y-%m")
 active=[(p,v) for p,v in cat["periodos"].items() if v.get("tipo")=="operativo"]
 if len(active)!=1:raise SystemExit("BLOQUEO: se requiere un único mes operativo en catálogo")
 excepcional=os.getenv("MER_API_CIERRE_EXCEPCIONAL","").strip()
 if os.getenv("MER_API_NOCTURNA_PERIODO_FIJO")=="1":
  from periodo_api_nocturna import seleccionar
  period,dest=seleccionar(cat,target_date,now.date())
  print("PERIODO_NOCTURNO_FIJO",period,dest["tipo"],flush=True)
 elif excepcional:
  if excepcional!=calendar_period or not (cat["periodos"].get(excepcional) or {}).get("estado")=="cierre_operativo_pendiente_conciliacion_oficial":
   raise SystemExit("BLOQUEO: excepción solo mes recién archivado pendiente de conciliación")
  period,dest=excepcional,cat["periodos"][excepcional]
  print("MODO_EXCEPCIONAL_PRECONCILIACION",period,flush=True)
 else:
  period,dest=active[0]
 if period!=target[:7]:raise SystemExit("BLOQUEO: la fecha objetivo no pertenece al mes operativo")
 if period<calendar_period and not excepcional and os.getenv("MER_API_NOCTURNA_PERIODO_FIJO")!="1":raise SystemExit("BLOQUEO: mes operativo atrasado respecto de Santiago")
 if period>calendar_period and not excepcional:
  # Cambio de mes adelantado: no consultar ni poblar noviembre con registros de octubre.
  if os.getenv("MER_API_RUN_NOW")=="1":
   print("BLOQUEO_CONTROLADO: mes operativo futuro "+period+"; primera consulta autorizada a partir de "+period+"-01");return
  raise SystemExit("BLOQUEO: mes operativo futuro")

 creds=(Credentials.from_service_account_info(json.loads(secret),scopes=["https://www.googleapis.com/auth/spreadsheets"]) if secret else Credentials.from_service_account_file(credential_path,scopes=["https://www.googleapis.com/auth/spreadsheets"]))
 book=gspread.authorize(creds).open_by_key(dest["id"])
 names=("Procesos","Ofertas","Resultados")
 sheets={k:book.worksheet(k) for k in names}
 existing={k:sheets[k].get_all_values() for k in names}
 for k in names:
  if not existing[k] or existing[k][0]!=SCHEMA[k]:raise ValueError("Esquema incompatible "+k)
 keys={
  "Procesos":{r[0] for r in existing["Procesos"][1:] if r},
  "Ofertas":{(r[1],r[0]) for r in existing["Ofertas"][1:] if len(r)>1},
  "Resultados":{(r[0],r[1]) for r in existing["Resultados"][1:] if len(r)>1},
 }
 STATE.parent.mkdir(parents=True,exist_ok=True)
 state=json.loads(STATE.read_text()) if STATE.exists() else {"periodos":{}}
 window=state.setdefault("periodos",{}).setdefault(period,{"pagina":1,"consultas":{}})
 # Cursor exclusivo de la jornada, aislado del cursor Ubuntu histórico.
 daily=state.setdefault("jornadas_actions",{}).setdefault(target,{"pagina":1,"consultas":{},"completa":False})
 window=daily
 cache=window["consultas"]
 today=now.date().isoformat()
 if window.get("pausa_hasta","")>now.isoformat():
  print("PAUSA_API_HASTA",window["pausa_hasta"],"sin nuevas consultas");return
 # Reintentar solo fallidos; no repetir detalles ya descargados correctamente.
 follow=sorted([c for c,e in cache.items() if e.get("estado") in ("ERROR","SIN_DATOS") and e.get("proxima_revision","9999")<=now.isoformat()],key=lambda c:(cache[c].get("proxima_revision",""),c))
 candidates=follow[:min(10,maximum)]
 repair_all=os.getenv("MER_API_REPAIR_ALL")=="1"
 if repair_all:
  candidates=[c for c in cache if c in keys["Procesos"]][:20]
 test_code=os.getenv("MER_API_TEST_CODE","").strip()
 if test_code:
  if test_code not in cache or test_code not in keys["Procesos"]:raise SystemExit("BLOQUEO: el código de prueba debe existir en cola y MER")
  candidates=[test_code]
 page=int(window.get("pagina",1))
 date_cursor=target
 if daily.get("completa"):
  print("JORNADA_YA_COMPLETA",target,flush=True);return
 if date_cursor>today:
  print("Sin nuevas fechas publicadas pendientes; revisar seguimientos")
 total_pages=None
 # Recorrer varias páginas de listado sin perder los candidatos no seleccionados.
 # El cursor solamente avanza después de procesar completamente cada página.
 page_batches=[]
 if len(candidates)<maximum and not test_code and not repair_all and date_cursor<=today:
  scanning_page=page
  while len(candidates)<maximum:
   query=urllib.parse.urlencode({"publicado_desde":date_cursor+"T00:00:00","publicado_hasta":date_cursor+"T23:59:59",
           "tamano_pagina":"10","numero_pagina":str(scanning_page),"ordenar_por":"FechaPublicacion"})
   try:listed=fetch("https://api2.mercadopublico.cl/v2/compra-agil?"+query,ticket)
   except LimiteAPI:
    window["pausa_hasta"]=(dt.datetime.now(TZ)+dt.timedelta(hours=1)).isoformat()
    print("STOP HTTP 429 listado, publicar cualquier detalle recuperado")
    break
   except IndisponibilidadAPI as exc:
    window["pausa_hasta"]=(dt.datetime.now(TZ)+dt.timedelta(hours=1)).isoformat()
    print("STOP_API_TRANSITORIA_LISTADO",str(exc),"guardando checkpoint",flush=True)
    break
   except urllib.error.HTTPError:raise
   payload=listed.get("payload") or {}
   if listed.get("success") not in (True,"OK") or not isinstance(payload.get("items"),list):raise ValueError("Listado API incompatible")
   total_pages=int((payload.get("paginacion") or {}).get("total_paginas") or scanning_page)
   listing_codes=[str(i.get("codigo") or "") for i in payload["items"] if isinstance(i,dict)]
   # Guardar exactamente las páginas completas que podremos declarar procesadas.
   needed=[c for c in listing_codes if c.endswith("-COT26") and c not in cache and c not in candidates]
   available=maximum-len(candidates)
   candidates.extend(needed[:available])
   page_batches.append((scanning_page,listing_codes))
   if len(needed)>available or scanning_page>=total_pages or len(candidates)>=maximum:break
   scanning_page+=1
 report={"id_ejecucion":os.getenv("MER_API_RUN_ID",""),"periodo":period,"fecha":today,"consultados":0,"procesos":0,"ofertas":0,"resultados":0,"errores":0,"pagina":page}
 try:
  for code in candidates:
   try:
    raw=fetch("https://api2.mercadopublico.cl/v2/compra-agil/"+urllib.parse.quote(code,safe=""),ticket)
    p,pub=period_ok(raw,code,period)
    result=adaptar_detalle(raw)
    # Aplanar campos oficiales; no escribir objetos en celdas.
    process=normalizar_proceso(p,code,pub,now)
    if code in keys["Procesos"]:
     for i,old_row in enumerate(existing["Procesos"][1:],2):
      if old_row and old_row[0]==code:
       old=dict(zip(SCHEMA["Procesos"],old_row+[""]*len(SCHEMA["Procesos"])))
       merged=completar_proceso(old,process)
       if merged!=old:
        sheets["Procesos"].update(range_name=f"A{i}:P{i}",values=[[str(merged.get(k,"") or "") for k in SCHEMA["Procesos"]]],value_input_option="RAW")
        existing["Procesos"][i-1]=[str(merged.get(k,"") or "") for k in SCHEMA["Procesos"]]
        report["procesos_enriquecidos"]=report.get("procesos_enriquecidos",0)+1
       break
    proposed={
      "Procesos":[process] if code not in keys["Procesos"] else [],
      "Ofertas":[r for r in result["ofertas"] if (r["codigo"],r["id_cotizacion"]) not in keys["Ofertas"]],
      "Resultados":[r for r in result["resultados"] if (r["codigo"],r["id_cotizacion_ganadora"]) not in keys["Resultados"]]
    }
    # Completar únicamente celdas vacías en ofertas y resultados anteriores.
    # Proteger identidades, selección y validaciones ya establecidas.
    for name,newrows,key_fields in (("Ofertas",result["ofertas"],("codigo","id_cotizacion")),
                                    ("Resultados",result["resultados"],("codigo","id_cotizacion_ganadora"))):
     columns=SCHEMA[name]
     oldindex={}
     for row_number,rawrow in enumerate(existing[name][1:],2):
      if not rawrow:continue
      previous=dict(zip(columns,rawrow+[""]*len(columns)))
      oldindex[tuple(previous.get(k,"") for k in key_fields)]=(row_number,previous)
     for fresh in newrows:
      k=tuple(str(fresh.get(field,"") or "") for field in key_fields)
      if k not in oldindex:continue
      row_number,previous=oldindex[k]
      merged=dict(previous)
      for field in columns:
       if field in ("seleccionado","validado","id_cotizacion","codigo","id_cotizacion_ganadora"):continue
       new_value=str(fresh.get(field,"") or "")
       if not merged.get(field) and new_value:merged[field]=new_value
      if merged!=previous:
       sheets[name].update(range_name=f"A{row_number}:{'I' if name=='Ofertas' else 'J'}{row_number}",values=[[str(merged.get(field,"") or "") for field in columns]],value_input_option="RAW")
       existing[name][row_number-1]=[str(merged.get(field,"") or "") for field in columns]
       report[name.lower()+"_enriquecidos"]=report.get(name.lower()+"_enriquecidos",0)+1
    # Se revalidan claves justo antes de insertar: no sobrescribir valores previos.
    for name in names:
     if proposed[name]:
      sheets[name].append_rows([[str(r.get(f,"") or "") for f in SCHEMA[name]] for r in proposed[name]],value_input_option="RAW")
      if name=="Procesos":keys[name].update(r["codigo"] for r in proposed[name])
      if name=="Ofertas":keys[name].update((r["codigo"],r["id_cotizacion"]) for r in proposed[name])
      if name=="Resultados":keys[name].update((r["codigo"],r["id_cotizacion_ganadora"]) for r in proposed[name])
      report[name.lower()]+=len(proposed[name])
    # Relectura posterior de claves confirma la escritura.
    for name in names:
     if proposed[name]:
      rows=sheets[name].get_all_values()[1:]
      real={r[0] for r in rows if r} if name=="Procesos" else {(r[1],r[0]) for r in rows if len(r)>1} if name=="Ofertas" else {(r[0],r[1]) for r in rows if len(r)>1}
      for r in proposed[name]:
       k=r["codigo"] if name=="Procesos" else (r["codigo"],r["id_cotizacion"] if name=="Ofertas" else r["id_cotizacion_ganadora"])
       if k not in real:raise RuntimeError("Verificación de escritura fallida "+name)
    # Selección API no acredita resultado jurídico definitivo.
    status="EN_SEGUIMIENTO"
    cache[code]={"estado":status,"ultima_consulta":today,"proxima_revision":(now.date()+dt.timedelta(days=3)).isoformat(), "intentos":0}
    report["consultados"]+=1
   except LimiteAPI as exc:
    reanudar=(dt.datetime.now(TZ)+dt.timedelta(hours=1)).isoformat()
    cache[code]={"estado":"ERROR","ultima_consulta":today,"proxima_revision":reanudar,"intentos":int(cache.get(code,{}).get("intentos",0))+1,"error":"HTTP 429 x3"}
    report["errores"]+=1
    window["pausa_hasta"]=reanudar
    report["limite_429"]=True
    report["reintentar_desde"]=reanudar
    print("STOP_HTTP_429_TRES_RESPUESTAS; publicando avance parcial")
    break
   except urllib.error.HTTPError as exc:
    wait=1
    cache[code]={"estado":"ERROR","ultima_consulta":today,"proxima_revision":(now.date()+dt.timedelta(days=wait)).isoformat(),"intentos":int(cache.get(code,{}).get("intentos",0))+1,"error":"HTTP "+str(exc.code)}
    report["errores"]+=1

   except Exception as exc:
    cache[code]={"estado":"ERROR","ultima_consulta":today,"proxima_revision":(now.date()+dt.timedelta(days=1 if type(exc).__name__=="APIError" else 2)).isoformat(),"intentos":int(cache.get(code,{}).get("intentos",0))+1,"error":type(exc).__name__}
    report["errores"]+=1
 finally:
  if not test_code and not repair_all and page_batches and total_pages:
   # No pasar página hasta que todas las cotizaciones estén confirmadas en la cola.
   # Los códigos fallidos también se guardan en cola como ERROR para reintentar.
   for number,codes in page_batches:
    if all(not code.endswith("-COT26") or code in cache for code in codes):
     if number<total_pages:window["pagina"]=number+1
     else:
      window["pagina"]=1
      if not report.get("errores") and not window.get("pausa_hasta") and not any(v.get("estado") in ("ERROR","SIN_DATOS") for v in cache.values()):
       if dt.datetime.now(TZ).date()>target_date:
        window["completa"]=True
       else:
        window["preliminar"]=True
       window["fecha_cursor"]=date_cursor
    else:break
  report["fecha_objetivo"]=target
  report["jornada_completa"]=bool(daily.get("completa"))
  STATE.write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
  pathlib.Path(os.environ.get("GITHUB_STEP_SUMMARY","/tmp/mer_summary")).write_text("MER API: "+json.dumps(report,ensure_ascii=False)+"\n")
  pathlib.Path("control/ultimo_reporte_api_mer.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
  print(json.dumps(report,ensure_ascii=False))
if __name__=="__main__":main()
