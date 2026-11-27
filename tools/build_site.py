"""Assemble the standalone AACN explorer page (same pattern as the NSSRN repo).
usage: python3 build_site.py NSSRN_INDEX PAGE_HTML DATA_CSV OUT_DIR"""
import sys, re, pathlib
nssrn, page, csvp, out = sys.argv[1:5]
src = pathlib.Path(nssrn).read_text()
head = src[:src.index('<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script>')]
head = re.sub(r'<title>.*?</title>', '<title>AACN Program Explorer</title>', head, flags=re.S)
head = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Explore AACN annual survey data, 2002-2025: enrollment, graduates, programs and applications turned away in entry-level BSN, RN-to-BSN, master\'s, DNP and PhD nursing programs.">', head, flags=re.S)
head = head.replace('.nx-page{', '.ax-page{').replace('.nx-foot{', '.ax-pagefoot{')
shim = r'''<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script>
<script>
(function(){
  const DEF = {measure:'enrollment', scale:'lin'};
  let params = JSON.parse(JSON.stringify(DEF));
  const calcs = {}, draws = {}, ons = [];
  let rows = null, ready = false;
  function parse(t){
    const recs = []; let rec = [], f = '', q = false;
    for (let i = 0; i < t.length; i++) {
      const c = t[i];
      if (q) { if (c === '"') { if (t[i+1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
      else if (c === '"') q = true;
      else if (c === ',') { rec.push(f); f = ''; }
      else if (c === '\n') { rec.push(f); recs.push(rec); rec = []; f = ''; }
      else if (c !== '\r') f += c;
    }
    if (f !== '' || rec.length) { rec.push(f); recs.push(rec); }
    const h = recs.shift();
    return recs.filter(r => r.length === h.length).map(r => { const o = {}; h.forEach((k, i) => o[k] = r[i]); return o; });
  }
  function data(id){
    if (id === 'aacn') return rows ? {status:'ok', data:rows} : {status:'loading', data:[]};
    const c = calcs[id]; if (!c) return {status:'missing', data:[]};
    if (!rows) return {status:'loading', data:null};
    const key = JSON.stringify(params);
    if (!c._cache || c._key !== key) { c._cache = c.fn(rows); c._key = key; }
    return {status:'ok', data:c._cache};
  }
  function runDraw(n){ document.querySelectorAll('[data-draw="'+n+'"]').forEach(el => { try { draws[n](el); } catch (e) { console.error(n, e); } }); }
  function rerun(){ if (!ready) return; ons.forEach(f => { try { f(); } catch (e) { console.error(e); } }); for (const n in draws) runDraw(n); }
  window.dash = {
    colors: ['#257de0','#f47230','#00b894','#f2a600','#e2508f','#0aac23','#7a5cf0','#ec4647'],
    params: () => JSON.parse(JSON.stringify(params)),
    setParams: (o) => { for (const k in o) { if (o[k] == null) { if (k in DEF) params[k] = DEF[k]; else delete params[k]; } else params[k] = o[k]; } rerun(); },
    resetParams: () => { params = JSON.parse(JSON.stringify(DEF)); rerun(); },
    calc: (id, o) => { calcs[id] = o; }, data,
    draw: (n, f) => { if (f) draws[n] = f; else runDraw(n); },
    onData: (f) => { ons.push(f); }, setLink: () => {}
  };
  window.addEventListener('DOMContentLoaded', () => {
    rows = parse(document.getElementById('aacn-data').textContent.trim() + '\n');
    ready = true; rerun();
    let w = 0; const ro = new ResizeObserver(() => { const nw = document.body.clientWidth; if (nw !== w) { w = nw; runDraw('chart'); } });
    ro.observe(document.body);
  });
})();
</script>
'''
body = pathlib.Path(page).read_text()
foot = '''<p class="ax-pagefoot">Data: American Association of Colleges of Nursing (AACN) annual survey of baccalaureate and graduate nursing programs, as published in AACN <a href="https://www.aacnnursing.org/about-aacn/annual-reports">annual reports</a>, Highlights one-pagers, press releases and fact sheets, fall 2002–2025. Totals cover responding schools only. Hollow points and italic values are estimates or chart-read values, explained in the notes under the table. Companion to the <a href="https://jonwebah.github.io/nssrn-survey-explorer/">RN Survey Explorer</a>.</p>'''
csv = pathlib.Path(csvp).read_text().strip()
assert '</script' not in csv.lower()
html = head + shim + '</head><body>\n<main class="ax-page">\n' + body + '\n' + foot + '\n</main>\n<script type="text/csv" id="aacn-data">' + csv + '\n</script>\n</body></html>\n'
o = pathlib.Path(out); o.mkdir(parents=True, exist_ok=True)
(o / 'index.html').write_text(html)
(o / 'data').mkdir(exist_ok=True)
(o / 'data' / 'aacn_national.csv').write_text(csv + '\n')
print(len(html))
