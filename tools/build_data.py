import csv, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): runpy.run_path(__import__('os').path.join(__import__('os').path.dirname(__file__), 'build_data_published.py'))
rows=list(csv.DictReader(open('aacn_national_v3.csv')))
def add(metric, program, y, v, q, src):
    rows.append(dict(year=y, program=program, metric=metric, value=v, quality=q, source=src))
# master's counts stated in 2005 and 2006 annual reports
add('enrollment',"Master's",2004,42751,'V','2005 AACN Annual Report (fall 2004 survey)')
add('enrollment',"Master's",2005,44452,'V','2006 AACN Annual Report (fall 2005 survey)')
# RN-to-BSN estimates
e03, e06 = 31215, 46549
f04, f05, f06 = 1.062, 1.083, 1.148
k = (e06/(e03*f04*f05*f06))**(1/3)
v04 = e03*f04*k; v05 = v04*f05*k
assert abs(v05*f06*k - e06) < 0.5
m = (f"Estimate: the 2003 count (31,215) carried forward with AACN's same-school changes for 2004 (+6.2%), 2005 (+8.3%) and 2006 (+14.8%), "
     f"each scaled up by the same {100*(k-1):.1f}% so the chain lands on the published 2006 count (46,549); the extra growth reflects more schools responding.")
add('enrollment','RN-to-BSN',2004,round(v04),'E',m)
add('enrollment','RN-to-BSN',2005,round(v05),'E',m)
add('enrollment','RN-to-BSN',2007,round(46549*1.115),'E',"Estimate: the 2006 count (46,549) increased by AACN's reported +11.5% same-school change for 2007.")
add('enrollment','RN-to-BSN',2015,137285-1316,'E',"Estimate: the 2016 count (137,285) minus the 1,316-student increase AACN reported from 2015 to 2016.")
rows.sort(key=lambda r:(r['metric'],r['program'],int(r['year'])))
with open('aacn_national_v4.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['year','program','metric','value','quality','source']); w.writeheader(); w.writerows(rows)
for r in rows:
    if r['quality']=='E': print(r['year'], r['value'])
print(len(rows), round(100*(k-1),2))
