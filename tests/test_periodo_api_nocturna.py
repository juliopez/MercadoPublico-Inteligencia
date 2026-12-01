import datetime as dt
import pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"scripts"))
from periodo_api_nocturna import seleccionar

class Periodo(unittest.TestCase):
    def test_cierre(self):
        for anterior,nuevo,fecha in [("2026-11","2026-12","2026-11-30"),("2026-12","2027-01","2026-12-31")]:
            objetivo=dt.date.fromisoformat(fecha)
            for hoy in (objetivo,objetivo+dt.timedelta(days=1)):
                for rotado in (False,True):
                    cat={"periodos":{anterior:{"tipo":"historico" if rotado else "operativo","estado":"cierre_operativo_pendiente_conciliacion_oficial"}}}
                    if rotado:cat["periodos"][nuevo]={"tipo":"operativo"}
                    self.assertEqual(seleccionar(cat,objetivo,hoy)[0],anterior)
    def test_rechazos(self):
        objetivo=dt.date(2026,12,31)
        cat={"periodos":{"2026-12":{"tipo":"historico","estado":"consolidado"},"2027-01":{"tipo":"operativo"}}}
        with self.assertRaises(ValueError):seleccionar(cat,objetivo,dt.date(2027,1,1))
        with self.assertRaises(ValueError):seleccionar(cat,objetivo,dt.date(2027,1,2))
    def test_normal(self):
        cat={"periodos":{"2026-12":{"tipo":"operativo"}}}
        self.assertEqual(seleccionar(cat,dt.date(2026,12,1),dt.date(2026,12,2))[0],"2026-12")

if __name__=="__main__":unittest.main()
