"""ZARQ Academy registration pack (formal edition): HTML (A4) -> PDF, then fillable fields overlaid.
Monochrome, institutional layout. The ZARQ Q mark (from public/favicon.svg) is used as a seal."""
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = '/home/user/Zarq-website/public/fonts'
QPATH = open(os.path.join(HERE, 'qpath.txt')).read()
TOTAL = 8
REV = 'Rev. 1 · December 2026'

CSS = """
@font-face{font-family:IS;src:url(file://FONTS/instrument-serif-400.woff2)}
@font-face{font-family:IS;font-style:italic;src:url(file://FONTS/instrument-serif-400-italic.woff2)}
@font-face{font-family:Geist;font-weight:400;src:url(file://FONTS/geist-400.woff2)}
@font-face{font-family:Geist;font-weight:500;src:url(file://FONTS/geist-500.woff2)}
@font-face{font-family:Geist;font-weight:600;src:url(file://FONTS/geist-600.woff2)}
@font-face{font-family:GM;font-weight:400;src:url(file://FONTS/geist-mono-400.woff2)}
@font-face{font-family:GM;font-weight:500;src:url(file://FONTS/geist-mono-500.woff2)}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff}
body{font-family:Geist,Arial,sans-serif;color:#111;font-size:9.2pt;line-height:1.42;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:13mm 17mm 0 17mm;position:relative;overflow:hidden;page-break-after:always;break-after:page}
.page:last-child{page-break-after:auto}

/* letterhead (page 1) */
.lh{display:grid;grid-template-columns:27mm 1fr auto;gap:5mm;align-items:center;padding-bottom:4mm}
.lh .name{font-family:IS;font-size:34pt;line-height:.9;letter-spacing:.06em}
.lh .legal{font-family:GM;font-size:6.8pt;letter-spacing:.12em;text-transform:uppercase;margin-top:2mm;color:#333}
.lh .addr{text-align:right;font-size:7.6pt;line-height:1.55;color:#333}
.rule2{border-top:1.6pt solid #111;border-bottom:.5pt solid #D98E93;height:1.4mm;margin-bottom:6mm}

/* running header (other pages) */
.rh{display:flex;align-items:center;gap:3mm;border-bottom:.6pt solid #111;padding-bottom:2.6mm;margin-bottom:5mm}
.rh .t{font-family:IS;font-size:14pt;letter-spacing:.05em;line-height:1}
.rh .s{font-family:GM;font-size:6.6pt;letter-spacing:.14em;text-transform:uppercase;color:#444;margin-left:auto;text-align:right;line-height:1.5}

.formno{font-family:GM;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:#444}
h1{font-family:IS;font-weight:400;font-size:27pt;line-height:1.05;margin:1.5mm 0 2.5mm}
h2{font-family:IS;font-weight:400;font-size:20pt;line-height:1.05;margin:1mm 0 1.5mm}
.intro{color:#333;margin-bottom:3mm;max-width:160mm}
.part{display:flex;align-items:baseline;gap:3mm;margin:4.4mm 0 1.8mm;font-family:GM;font-size:7.4pt;letter-spacing:.14em;text-transform:uppercase}
.part b{font-weight:500;border:.6pt solid #111;padding:.3mm 1.5mm;background:#DAD5EC}
.small{font-size:8pt}
.muted{color:#555}
p{margin:0 0 2mm}

/* ruled form grid */
.frm{border-top:.6pt solid #111;border-left:.6pt solid #111}
.r{display:flex}
.c{flex:1;min-width:0;border-right:.6pt solid #111;border-bottom:.6pt solid #111;padding:1.2mm 1.8mm 0 1.8mm;display:flex;flex-direction:column}
.lab{font-size:6.9pt;color:#333;letter-spacing:.01em;line-height:1.2}
.lab .h{color:#777}
.in{height:6.2mm;margin:0 -1.8mm}
.sig .in{height:10mm}
.checks{display:flex;flex-wrap:wrap;gap:1.4mm 5mm;padding:1.4mm 0 1.8mm}
.checks.col{flex-direction:column;gap:1.8mm}
.ck{display:flex;align-items:flex-start;gap:2mm;font-size:8.6pt;line-height:1.3}
.cb{width:3.5mm;height:3.5mm;border:.6pt solid #111;flex:none;margin-top:.2mm}

.note{border:.6pt solid #111;padding:2.6mm 3.2mm;margin:2mm 0 2.6mm;font-size:8.2pt}
.note.shade{background:#F3F1F9;border-color:#F3F1F9;border-left:1.2mm solid #B3AAD2}
table.list{width:100%;border-collapse:collapse;margin:1mm 0 2mm;font-size:8.6pt}
table.list th{font-family:GM;font-weight:500;font-size:6.6pt;letter-spacing:.12em;text-transform:uppercase;text-align:left;border-bottom:.6pt solid #111;padding:1.4mm 2mm 1.4mm 0}
table.list td{padding:1.6mm 2mm 1.6mm 0;border-bottom:.4pt solid #bbb;vertical-align:top}
table.list .chip{display:inline-block;width:2.6mm;height:2.6mm;border-radius:50%;margin-right:2mm;vertical-align:-.2mm}
table.list td.n{font-family:GM;font-size:7.4pt;width:16mm}

ol.cl{list-style:none;counter-reset:none;margin:0 0 1.6mm}
ol.cl li{display:flex;gap:2.2mm;margin-bottom:1.25mm;hyphens:manual}
ol.cl li span.k{font-family:GM;font-size:7.2pt;min-width:6mm;padding-top:.3mm}
.cols{columns:2;column-gap:8mm;column-rule:.4pt solid #ccc}
.cols .blk,.cols li{break-inside:avoid}
.ch{font-family:GM;font-weight:500;font-size:7.2pt;letter-spacing:.14em;text-transform:uppercase;margin:3mm 0 1.6mm}
.cols .blk:first-child .ch{margin-top:0}

.foot{position:absolute;left:17mm;right:17mm;bottom:8mm;display:flex;justify-content:space-between;font-family:GM;font-size:6.4pt;letter-spacing:.08em;color:#555;border-top:.4pt solid #999;padding-top:1.8mm}
.wmark{position:absolute;right:-28mm;bottom:-6mm;width:150mm;opacity:.04;pointer-events:none}
.stamp{display:flex;gap:4mm;align-items:stretch}
.stamp .frm{flex:1}
.stamp .seal-slot{width:30mm;border:.6pt dashed #777;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:1mm}
.stamp .seal-slot span{font-family:GM;font-size:6pt;letter-spacing:.12em;text-transform:uppercase;color:#777}
""".replace('FONTS', FONTS)


