import json, html
INK='#0B0F19'; ROSE='#8A3B62'; PINK='#FFC8DD'; BLUSH='#FFF1F6'
W=f'font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:22px;color:{INK};'
def p(t): return f'<p style="margin:0 0 14px 0;{W}">{t}</p>'
def h(t): return f'<p style="margin:20px 0 8px 0;font-family:Georgia,\'Times New Roman\',serif;font-size:18px;line-height:24px;color:{INK};">{t}</p>'
def ph(t): return f'<span style="background:#FFF6C7;">[{t}]</span>'
def box(rows, title=None):
    r=''.join(f'<tr><td style="padding:6px 16px 6px 0;font-size:13px;color:#6B6B6B;vertical-align:top;white-space:nowrap;">{a}</td><td style="padding:6px 0;font-size:14px;color:{INK};vertical-align:top;">{b}</td></tr>' for a,b in rows)
    t=f'<div style="font-family:\'Courier New\',monospace;font-size:11px;letter-spacing:2px;color:{ROSE};text-transform:uppercase;padding-bottom:6px;">{title}</div>' if title else ''
    return f'<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;margin:4px 0 18px 0;"><tr><td style="background:{BLUSH};border-left:3px solid {PINK};padding:14px 18px;font-family:Arial,Helvetica,sans-serif;">{t}<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;">{r}</table></td></tr></table>'
def ul(items): return '<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;margin:0 0 14px 0;">'+''.join(f'<tr><td style="padding:2px 10px 2px 0;color:{ROSE};vertical-align:top;{W}">&#8226;</td><td style="padding:2px 0;{W}">{i}</td></tr>' for i in items)+'</table>'
def ol(items): return '<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;margin:0 0 14px 0;">'+''.join(f'<tr><td style="padding:2px 10px 2px 0;color:{ROSE};vertical-align:top;font-family:Georgia,serif;font-size:15px;">{n}.</td><td style="padding:2px 0;{W}">{i}</td></tr>' for n,i in enumerate(items,1))+'</table>'
def a(url,t=None): return f'<a href="{url}" style="color:{ROSE};font-weight:bold;text-decoration:none;">{t or url.replace("https://","")}</a>'
def wrap(b): return f'<div style="{W}max-width:600px;">{b}</div>'

T=[]
T.append(dict(key='quote',name='ZARQ Digital - Quote',sender='lesedi@zarq.co.za',
 subject='Here’s your quote: [project name]',
 body=wrap(
  p(f'Hi {ph("first name")},')+
  p(f'It was great chatting with you about {ph("project, e.g. a website for your salon")}. I’ve put together a quote based on what we discussed, and you’ll find the full breakdown attached.')+
  box([('Project',ph('project name')),('Package',ph('Starter / Standard / Premium')),('Price',ph('R0,000')+' (excl. VAT)'),('Timeline',ph('e.g. 2–3 weeks')+' once we have your deposit and content'),('Included','Two rounds of changes and 14 days of free support after launch')],'At a glance')+
  h('How payment works')+
  ul(['A 50% deposit books your spot and we get started.','The rest is due once everything’s done, before we hand over or go live.','Payment is by EFT, and you’ll get an invoice for every payment.','If you need a domain or hosting, that’s billed separately at cost. I’ll walk you through the options.'])+
  p('This quote is valid for 30 days, so there’s no rush to decide today.')+
  h('Ready when you are')+
  p('Just reply <b>“Let’s go”</b> and I’ll send the deposit invoice and a short checklist to get us started. Want to tweak something first? Tell me and I’ll update the quote.')+
  p('Speak soon,')
 )))
T.append(dict(key='onboarding',name='ZARQ Digital - Welcome & next steps',sender='lesedi@zarq.co.za',
 subject='Welcome aboard! Here’s what happens next with [project name]',
 body=wrap(
  p(f'Hi {ph("first name")},')+
  p(f'Your deposit is in and {ph("project name")} is officially booked. Thank you for trusting ZARQ with it. I’m really looking forward to building this with you.')+
  h('What I need from you')+
  ul(['Your logo, if you have one','The words for each page (stuck? we can help write them)','Photos of your work, products or team','Two or three websites you love, and what you love about them','Your domain login, if you already have a domain'])+
  p(f'If you can send these by {ph("date")}, we’ll stay right on track. Your {ph("e.g. 2–3 week")} timeline starts as soon as your content lands.')+
  h('Here’s how it’ll go')+
  ol(['<b>Scope:</b> we lock in the pages, features and content together.','<b>Design &amp; build:</b> you get a preview link to click around and test.','<b>Your feedback:</b> two rounds of changes are included.','<b>Launch:</b> we go live once the final payment is in, and you get 14 days of free support after that.'])+
  p(f'Questions along the way? Reply here or WhatsApp me on {a("https://wa.me/27730286401","073 028 6401")}. No question is too small.')+
  p('Excited for this,')
 )))
