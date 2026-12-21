from pathlib import Path
import sys,csv,textwrap,re,html
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as m
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4,landscape
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from PIL import Image
sys.path.append(str(Path.home()/'anaconda3/lib/python3.11/site-packages'))
from bs4 import BeautifulSoup
from pypdf import PdfReader,PdfWriter
for name,file in [('Body','Arial Unicode'),('Bold','Arial Bold')]:m.registerFont(TTFont(name,'/System/Library/Fonts/Supplemental/'+file+'.ttf'))
c=Canvas('Report.pdf',pagesize=A4);c.setTitle('Immigration and neighbourhoods in Hong Kong | Zichen Tian')
n=0;heading='#000000';header='#cce7fa';stripe='#eff7ff';navy='#183648';y=0
def put(x,y,s,size=9,font='Body',color=navy):
 c.setFillColor(color);c.setFont(font,size);c.drawString(x,y,str(s))
def page(wide=False):
 global n,y,W,H,L
 if n:c.showPage()
 n+=1;W,H=landscape(A4) if wide else A4;c.setPageSize((W,H));L=W-72
 put(36,H-26,'DSAN 5000    /    ZICHEN TIAN',8,'Bold',heading);put(W-215,H-26,label,8,'Bold',heading)
 c.setStrokeColor('#bdd7eb');c.line(36,H-34,W-36,H-34);put(36,21,'HONG KONG     /     IMMIGRATION AND NEIGHBOURHOODS',7,'Bold',heading);put(W-55,21,n)
 y=H-49
def need(h):
 if y-h<38:page()
def para(s,z=10,b=False):
 global y
 if not s:return
 p=Paragraph(html.escape(s),ParagraphStyle('p',fontName='Bold' if b else 'Body',fontSize=z,leading=z*1.38,textColor=heading if b else navy))
 h=p.wrap(L,9999)[1];need(h+(37 if b else 0));y-=h;p.drawOn(c,36,y);y-=7
def table(rows):
 global y
 if not rows:return
 cols=max(map(len,rows))
 for j in range(0,cols,7):
  subset=[r[j:j+7] for r in rows];w=L/min(7,cols-j)
  for i,r in enumerate(subset):
   cells=[textwrap.wrap(v,max(6,int(w/4.3))) for v in r];h=max([1]+[len(v) for v in cells])*10+5
   need(h);c.setFillColor(header if not i else stripe if i%2 else '#ffffff');c.rect(36,y-h,L,h,fill=1,stroke=0)
   for k,v in enumerate(cells):
    for a,t in enumerate(v):put(38+w*k,y-10-10*a,t,7,'Body',navy if i else heading)
   y-=h
  y-=8
paths=['index.html','report/report.html'] + ['technical-details/data-collection/DSAN_5000_final_data_collection.html', 'technical-details/data-cleaning/DSAN_5000_final_project_data_cleaning.html', 'technical-details/eda/DSAN_5000_final_EDA.html', 'technical-details/unsupervised-learning/DSAN_5000_final_unsupervised.html', 'technical-details/supervised-learning/DSAN_5000_final_supervised.html']
for idx,f in enumerate(paths):
 p=Path('_site')/f;doc=BeautifulSoup(p.read_text(),'html.parser').main
 label=['01   HOME','02   REPORT','03   DATA COLLECTION','04   DATA CLEANING','05   EXPLORATORY ANALYSIS','06   UNSUPERVISED LEARNING','07   SUPERVISED LEARNING'][idx]
 page();c.bookmarkPage(str(idx));c.addOutlineEntry(label,str(idx))
 for tag in doc.select('span[data-cites="draft"]'):tag.string='[1]'
 for a in doc.select('a.anchorjs-link,script,style,button'):a.decompose()
 for e in doc.select('h1,h2,h3,h4,p,li,img,pre,table,figcaption,.csl-entry'):
  if e.find_parent(['pre','table','li','figcaption']) and e.name!='img':continue
  s=' '.join(e.get_text(' ',strip=True).split())
  if e.name=='img':
   src=p.parent/e['src'];a,b=Image.open(src).size;w=min(L,590*a/b);h=w*b/a;need(h);y-=h;c.drawImage(str(src),36+(L-w)/2,y,w,h);y-=9
  elif e.name=='pre':
   for line in e.get_text().splitlines():
    for v in textwrap.wrap(line.expandtabs(),111,replace_whitespace=False,drop_whitespace=False) or ['']:
     need(10);y-=10;put(38,y,v,7.6,'Courier','#254d62')
   y-=7
  elif e.name=='table':table([[a.get_text(' ',strip=True) for a in r.select('th,td')] for r in e.select('tr')])
  elif e.name.startswith('h'):para(s,18 if e.name=='h1' else 13,True)
  else:para(s,9 if e.name=='figcaption' else 10)
para('[1] ChatGPT (2026). See the project LLM usage log for the editing and code support record.',8)
c.save()
def read(f):
 with open('data/processed-data/'+f+'.csv',encoding='utf-8-sig') as file:return list(csv.reader(file))[1:]
rows=read('admission_schemes_annual_clean');areas=read('census_analysis_features')
assert len(areas)==452
c=Canvas('Appendix.pdf');n0=n;n=0;label='A    /    ANNUAL APPLICATIONS';page();n+=n0
para('Appendix A   /   Admission schemes',18,True)
para('Hong Kong Immigration Department. Counts refer to applications. The 2022 Top Talent Pass figures cover 28–31 December only.')
table([['Scheme','Year','Received','Approved']]+[r[:4] for r in rows])
for block,indices,headers in [('B',[0,1,2,3,4,5,6,7,8,19],['ID','District','Area','People','Income','Rent','Labour','Birth','Outside HK','Degree']),('C',[0,2]+list(range(9,19)),['ID','Area','Under 15','15–24','25–44','45–64','65+','Public','Subsidised','Private','Non-dom.','Temporary'])]:
 label=block+'    /    2021 POPULATION CENSUS'
 for start in range(0,452,29):
  page(True);put(36,y-9,'Appendix '+block+'    /    '+('Income and population' if block=='B' else 'Age and housing')+'     ·     Areas '+str(start+1)+'–'+str(min(start+29,452)),14,'Bold',heading);y-=28
  lines=['Income and rent are monthly household medians in HKD. Labour = labour force participation. Birth = born in mainland China, Macao or Taiwan.','Outside HK = lived outside Hong Kong five years earlier. Degree = degree-course attendance, age 15+. Shares in %. Dash = missing.'] if block=='B' else ['Population shares in %. Housing columns refer to public rental, subsidised ownership, private permanent, non-domestic and temporary housing.','Match the area ID to Appendix B. Values are rounded to two decimal places.']
  for l in lines:put(36,y,l,8);y-=12
  widths=[37,95,150,55,67,59,59,58,83,60] if block=='B' else [36,147]+[58]*10
  for i,r in enumerate([headers]+areas[start:start+29]):
   x=36;c.setFillColor(header if not i else stripe if i%2 else '#ffffff');c.rect(x,y-14,sum(widths),14,fill=1,stroke=0)
   for k,j in enumerate(indices):
    t=r[k] if not i else r[j] if j<3 else '—' if not r[j] else format(float(r[j]),',.0f' if j<6 else '.2f')
    size=min(8,8*(widths[k]-5)/max(1,m.stringWidth(t,'Body',8)));put(x+2,y-10,t,size,'Body',navy if i else heading);x+=widths[k]
   y-=14
c.save()
w=PdfWriter();w.append('Report.pdf');w.append('Appendix.pdf',outline_item='Data appendix');w.write('Combined.pdf')
print(n0,n,len(rows))