def qmark(fill='#111', dot='#D98E93'):
    # Q glyph sits roughly in x 18..52, y 10..54 of the 64 box
    return (f'<g transform="translate(-35 -32)"><path d="{QPATH}" fill="{fill}"/>'
            f'<rect x="47" y="43" width="5" height="5" rx="1" fill="{dot}"/></g>')


def seal(size_mm, ring=True, uid='a'):
    txt = 'ZARQ ACADEMY · MATATIELE · EASTERN CAPE · EST. 2026 · '
    ringsvg = ''
    if ring:
        ringsvg = (f'<circle r="47" fill="none" stroke="#111" stroke-width="1.1"/>'
                   f'<circle r="34.5" fill="none" stroke="#111" stroke-width=".6"/>'
                   f'<path id="rp{uid}" d="M -40.5 0 A 40.5 40.5 0 1 1 40.5 0 A 40.5 40.5 0 1 1 -40.5 0" fill="none"/>'
                   f'<text font-family="GM" font-size="6.1" letter-spacing="0.95" fill="#111">'
                   f'<textPath href="#rp{uid}" startOffset="0">{txt}</textPath></text>')
    scale = '1.25' if ring else '2.6'
    return (f'<svg viewBox="-50 -50 100 100" style="width:{size_mm}mm;height:{size_mm}mm;display:block">'
            f'{ringsvg}<g transform="scale({scale})">{qmark()}</g></svg>')


