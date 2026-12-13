import json
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color, HexColor
from pypdf import PdfReader, PdfWriter
F=json.load(open('fields.json')); W,H=595.2756,841.8898; k=0.75
c=canvas.Canvas('fields.pdf',pagesize=(W,H)); paper=HexColor('#F7F5F2'); white=HexColor('#FFFFFF')
for pg in range(8):
  for f in [f for f in F if f['p']==pg]:
    x=f['x']*k; w=f['w']*k; h=f['h']*k; y=H-(f['y']*k)-h
    if f['t']=='check':
      c.acroForm.checkbox(name=f['n'],x=x+.6,y=y+.6,size=w-1.2,buttonStyle='check',borderWidth=0,fillColor=white,borderColor=white,textColor=HexColor('#0B0F19'),forceBorder=False)
    else:
      office=f['n'].startswith('off_')
      fl='multiline' if f['t']=='multi' else ''
      c.acroForm.textfield(name=f['n'],x=x+1,y=y+1.2,width=w-2,height=h-2.2,borderWidth=0,fillColor=white if office else paper,borderColor=paper,textColor=HexColor('#0B0F19'),fontName='Helvetica',fontSize=0 if fl else 10,fieldFlags=fl,forceBorder=False)
  c.showPage()
c.save()
d=PdfReader('design.pdf'); w=PdfWriter(clone_from='fields.pdf')
for i,p in enumerate(w.pages): p.merge_page(d.pages[i],over=False)
w.set_need_appearances_writer(True)
w.add_metadata({'/Title':'ZARQ Academy registration pack','/Author':'ZARQ (PTY) LTD','/Subject':'Learner application, consent, terms, privacy and code of conduct'})
w.write('ZARQ-Academy-registration-pack.pdf')
r=PdfReader('ZARQ-Academy-registration-pack.pdf');print(len(r.pages),len(r.get_fields()))
