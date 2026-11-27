import csv
rows=[]
def add(metric, program, y, v, q, src):
    rows.append(dict(year=y, program=program, metric=metric, value=v, quality=q, source=src))
AR={2006:'2007 AACN Annual Report (fall 2006 survey)',2007:'2008 AACN Annual Report (fall 2007 survey)',2008:'2009 AACN Annual Report (fall 2008 survey)',2009:'2010 AACN Annual Report (fall 2009 survey)',2010:'2011 AACN Annual Report (fall 2010 survey)',2011:'2012 AACN Annual Report (fall 2011 survey)',2012:'2013 AACN Annual Report (fall 2012 survey)',2013:'2014 AACN Annual Report (fall 2013 survey)',2014:'2015 AACN Annual Report (fall 2014 survey)',2016:'2017 AACN Annual Report (fall 2016 survey)',2017:'2018 AACN Annual Report (fall 2017 survey)',2018:'2019 AACN Annual Report (fall 2018 survey)',2019:'2020 AACN Annual Report (fall 2019 survey)',2020:'2021 AACN Annual Report (fall 2020 survey)',2021:'2022 AACN Annual Report (fall 2021 survey)',2022:'Highlights from AACN 2022 Annual Survey',2023:'Highlights from AACN 2023 Annual Survey',2024:'Highlights from AACN 2024 Annual Survey',2025:'AACN press release, May 7 2026'}
PR=['Entry-level BSN','RN-to-BSN',"Master's",'PhD','DNP']
N=None
# year: (enroll entry, rn, msn, phd, dnp), (grads entry, rn, msn, phd, dnp), (programs ...), schools, rate
T={
2006:((133578,46549,56028,3927,N),(37851,13232,13470,437,N),(N,)*5,628,87.0),
2007:((141735,N,62451,3982,1874),(N,)*5,(N,)*5,645,86.0),
2008:((145845,55562,69565,3976,3416),(45339,16802,17247,555,362),(N,)*5,663,87.0),
2009:((151378,63155,77146,4177,5165),(47121,19606,19063,567,660),(N,)*5,683,87.7),
2010:((161540,77259,86746,4611,7034),(51039,22531,21730,533,1282),(N,)*5,706,88.1),
2011:((169125,89975,94480,4907,9094),(52922,27845,24311,601,1595),(N,)*5,733,87.5),
2012:((174644,102302,101616,5110,11575),(56657,34623,27855,620,1858),(N,)*5,742,86.9),
2013:((180942,118176,108490,5145,14688),(60188,40218,30664,628,2443),(N,)*5,776,90.0),
2014:((189729,130345,113788,5290,18352),(63857,47777,33250,743,3065),(N,)*5,816,88.6),
2016:((201517,137285,128644,4912,25289),(68015,60837,40305,755,4855),(N,747,N,134,303),874,89.2),
2017:((211450,133494,134777,4632,29093),(71025,62725,43520,796,6090),(770,739,598,138,344),896,88.8),
2018:((223846,139587,142551,4698,32678),(74244,66530,46622,802,7039),(782,777,602,143,354),909,88.9),
2019:((237544,135802,146403,4568,36069),(78394,66265,49895,804,7944),(793,722,618,146,367),933,90.7),
2020:((251145,132440,152341,4626,39530),(82380,69203,51386,760,9158),(778,776,608,147,377),956,92.4),
2021:((256578,118911,145565,4476,40834),(87889,67805,52824,733,10086),(830,781,637,149,407),964,91.2),
2022:((254630,98734,131524,4381,41021),(91428,61764,52121,713,11149),(844,747,659,149,426),974,90.6),
2023:((255455,88960,130348,4244,41831),(91654,52803,50127,742,11718),(858,706,656,151,433),975,90.1),
2024:((267889,90369,136476,4223,42767),(91541,52220,50157,725,12336),(869,681,655,149,439),964,89.4),
2025:((283303,92447,146718,4077,44976),(N,)*5,(893,701,669,N,452),998,89.5),
}
for y,(en,gr,pg,sc,rt) in T.items():
    for metric,vals in (('enrollment',en),('graduates',gr),('programs',pg)):
        for p,v in zip(PR,vals):
            if v is None: continue
            src=AR[y]
            if metric=='programs' and y==2025 and p=='RN-to-BSN': src='AACN Degree Completion fact sheet, May 2026'
            add(metric,p,y,v,'V',src)
    add('schools','Responding schools',y,sc,'V',AR[y]); add('response_rate','Responding schools',y,rt,'V',AR[y])
add('enrollment','RN-to-BSN',2002,30684,'V','AACN press releases (2022, 2024)')
add('enrollment','RN-to-BSN',2003,31215,'V','AACN RN-to-BSN Expectations white paper, citing AACN 2004 survey')
add('enrollment','DNP',2003,70,'V','AACN press release, May 7 2026')
for p,v in (('PhD',3439),): add('enrollment',p,2004,v,'V','2005 AACN Annual Report (fall 2004 survey)')
add('enrollment','PhD',2005,3661,'V','2006 AACN Annual Report (fall 2005 survey)')
# yearly % change, same schools
R='AACN press release or annual report for that survey year'
pc={'Entry-level BSN':{2004:14.1,2005:9.6,2014:4.2,2017:4.3,2020:5.6,2021:3.3,2022:-1.4,2023:0.3,2024:4.9,2025:7.6,2019:5.1},
    'RN-to-BSN':{2004:6.2,2005:8.3,2006:14.8,2007:11.5,2011:13.4,2012:15.5,2013:15.2,2014:10.4,2017:-2.0,2019:-3.8,2020:-2.6,2021:-9.6,2022:-16.9,2023:-9.9,2024:1.6,2025:2.0},
    "Master's":{2004:13.7,2005:6.6,2006:18.1,2007:11.7,2014:6.6,2017:5.2,2019:2.4,2020:4.1,2022:-9.4,2023:-0.9,2024:4.8,2025:6.8},
    'DNP':{2014:26.2,2017:15.0,2019:10.3,2021:4.0,2022:0.6,2023:2.0,2024:2.2,2025:5.9},
    'PhD':{2004:7.3,2005:6.5,2007:0.9,2019:-2.4,2021:-0.7,2022:-4.1,2023:-3.1,2024:-0.5,2025:-3.05}}
for p,d in pc.items():
    for y,v in d.items(): add('pct_change',p,y,v,'V',R)
for y,v in ((2016,3.6),(2018,5.7)): add('pct_change','Entry-level BSN',y,v,'C','Chart in AACN May 2026 release (years inferred)')
# turned away
for y,v in zip(range(2011,2021),[58327,58114,57994,50681,47341,50598,56397,60085,67785,66274]):
    add('turned_away','Entry-level BSN',y,v,'V','Chart in 2021 AACN Annual Report')
TA={2022:(66261,1239,5907,201,4583,'AACN press release, May 2023'),2023:(55111,703,5491,236,4225,'AACN press release, April 2024'),2024:(65398,1530,7603,265,5366,'AACN press release, June 2025'),2025:(75255,1066,6496,500,9859,'AACN press release, May 7 2026')}
for y,(*vals,src) in TA.items():
    for p,v in zip(PR,vals): add('turned_away',p,y,v,'V',src)
rows.sort(key=lambda r:(r['metric'],r['program'],r['year']))
with open('aacn_national_v3.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['year','program','metric','value','quality','source']); w.writeheader(); w.writerows(rows)
print(len(rows))
import collections
print(sorted(r['year'] for r in rows if r['metric']=='enrollment' and r['program']=='RN-to-BSN'))