def esc(s):
    return html.escape(s, quote=True)


def lab(label, hint=''):
    return esc(label) + (f' <span class="h">({esc(hint)})</span>' if hint else '')


def fld(name, label, flex=1, lines=1, hint=''):
    h = f' style="height:{lines*5.6+1:.1f}mm"' if lines > 1 else ''
    t = 'multi' if lines > 1 else 'text'
    return (f'<div class="c" style="flex:{flex}"><span class="lab">{lab(label, hint)}</span>'
            f'<div class="in" data-f="{name}" data-t="{t}"{h}></div></div>')


def ck(name, label):
    return f'<span class="ck"><span class="cb" data-f="{name}" data-t="check"></span><span>{esc(label)}</span></span>'


def cg(label, prefix, items, hint='', col=False, flex=1):
    inner = ''.join(ck(f'{prefix}_{k}', v) for k, v in items)
    return (f'<div class="c" style="flex:{flex}"><span class="lab">{lab(label, hint)}</span>'
            f'<div class="checks{" col" if col else ""}">{inner}</div></div>')


def r(*cells):
    return '<div class="r">' + ''.join(cells) + '</div>'


def frm(*rows, cls=''):
    return f'<div class="frm {cls}">' + ''.join(rows) + '</div>'


def part(letter, title):
    b = f'<b>{letter}</b>' if letter else ''
    return f'<div class="part">{b}<span>{esc(title)}</span></div>'


def runhead(formno, title, uid):
    return (f'<div class="rh">{seal(11, uid=uid)}<span class="t">ZARQ Academy</span>'
            f'<span class="s">{esc(formno)}<br>{esc(title)}</span></div>')


def foot(n, formno):
    return (f'<div class="foot"><span>ZARQ (PTY) LTD · Reg. no. 2026/828877/07 · {esc(formno)}</span>'
            f'<span>{REV} · Page {n} of {TOTAL}</span></div>')


def page(n, formno, title, body, first=False, wm=False):
    head = runhead(formno, title, f'h{n}') if not first else ''
    w = f'<div class="wmark">{seal(150, ring=False, uid="w")}</div>' if wm else ''
    return f'<section class="page">{w}{head}{body}{foot(n, formno)}</section>'


def clauses(start, items):
    out = []
    for i, t in enumerate(items):
        out.append(f'<li><span class="k">{start+i}.</span><span>{t}</span></li>')
    return '<ol class="cl">' + ''.join(out) + '</ol>'


def blk(title, start, items):
    return f'<div class="blk"><div class="ch">{esc(title)}</div>{clauses(start, items)}</div>'


pages = []

