from pathlib import Path
import unittest
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
URL="https://mcauliffe.test/"
class WebsiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=sync_playwright().start()
        cls.browser=cls.p.chromium.launch()
    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.p.stop()
    def site(self,width=1280,js=True):
        ctx=self.browser.new_context(viewport={"width":width,"height":900},java_script_enabled=js)
        self.addCleanup(ctx.close)
        p=ctx.new_page()
        p.route("https://images.unsplash.com/**",lambda r:r.fulfill(status=200,content_type="image/svg+xml",body='<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800"/>'))
        def serve(r):
            f=ROOT/(r.request.url.removeprefix(URL).split("?")[0] or "index.html")
            types={".html":"text/html",".css":"text/css",".mjs":"text/javascript",".svg":"image/svg+xml"}
            if f.name not in ("index.html","style.css","app.mjs","model.mjs","mark.svg") or not f.is_file():
                r.fulfill(status=404,body="Not found");return
            r.fulfill(status=200,content_type=types[f.suffix],body=f.read_bytes())
        p.route(URL+"**",serve)
        p.goto(URL)
        return p
    def test_budget_and_schedule(self):
        p=self.site()
        self.assertEqual(p.locator("#total").inner_text(),"$29,700")
        p.locator("#start").fill("2028-02-27")
        self.assertIn("2028-03-15",p.locator("#duration").inner_text())
        self.assertEqual(p.locator(".phase").count(),4)
        p.locator("#area").fill("0")
        self.assertTrue(p.locator("#download").is_disabled())
        p.locator("#area").fill("500")
        self.assertEqual(p.locator("#total").inner_text(),"$57,200")
    def test_service_link(self):
        p=self.site()
        p.locator('[data-service="kitchen"]').click()
        self.assertEqual(p.locator("#service").input_value(),"kitchen")
    def test_downloads_and_transfer(self):
        p=self.site()
        with p.expect_download() as d:
            p.locator("#download").click()
        self.assertIn("$29,700",Path(d.value.path()).read_text())
        p.locator("#notes").fill("Replace flooring")
        p.locator("#transfer").click()
        p.locator("#transfer").click()
        val=p.locator("#notes").input_value()
        self.assertIn("Replace flooring",val)
        self.assertEqual(val.count("--- Project plan ---"),1)
        with p.expect_download() as d:
            p.locator("#inquiry-form button").click()
        self.assertIn("not submitted or booked",Path(d.value.path()).read_text())
    def test_responsive_and_fallback(self):
        p=self.site(js=False)
        self.assertTrue(p.locator("#download").is_disabled())
        for w in (320,390,768,1280):
            p=self.site(w)
            self.assertTrue(p.evaluate("document.documentElement.scrollWidth<=innerWidth"),str(w))
    def test_accessibility(self):
        p=self.site()
        p.keyboard.press("Tab");p.keyboard.press("Enter")
        self.assertTrue(p.locator("#main").evaluate("(e)=>e===document.activeElement"))
        p.add_script_tag(path=str(ROOT/"node_modules"/"axe-core"/"axe.min.js"))
        violations=p.evaluate("""async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.map(v=>({id:v.id,targets:v.nodes.map(n=>n.target)}))""")
        self.assertEqual(violations,[])
if __name__=="__main__": unittest.main(verbosity=2)