T.append(dict(key='classes',name='ZARQ Academy - Class registration received',sender='info@zarq.co.za',
 subject='You’re on the list for ZARQ’s free coding & robotics classes',
 body=wrap(
  p(f'Hi {ph("parent / guardian name")},')+
  p(f'Thanks for signing {ph("learner name")} up! They’re now on our list for ZARQ’s free coding and robotics classes, and we can’t wait to meet them.')+
  box([('Cost','Free, no catch'),('Ages','5 and up'),('Where','Matatiele and online'),('Equipment','We provide the devices and robotics kits'),('Start date','Being finalised. You’ll be the first to know.')],'The quick version')+
  p(f'Once the dates are set, we’ll send you the schedule and how to confirm {ph("learner name")}’s spot, by email or WhatsApp.')+
  p(f'Until then, come say hi on Instagram at {a("https://www.instagram.com/zarq_sa","@zarq_sa")} for updates, or see what they’ll be learning at {a("https://zarq.co.za/programmes")}.')+
  p('Details changed? Just reply to this email and we’ll update them.')+
  p('See you soon,')
 )))
T.append(dict(key='partner',name='ZARQ - Partnership introduction',sender='lesedi@zarq.co.za',
 subject='Helping young people in Matatiele build real tech skills',
 body=wrap(
  p(f'Hi {ph("name")},')+
  p(f'I’m Lesedi Siyaya, Founder &amp; Director of ZARQ, a tech company based in Matatiele in the Eastern Cape. I’m reaching out because {ph("one line on why this organisation, e.g. your commitment to skills development in the Eastern Cape")}.')+
  p('Here’s the short version of what we do: ZARQ Digital builds websites, apps and digital tools for businesses, and every project helps fund free coding, robotics, AI and web classes for young people in Matatiele and online.')+
  h('Why we’re doing this')+
  p('Talent is everywhere. Access isn’t.')+
  ul(['Youth unemployment in South Africa is 47.4% (Stats SA, QLFS Q2 2026).','Only 13.3% of Eastern Cape households own a computer (Stats SA, Census 2022).'])+
  h('Where you could come in')+
  ul(['<b>Equip a learner</b> with a laptop, or help us build a shared device bank','<b>Fund robotics kits</b> so learners can build and program their own robots','<b>Sponsor a cohort</b>, with the budget scoped together','<b>Connect a learning space</b> with twelve months of internet'])+
  p('In return, you’d get quarterly impact reports, recognition (only with your approval), and real ways for your team to get involved through mentoring and site visits. ZARQ (PTY) LTD is also a Level 1 B-BBEE contributor with 135% procurement recognition.')+
  p(f'I’ve attached our partner pack. Would you be open to a quick 20-minute call {ph("suggest a week, e.g. next week")}? I’d love to hear what matters to your organisation and see where we could work together.')+
  p('Warm regards,')
 )))
json.dump(T,open('templates.json','w'))
SIG={ 'lesedi@zarq.co.za':open('sig-lesedi.html').read(), 'info@zarq.co.za':open('../sig-info.html').read()}
cards=''
for t in T:
    cards+=f'''<div style="background:#fff;border-radius:10px;box-shadow:0 1px 4px #0002;margin:0 0 28px 0;overflow:hidden">
<div style="background:#F4F4F5;padding:12px 24px;font:13px Arial;color:#555;border-bottom:1px solid #e5e5e5"><b style="color:#111">{html.escape(t["name"])}</b><br>From: {t["sender"]}<br>Subject: <b style="color:#111">{html.escape(t["subject"])}</b></div>
<div style="padding:24px">{t["body"]}<br>{SIG[t["sender"]]}</div></div>'''
open('preview.html','w').write(f'<html><head><meta charset="utf-8"></head><body style="margin:0;background:#E9E9EB"><div id="w" style="width:720px;padding:28px">{cards}</div></body></html>')