# ---------------- Page 1: letterhead, overview, checklist ----------------
pages.append(page(1, 'Form ZA-00', 'Registration pack', f"""
<div class="lh">
  {seal(27, uid='lh')}
  <div><div class="name">ZARQ</div><div class="legal">ZARQ (PTY) LTD · Reg. no. 2026/828877/07</div></div>
  <div class="addr">Maluti, Matatiele<br>Eastern Cape, South Africa<br>info@zarq.co.za<br>073 028 6401<br>zarq.co.za</div>
</div>
<div class="rule2"></div>

<div class="formno">Form ZA-00 · ZARQ Academy</div>
<h1>Learner registration pack</h1>
<p class="intro">This pack is used to register a learner formally for ZARQ Academy, ZARQ's free youth technology programme. Please read it carefully, complete every section that applies to the learner, sign where indicated and return the completed pack to ZARQ.</p>

<div class="part"><b>1</b><span>Learner groups</span></div>
<table class="list">
<tr><th>Group</th><th>Ages</th><th>Focus</th></tr>
<tr><td><span class="chip" style="background:#A0D2D6"></span>ZARQ Juniors</td><td>5 to 12</td><td>Early coding, robotics and digital skills through play and building</td></tr>
<tr><td><span class="chip" style="background:#B3AAD2"></span>ZARQ Youth</td><td>13 to 17</td><td>Practical coding, robotics, AI and projects, with mentorship</td></tr>
<tr><td><span class="chip" style="background:#E4AEB1"></span>ZARQ Future</td><td>18 to 30</td><td>Career-focused skills, portfolio projects and pathways into work</td></tr>
</table>

<div class="part"><b>2</b><span>Documents in this pack</span></div>
<table class="list">
<tr><th>Form</th><th>Document</th><th>Pages</th><th>Completed by</th></tr>
<tr><td class="n">ZA-01</td><td>Learner application form</td><td>2–3</td><td>Every learner</td></tr>
<tr><td class="n">ZA-02</td><td>Parent or guardian consent</td><td>4</td><td>Learners under 18</td></tr>
<tr><td class="n">ZA-03</td><td>Programme terms and learner agreement</td><td>5–6</td><td>Read and keep</td></tr>
<tr><td class="n">ZA-04</td><td>Privacy and media consent</td><td>7</td><td>Every learner</td></tr>
<tr><td class="n">ZA-05</td><td>Code of conduct and signatures</td><td>8</td><td>Every learner</td></tr>
</table>

<div class="part"><b>3</b><span>Returning the pack</span></div>
<p class="small"><b>Electronically:</b> open this PDF in a PDF app (for example Adobe Acrobat Reader, which is free), type into the boxes, tick the options that apply, sign, save and send it to <b>info@zarq.co.za</b> or by WhatsApp to <b>073 028 6401</b>.<br>
<b>On paper:</b> print the pack, complete it in black or blue pen and sign it. Hand it in at a ZARQ session, or send clear photos of every page to the email address or WhatsApp number above.</p>
<div class="note shade">ZARQ Academy is free. No registration, class, material or certificate fees are charged. Devices and robotics kits are provided during classes, which take place in Matatiele and online. Start dates and schedules are being finalised and will be communicated to registered learners in writing. <b>A place is confirmed only once ZARQ has received the completed and signed pack.</b></div>

{part('','For office use only')}
<div class="stamp">
  {frm(r(fld('off_ref','Application no.'), fld('off_date','Date received')), r(fld('off_track','Group'), fld('off_cohort','Cohort')), r(fld('off_by','Checked by'), fld('off_conf','Place confirmed on')))}
  <div class="seal-slot">{seal(19, uid='st')}<span>Official stamp</span></div>
</div>
""", first=True, wm=True))

# ---------------- Page 2 ----------------
pages.append(page(2, 'Form ZA-01', 'Learner application form', f"""
<div class="formno">Form ZA-01 · Part 1 of 2</div>
<h2>Learner application form</h2>
<p class="intro">To be completed by the learner. A parent or guardian may complete it on behalf of a young learner. <b>All learners under 18 also require a parent or guardian’s signature (Part G) and Form ZA-02.</b> Please print clearly.</p>

{part('A','Learner details')}
{frm(
 r(fld('l_name','Full name and surname',2.2), fld('l_pref','Preferred name',1)),
 r(fld('l_dob','Date of birth',1,hint='DD/MM/YYYY'), fld('l_age','Age',.45), fld('l_id','ID or birth certificate number',1.7,hint='required for certificates')),
 r(cg('Gender','l_gender',[('f','Female'),('m','Male'),('o','Self-describe'),('n','Prefer not to say')],hint='optional',flex=2.2), fld('l_lang','Home language',1)),
 r(fld('l_addr','Residential address or area',1,hint='village, ward, town')),
 r(fld('l_cell','Cell number',1), fld('l_wa','WhatsApp number',1,hint='if different'), fld('l_email','Email address',1.5,hint='if any')),
)}

{part('B','Education and current status')}
{frm(
 r(fld('e_school','Current or most recent school, college or university',2.2), fld('e_grade','Grade or level',1)),
 r(fld('e_highest','Highest qualification completed',1,hint='e.g. Grade 9, National Senior Certificate, NC(V) Level 3, diploma')),
 r(cg('Current status','e_now',[('school','At school'),('study','Studying (college or university)'),('work','Employed'),('self','Self-employed'),('look','Seeking work or opportunities'),('other','Other')],hint='tick all that apply')),
)}

{part('C','Access to technology')}
{frm(
 r(cg('Devices available at home','a_dev',[('phone','Smartphone'),('tab','Tablet'),('pc','Laptop or computer'),('none','None')],hint='tick all that apply')),
 r(cg('Internet access at home','a_net',[('yes','Reliable'),('some','Limited or data only'),('no','None')]), cg('Preferred mode of attendance','a_mode',[('person','In person, Matatiele'),('online','Online'),('either','Either')])),
 r(cg('Prior experience','a_used',[('email','Email'),('docs','Word processing or spreadsheets'),('code','Coding'),('robot','Robotics kits'),('ai','AI tools'),('design','Design or video apps')],hint='tick all that apply')),
)}
"""))

