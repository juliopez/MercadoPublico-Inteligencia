"""Selector puro para la jornada nocturna, sin acceso a Sheets."""
import datetime as dt

def seleccionar(cat, objetivo, hoy):
    if (hoy-objetivo).days not in (0, 1):
        raise ValueError("Jornada nocturna fuera de ventana")
    periodo=objetivo.strftime("%Y-%m")
    siguiente=(objetivo.replace(day=28)+dt.timedelta(days=4)).replace(day=1).strftime("%Y-%m")
    activos=[p for p,v in cat["periodos"].items() if v.get("tipo")=="operativo"]
    if len(activos)!=1:
        raise ValueError("Se requiere un único operativo")
    destino=cat["periodos"].get(periodo)
    if not destino:
        raise ValueError("Período objetivo no registrado")
    if activos[0]==periodo and destino["tipo"]=="operativo":
        return periodo,destino
    if activos[0]==siguiente and destino["tipo"]=="historico" and destino.get("estado")=="cierre_operativo_pendiente_conciliacion_oficial":
        return periodo,destino
    raise ValueError("Período nocturno no autorizado")
