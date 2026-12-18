import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from churrasco_planner.core import plan, demo
from churrasco_planner.grafico import grafico_svg
from churrasco_planner.web import PAGE
from churrasco_planner.server import Handler
from http.server import ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(__file__), "..")


class Core(unittest.TestCase):
    def test_demo_totals(self):
        r = demo()
        self.assertEqual(r["guests"], 12)
        self.assertAlmostEqual(sum(c["kg"] for c in r["cuts"]), r["total_meat_kg"], delta=0.05)
        self.assertGreater(r["charcoal_kg"], 0)

    def test_kids_and_vegetarians_reduce_meat(self):
        a = plan({"guests": 10})
        b = plan({"guests": 10, "kids": 4, "vegetarians": 2})
        self.assertLess(b["total_meat_kg"], a["total_meat_kg"])
        self.assertEqual(b["sides"]["veggie_skewers"], 6)
        self.assertIn("veggie_grill_zone", b["safety_warnings"])

    def test_safety_temps(self):
        temps = {c["cut"]: c["safe_temp_c"] for c in demo()["cuts"]}
        self.assertEqual(temps["frango"], 74)
        self.assertGreaterEqual(temps["linguica"], 71)

    def test_timeline_order(self):
        times = [s["time"] for s in demo()["timeline"]]
        self.assertEqual(times, sorted(times))

    def test_validation(self):
        for bad in ({"guests": 0}, {"guests": 5, "kids": 9}, {"appetite": "huge"},
                    {"hours": 99}, {"start": "25:00"}, "nope"):
            with self.assertRaises(ValueError):
                plan(bad)

    def test_grafico_deterministic_and_committed(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        with open(os.path.join(ROOT, "assets", "grafico.svg"), encoding="utf-8") as f:
            self.assertEqual(f.read(), grafico_svg())


class Trilingual(unittest.TestCase):
    def test_same_i18n_keys(self):
        m = re.search(r"const I18N=(\{.*\});", PAGE, re.S)
        i18n = json.loads(m.group(1))
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = [set(i18n[l]) for l in ("en", "pt", "es")]
        self.assertEqual(keys[0], keys[1])
        self.assertEqual(keys[0], keys[2])
        self.assertIn('data-lang="pt"', PAGE)
        self.assertIn("localStorage", PAGE)
        self.assertIn('<html lang="en">', PAGE)

    def test_readmes_link_each_other(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, txt)


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode()

    def test_health_and_demo(self):
        _, body = self.get("/api/health")
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1950", "porta": 19500})
        _, body = self.get("/api/demo")
        self.assertEqual(json.loads(body)["total_meat_kg"], demo()["total_meat_kg"])

    def test_post_plan_and_error(self):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/plan",
            data=json.dumps({"guests": 20, "appetite": "hearty"}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertGreater(json.loads(r.read())["total_meat_kg"], 8)
        bad = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/plan",
            data=b'{"guests":0}', headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as cm:
            urllib.request.urlopen(bad)
        self.assertEqual(cm.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