# ---------------- Page 3 ----------------
pages.append(page(3, 'Form ZA-01', 'Learner application form', f"""
<div class="formno">Form ZA-01 · Part 2 of 2</div>

{part('D','Programme preference')}
{frm(
 r(cg('Learner group','p_track',[('jun','ZARQ Juniors · 5 to 12'),('you','ZARQ Youth · 13 to 17'),('fut','ZARQ Future · 18 to 30')],hint='by age on 1 January of the programme year; ZARQ will confirm placement')),
 r(cg('Learning areas of interest','p_area',[('code','Coding'),('robot','Robotics and electronics'),('ai','AI literacy'),('web','App and web development'),('uiux','UI/UX design'),('cyber','Cybersecurity awareness'),('dig','Digital literacy'),('prod','Digital productivity'),('ent','Entrepreneurship')],hint='tick up to three')),
 r(fld('p_why','Motivation: why would you like to join ZARQ Academy, and what would you like to build or achieve?',1,lines=4)),
)}

{part('E','Health, support and emergency contact')}
<p class="small muted">Kept confidential and shared only with the facilitators who need it to keep the learner safe and supported.</p>
{frm(
 r(fld('h_needs','Medical conditions, allergies, disabilities or learning support needs',1,lines=2,hint='optional')),
 r(fld('h_ename','Emergency contact: full name',1.6), fld('h_erel','Relationship',1), fld('h_ecell','Contact number',1.1)),
)}

{part('F','Source')}
{frm(r(cg('How did you hear about ZARQ?','f_src',[('ig','Instagram'),('fb','Facebook or WhatsApp'),('web','zarq.co.za'),('school','School or college'),('friend','Friend or family'),('comm','Community event or poster'),('other','Other')])))}

{part('G','Declaration')}
<div class="note">I declare that the information in this application is true and complete to the best of my knowledge. I understand that ZARQ Academy is free, that places may be limited, and that a place is confirmed only once ZARQ has received the completed and signed registration pack. <b>Where the learner is under 18, a parent or guardian must also sign below and complete Form ZA-02.</b></div>
{frm(
 r(fld('d_lsig','Signature of learner',1.6), fld('d_lname','Full name',1.6), fld('d_ldate','Date',1)),
 r(fld('d_psig','Signature of parent or guardian (under 18)',1.6), fld('d_pname','Full name',1.6), fld('d_pdate','Date',1)),
 cls='sig')}
"""))

# ---------------- Page 4 ----------------
pages.append(page(4, 'Form ZA-02', 'Parent or guardian consent', f"""
<div class="formno">Form ZA-02 · Learners under 18</div>
<h2>Parent or guardian consent</h2>
<p class="intro">To be completed and signed by a parent or legal guardian of every learner under the age of 18.</p>

{part('A','Parent or guardian')}
{frm(
 r(fld('g_name','Full name and surname',2.2), fld('g_rel','Relationship to learner',1)),
 r(fld('g_id','ID number',1.2), fld('g_cell','Cell number',1), fld('g_email','Email address',1.3,hint='if any')),
 r(fld('g_addr','Residential address',1)),
 r(fld('g_learner','Full name of learner',2.2), fld('g_ldob','Learner date of birth',1)),
)}

{part('B','Consent')}
{frm(r(cg('Tick each statement you agree to. Statements 1 and 2 are required for participation.','c',[
 ('part','1. I give permission for my child to take part in ZARQ Academy classes and activities.'),
 ('terms','2. I have read the programme terms (Form ZA-03) and the code of conduct (Form ZA-05), and agree to them on behalf of my child.'),
 ('online','3. I give permission for my child to take part in online classes on platforms chosen by ZARQ.'),
 ('med','4. In an emergency, if I cannot be reached, ZARQ may arrange urgent medical assistance for my child.'),
 ('self','5. My child may travel to and from in-person classes unaccompanied. (Not applicable to ZARQ Juniors.)')],col=True)))}

{part('C','Authorised collection (ZARQ Juniors, ages 5 to 12)')}
<p class="small muted">Learners aged 5 to 12 are released only to a parent or guardian, or to an adult named below. ZARQ may request identification.</p>
{frm(
 r(fld('k1_name','Authorised adult 1: full name',1.7), fld('k1_rel','Relationship',1), fld('k1_cell','Contact number',1)),
 r(fld('k2_name','Authorised adult 2: full name',1.7), fld('k2_rel','Relationship',1), fld('k2_cell','Contact number',1)),
)}

{part('D','Declaration')}
<div class="note">I confirm that I am the parent or legal guardian of the learner named above, that the information provided is correct, and that I will inform ZARQ of any changes. I understand that I may withdraw my child from the programme, or withdraw any consent given in this form, at any time by notifying ZARQ in writing.</div>
{frm(r(fld('g_sig','Signature of parent or guardian',1.6), fld('g_signame','Full name',1.6), fld('g_date','Date',1)), cls='sig')}
"""))

# ---------------- Pages 5-6: terms ----------------
pages.append(page(5, 'Form ZA-03', 'Programme terms and learner agreement', f"""
<div class="formno">Form ZA-03 · Read and keep</div>
<h2>Programme terms and learner agreement</h2>
<p class="intro">These terms set out how ZARQ Academy operates and what learners, parents and guardians, and ZARQ can expect of one another. They are accepted by signing Form ZA-05.</p>
<div class="cols">
{blk('1 · The programme',1,['ZARQ Academy is a youth technology education programme operated by ZARQ (PTY) LTD, registration number 2026/828877/07 ("ZARQ").','The programme is open to learners aged 5 to 30, grouped as ZARQ Juniors (5 to 12), ZARQ Youth (13 to 17) and ZARQ Future (18 to 30). ZARQ may place a learner in another group based on age, experience or available space.','Classes take place in Matatiele and online. Dates, times and venues are confirmed in writing before each cohort begins.'])}
{blk('2 · Cost',4,['The programme is free of charge. ZARQ does not charge registration, class, material or certificate fees.','Learners are responsible for their own transport to in-person classes, and for their own data for online classes, unless ZARQ states otherwise.'])}
{blk('3 · Registration and places',6,['A place is confirmed only once ZARQ has received the completed and signed registration pack and has confirmed the place in writing.','Places may be limited. Where applicants exceed available places, ZARQ may keep a waiting list.','Learners must provide true information and notify ZARQ of any change to their contact or health details.'])}
{blk('4 · Attendance',9,['Learners are expected to attend every session punctually and to notify ZARQ in advance of any absence.','Where a learner misses three consecutive sessions without notice, ZARQ may offer the place to an applicant on the waiting list, after first attempting to make contact.'])}
{blk('5 · Devices and equipment',11,['Devices, robotics kits and other equipment provided by ZARQ remain the property of ZARQ and are for use during classes, unless ZARQ agrees otherwise in writing.','Learners must handle equipment with care, use it for learning only, and report damage or loss immediately. Deliberate damage or theft may result in removal from the programme.','Learners may not install software, change settings or store personal files on ZARQ devices without a facilitator’s permission.'])}
</div>
""", wm=False))

pages.append(page(6, 'Form ZA-03', 'Programme terms and learner agreement', f"""
<div class="cols">
{blk('6 · Online classes',14,['Online classes take place only on platforms chosen by ZARQ, using links issued by ZARQ.','Learners may not share class links, or record, screenshot or distribute sessions or other learners’ images without permission.','ZARQ records a session only after informing participants in advance, and only for learning purposes.'])}
{blk('7 · Safety and safeguarding',17,['The safety and wellbeing of learners come first. ZARQ facilitators communicate with learners under 18 only through official ZARQ channels, and include parents or guardians where appropriate.','Learners aged 5 to 12 are released only to a parent, guardian or adult authorised in Form ZA-02.','Any concern about a learner’s safety will be shared with the parent or guardian and, where the law requires, with the relevant authorities.','Learners who need someone to talk to may contact Childline South Africa free of charge on 116.'])}
{blk('8 · Digital Kindness and conduct',21,['Every ZARQ class includes Digital Kindness: being kind, safe and responsible online, including when using AI.','Learners must follow the code of conduct (Form ZA-05). Serious or repeated breaches may result in a warning, a meeting with the parent or guardian, or removal from the programme.'])}
{blk('9 · Learners’ work',23,['Learners retain ownership of the projects they create during the programme.','ZARQ may present learners’ work at events, on its website or on social media only where permission has been given in Form ZA-04, and will credit learners as agreed.'])}
{blk('10 · Certificates',25,['Learners who meet the attendance and project requirements of their course receive a ZARQ certificate of completion. The requirements are communicated at the start of each course.','A ZARQ certificate confirms completion of a ZARQ course. It is not a qualification registered on the National Qualifications Framework unless the certificate expressly states otherwise.','Where a course includes a certificate or badge issued by a partner organisation, that partner’s rules apply.'])}
{blk('11 · Changes and withdrawal',28,['ZARQ may change schedules, venues or course content where necessary and will give as much notice as possible.','A learner, parent or guardian may withdraw from the programme at any time by notifying ZARQ.','ZARQ may end a learner’s participation for a serious breach of these terms or the code of conduct, after giving the learner (and the parent or guardian, for learners under 18) an opportunity to respond.'])}
{blk('12 · Responsibility',31,['ZARQ takes reasonable care to provide a safe learning environment. ZARQ is not responsible for learners’ personal belongings, or for learners outside class times and venues.'])}
{blk('13 · Queries and complaints',32,['Queries and complaints may be directed to info@zarq.co.za or 073 028 6401. ZARQ will acknowledge a complaint within five working days.','These terms are governed by the laws of the Republic of South Africa.'])}
</div>
"""))

# ---------------- Page 7: privacy ----------------
pages.append(page(7, 'Form ZA-04', 'Privacy and media consent', f"""
<div class="formno">Form ZA-04 · Every learner</div>
<h2>Privacy and media consent</h2>
<p class="intro">ZARQ processes personal information in accordance with the Protection of Personal Information Act 4 of 2013 (POPIA). For learners under 18, this form must be signed by a parent or guardian.</p>
<div class="cols">
{blk('Information collected and purpose',1,['ZARQ collects the information in this pack: contact, education, technology access, health and emergency details, and consents. It is used only to register and place learners, run classes safely, communicate with learners and families, issue certificates and improve the programme.'])}
{blk('Access and sharing',2,['Information is accessible only to ZARQ staff and facilitators who require it. Reports to funders or partners contain combined, anonymised figures only. ZARQ does not sell personal information. Details are shared with a partner organisation only with the consent given below.'])}
{blk('Retention',3,['Information is kept while the learner is enrolled, and thereafter only for as long as needed to verify certificates and meet legal requirements. It is then deleted or destroyed securely.'])}
{blk('Your rights',4,['You may request access to, correction or deletion of your information, or withdraw consent, at any time. ZARQ’s Information Officer is Lesedi Siyaya (info@zarq.co.za). You may also lodge a complaint with the Information Regulator of South Africa.'])}
</div>

{part('A','Consent to process personal information')}
{frm(r(cg('Tick each statement you agree to. Statement 1 is required.','pr',[
 ('main','1. ZARQ may collect and use the information in this pack for the purposes described above.'),
 ('partner','2. ZARQ may share the learner’s name and contact details with a partner organisation to enrol the learner in a partner course or certification.'),
 ('news','3. ZARQ may send news about its programmes and opportunities by WhatsApp or email.')],col=True)))}

{part('B','Photographs, video and learners’ work')}
{frm(r(cg('ZARQ may photograph or film classes to share what learners are learning. Choose one option from 4 to 6, and tick 7 and 8 if you agree. Consent may be withdrawn at any time.','m',[
 ('yes','4. The learner may appear in photographs and videos published by ZARQ.'),
 ('noface','5. Only where the learner’s face cannot be seen (for example hands, screens or projects).'),
 ('no','6. Photographs and videos of the learner may not be published.'),
 ('name','7. ZARQ may publish the learner’s first name with photographs or work (never the surname or school of a learner under 18).'),
 ('work','8. ZARQ may share projects created by the learner, credited as agreed.')],col=True)))}
<div style="height:2.6mm"></div>
{frm(r(fld('pr_sig','Signature of learner (18 and over) or parent or guardian',1.6), fld('pr_name','Full name',1.6), fld('pr_date','Date',1)), cls='sig')}
"""))

# ---------------- Page 8: code of conduct + agreement ----------------
pages.append(page(8, 'Form ZA-05', 'Code of conduct and agreement', f"""
<div class="formno">Form ZA-05 · Every learner</div>
<h2>Code of conduct</h2>
<p class="intro">Smart with tech. Kind with people. As a learner of ZARQ Academy, I undertake to:</p>
<div class="cols">
{clauses(1,['<b>Show respect</b> to every learner, facilitator and visitor, in person and online.','<b>Be kind online:</b> no bullying, hurtful messages, hate speech, or sharing of other people’s images or details without permission.','<b>Be punctual</b> and inform ZARQ when I cannot attend.','<b>Care for equipment</b> and report any damage immediately.','<b>Use technology for learning</b> during class, and visit only the websites and apps my facilitator allows.','<b>Submit my own work.</b> I will use AI tools or others’ code only when permitted, and will say when I have.','<b>Keep myself and others safe:</b> keep passwords and personal details private, and tell a facilitator or trusted adult if something feels wrong.','<b>Not bring</b> alcohol, drugs, weapons or anything unsafe to any ZARQ activity.','<b>Support others</b> in their learning, share ideas and ask questions.'])}
</div>

{part('','Agreement and signatures')}
<div class="note">By signing below, I confirm that I have read and understood the programme terms (Form ZA-03) and this code of conduct, and agree to abide by them. For learners under 18, the parent or guardian confirms that the terms have been explained to the learner and agrees to them on the learner’s behalf.</div>
{frm(
 r(fld('a_lsig','Signature of learner',1.6), fld('a_lname','Full name',1.6), fld('a_ldate','Date',1)),
 r(fld('a_psig','Signature of parent or guardian (under 18)',1.6), fld('a_pname','Full name',1.6), fld('a_pdate','Date',1)),
 cls='sig')}

{part('','Acceptance by ZARQ')}
<div class="stamp">
  {frm(r(fld('z_sig','Signature',1.4), fld('z_date','Date',1)), r(fld('z_name','Full name and designation',1)), cls='sig')}
  <div class="seal-slot">{seal(19, uid='st2')}<span>Official stamp</span></div>
</div>
""", wm=True))

doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>ZARQ Academy registration pack</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
open(os.path.join(HERE, 'pack.html'), 'w').write(doc)
print('pages', len(pages))
