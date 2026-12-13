"""ZARQ Academy registration pack: HTML (A4 pages) -> PDF, then fillable fields overlaid."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = '/home/user/Zarq-website/public/fonts'
TOTAL = 8
VERSION = 'v1 · Dec 2026'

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
body{font-family:Geist,Arial,sans-serif;color:#0B0F19;font-size:9.6pt;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:14mm 16mm 0 16mm;position:relative;overflow:hidden;page-break-after:always;break-after:page}
.page:last-child{page-break-after:auto}
.top{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid #0B0F19;padding-bottom:3mm;margin-bottom:5mm}
.wm{font-family:IS;font-size:22pt;letter-spacing:.02em;line-height:1}
.wm i{color:#B3AAD2}
.eyebrow{font-family:GM;font-size:7.4pt;letter-spacing:.14em;text-transform:uppercase;color:#5b5f6b}
h1{font-family:IS;font-weight:400;font-size:30pt;line-height:1.02;margin:1mm 0 3mm}
h1 em{font-style:italic;color:#8d80c0}
h2{font-family:IS;font-weight:400;font-size:19pt;line-height:1.1;margin:0 0 1.5mm}
h3{font-family:GM;font-weight:500;font-size:7.8pt;letter-spacing:.12em;text-transform:uppercase;margin:4.2mm 0 2mm;display:flex;gap:2.5mm;align-items:center}
h3 .n{display:inline-block;background:#0B0F19;color:#F7F5F2;border-radius:2px;padding:.4mm 1.6mm}
p{margin:0 0 2mm}
.lead{font-size:10.4pt;color:#2b2f3a}
.muted{color:#5b5f6b}
.small{font-size:8.2pt}
.row{display:flex;gap:4mm;margin-bottom:2.6mm}
.cell{flex:1;min-width:0}
.lab{font-size:7.6pt;color:#5b5f6b;margin-bottom:.8mm;display:block}
.fld{height:7.4mm;background:#F7F5F2;border-bottom:1px solid #0B0F19;border-radius:1.5px 1.5px 0 0}
.fld.tall{height:auto}
.checks{display:flex;flex-wrap:wrap;gap:1.6mm 5mm;margin:1mm 0 2.4mm}
.ck{display:flex;align-items:center;gap:1.8mm;font-size:8.8pt}
.cb{width:3.8mm;height:3.8mm;border:1px solid #0B0F19;border-radius:1px;background:#fff;flex:none}
.box{border:1px solid #d9d5ce;border-radius:2mm;padding:3.5mm 4mm;margin:2mm 0 3mm;background:#fff}
.box.paper{background:#F7F5F2;border-color:#F7F5F2}
.box.ink{background:#0B0F19;color:#F7F5F2;border-color:#0B0F19}
.box.ink .muted{color:#b9bcc6}
.tag{display:inline-block;font-family:GM;font-size:7pt;letter-spacing:.1em;text-transform:uppercase;padding:.5mm 1.8mm;border-radius:2px;margin-right:1.5mm}
.t-rose{background:#E4AEB1}.t-lav{background:#B3AAD2}.t-teal{background:#A0D2D6}
ol.terms,ul.terms{padding-left:4.6mm;margin:0 0 2mm}
ol.terms li,ul.terms li{margin-bottom:1.3mm;padding-left:.8mm}
.cols{columns:2;column-gap:7mm}
.cols h3:first-child{margin-top:0}
.cols .blk{break-inside:avoid}
.steps{counter-reset:s;display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0}
.step{background:#F7F5F2;border-radius:2mm;padding:3mm 4mm}
.step b{font-family:GM;font-weight:500;font-size:7.6pt;letter-spacing:.12em;display:block;margin-bottom:1mm}
.tracks{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:2mm 0 3mm}
.track{border-radius:2mm;padding:3mm 4mm}
.track .age{font-family:IS;font-size:17pt;line-height:1}
.foot{position:absolute;left:16mm;right:16mm;bottom:8mm;display:flex;justify-content:space-between;font-family:GM;font-size:6.6pt;letter-spacing:.06em;color:#5b5f6b;border-top:1px solid #d9d5ce;padding-top:2mm}
.sig .fld{height:10mm}
.office{border:1px dashed #9a9ea8;border-radius:2mm;padding:3mm 4mm;margin-top:3mm}
.office .fld{background:#fff}
table.pk{width:100%;border-collapse:collapse;margin:1mm 0 3mm}
table.pk td{padding:1.8mm 2mm;border-bottom:1px solid #e6e2db;vertical-align:top}
table.pk td:first-child{font-family:GM;font-size:7.6pt;width:9mm;color:#5b5f6b}
table.pk td:last-child{width:30mm;font-size:8pt;color:#5b5f6b}
""".replace('FONTS', FONTS)


def esc(s):
    return html.escape(s, quote=True)


def fld(name, label, flex=1, lines=1, hint=''):
    h = f'style="height:{lines*6.2+1.2:.1f}mm"' if lines > 1 else ''
    t = 'multi' if lines > 1 else 'text'
    lab = esc(label) + (f' <span class="muted">({esc(hint)})</span>' if hint else '')
    return (f'<div class="cell" style="flex:{flex}"><span class="lab">{lab}</span>'
            f'<div class="fld" data-f="{name}" data-t="{t}" {h}></div></div>')


def row(*cells):
    return '<div class="row">' + ''.join(cells) + '</div>'


def ck(name, label):
    return f'<span class="ck"><span class="cb" data-f="{name}" data-t="check"></span>{esc(label)}</span>'


def checks(prefix, items):
    return '<div class="checks">' + ''.join(ck(f'{prefix}_{k}', v) for k, v in items) + '</div>'


def top(section):
    return (f'<div class="top"><div class="wm">ZARQ<i>.</i></div>'
            f'<div class="eyebrow">ZARQ Academy · {esc(section)}</div></div>')


def foot(n):
    return (f'<div class="foot"><span>ZARQ (PTY) LTD · Reg. no. 2026/828877/07 · info@zarq.co.za · 073 028 6401</span>'
            f'<span>{VERSION} · Page {n} of {TOTAL}</span></div>')


def page(n, section, body):
    return f'<section class="page">{top(section)}{body}{foot(n)}</section>'


def h3(n, t):
    return f'<h3><span class="n">{n}</span>{esc(t)}</h3>'


pages = []

# ---------------- Page 1: cover and how to register ----------------
pages.append(page(1, 'Registration pack', f"""
<div class="eyebrow" style="margin-top:1mm">Free technology classes · Ages 5 to 30</div>
<h1>ZARQ Academy<br><em>registration pack</em></h1>
<p class="lead" style="max-width:150mm">Thank you for registering your interest in ZARQ Academy. This pack contains everything we need to register a learner formally. Please read it carefully, complete the sections that apply, sign where indicated and return it to us.</p>

<div class="tracks">
  <div class="track" style="background:#A0D2D6"><span class="eyebrow" style="color:#0B0F19">ZARQ Juniors</span><div class="age">Ages 5 to 12</div><p class="small" style="margin-top:1.5mm">Early coding, robotics and digital skills through play and building.</p></div>
  <div class="track" style="background:#B3AAD2"><span class="eyebrow" style="color:#0B0F19">ZARQ Youth</span><div class="age">Ages 13 to 17</div><p class="small" style="margin-top:1.5mm">Practical coding, robotics, AI and projects, with mentorship.</p></div>
  <div class="track" style="background:#E4AEB1"><span class="eyebrow" style="color:#0B0F19">ZARQ Future</span><div class="age">Ages 18 to 30</div><p class="small" style="margin-top:1.5mm">Career-focused skills, portfolio projects and pathways into work.</p></div>
</div>

<h3><span class="n">✓</span>What to complete</h3>
<table class="pk">
<tr><td>01</td><td><b>Learner application form</b> · Pages 2 and 3</td><td>Every learner</td></tr>
<tr><td>02</td><td><b>Parent or guardian consent</b> · Page 4</td><td>Learners under 18 only</td></tr>
<tr><td>03</td><td><b>Programme terms and learner agreement</b> · Pages 5 and 6 (read and keep)</td><td>Every learner</td></tr>
<tr><td>04</td><td><b>Privacy and media consent</b> · Page 7</td><td>Every learner</td></tr>
<tr><td>05</td><td><b>Code of conduct and signatures</b> · Page 8</td><td>Every learner</td></tr>
</table>

<h3><span class="n">→</span>How to return it</h3>
<div class="steps">
  <div class="step"><b>ON A PHONE OR COMPUTER</b>Open this PDF in a PDF app (for example Adobe Acrobat Reader, which is free), type into the shaded boxes, tick the boxes that apply, add your signature, save and email it to <b>info@zarq.co.za</b> or send it on WhatsApp to <b>073 028 6401</b>.</div>
  <div class="step"><b>ON PAPER</b>Print the pack, complete it clearly in pen and sign it. Then hand it in at a ZARQ session, or take clear photos of every page and send them to <b>info@zarq.co.za</b> or on WhatsApp to <b>073 028 6401</b>.</div>
</div>

<div class="box paper small"><b>Good to know.</b> ZARQ Academy is free. There are no registration, class or material fees, and devices and robotics kits are provided during classes. Classes run in Matatiele and online. Start dates and schedules are being finalised and will be shared with registered learners first. Your place is confirmed once we have received the completed and signed pack.</div>

<div class="office">
  <span class="eyebrow">For office use only</span>
  <div class="row" style="margin-top:2mm;margin-bottom:0">{fld('off_ref','Application number',1)}{fld('off_date','Date received',1)}{fld('off_track','Track',1)}{fld('off_cohort','Cohort',1)}{fld('off_by','Checked by',1)}</div>
</div>
"""))

# ---------------- Page 2: application A-C ----------------
pages.append(page(2, 'Learner application form', f"""
<div class="eyebrow">Form 01 · Part 1 of 2</div>
<h2>Learner application form</h2>
<p class="muted">To be completed by the learner, or by a parent or guardian for learners under 13. Please write clearly.</p>

{h3('A','Learner details')}
{row(fld('l_name','Full name and surname',2), fld('l_pref','Preferred name',1))}
{row(fld('l_dob','Date of birth',1,hint='DD/MM/YYYY'), fld('l_age','Age',.5), fld('l_id','ID or birth certificate number',1.6,hint='needed for your certificate'))}
<span class="lab">Gender <span class="muted">(optional)</span></span>
{checks('l_gender',[('f','Female'),('m','Male'),('o','Prefer to self-describe'),('n','Prefer not to say')])}
{row(fld('l_lang','Home language',1), fld('l_other_lang','Other languages',1))}
{row(fld('l_addr','Home address or area (village, ward, town)',1))}
{row(fld('l_cell','Cell number',1), fld('l_wa','WhatsApp number',1,hint='if different'), fld('l_email','Email address',1.4,hint='if any'))}

{h3('B','Education and current situation')}
{row(fld('e_school','Current or last school, college or university',2), fld('e_grade','Grade or level',1))}
{row(fld('e_highest','Highest qualification completed',1,hint='e.g. Grade 9, Matric, NC(V) Level 3, diploma'))}
<span class="lab">What are you doing at the moment? <span class="muted">(tick all that apply)</span></span>
{checks('e_now',[('school','In school'),('study','Studying (college or university)'),('work','Working'),('self','Running a business'),('look','Looking for work or opportunities'),('other','Other')])}

{h3('C','Access to technology')}
<span class="lab">Which of these can you use at home? <span class="muted">(tick all that apply)</span></span>
{checks('a_dev',[('phone','Smartphone'),('tab','Tablet'),('pc','Laptop or computer'),('none','None of these')])}
<span class="lab">Internet access at home</span>
{checks('a_net',[('yes','Yes, reliable'),('some','Sometimes or limited data'),('no','No')])}
<span class="lab">How would you prefer to attend?</span>
{checks('a_mode',[('person','In person in Matatiele'),('online','Online'),('either','Either')])}
<span class="lab">Have you used any of these before? <span class="muted">(tick all that apply)</span></span>
{checks('a_used',[('email','Email'),('docs','Word processing or spreadsheets'),('code','Coding'),('robot','Robotics kits'),('ai','AI tools such as chatbots'),('design','Design or video apps')])}
"""))

# ---------------- Page 3: application D-F + declaration ----------------
pages.append(page(3, 'Learner application form', f"""
<div class="eyebrow">Form 01 · Part 2 of 2</div>

{h3('D','Programme choice')}
<span class="lab">Track <span class="muted">(by age on 1 January of the programme year; we will confirm your group)</span></span>
{checks('p_track',[('jun','ZARQ Juniors · 5 to 12'),('you','ZARQ Youth · 13 to 17'),('fut','ZARQ Future · 18 to 30')])}
<span class="lab">Which learning areas interest you most? <span class="muted">(tick up to three)</span></span>
{checks('p_area',[('code','Coding'),('robot','Robotics and electronics'),('ai','AI literacy'),('web','App and web development'),('uiux','UI/UX design'),('cyber','Cybersecurity awareness'),('dig','Digital literacy'),('prod','Digital productivity'),('ent','Entrepreneurship')])}
{row(fld('p_why','Why would you like to join ZARQ Academy, and what would you like to build or achieve?',1,lines=4))}

{h3('E','Health, support and emergency contact')}
<p class="small muted">This helps us keep every learner safe and supported. It is kept confidential and shared only with the facilitators who need it.</p>
{row(fld('h_needs','Medical conditions, allergies, disabilities or learning support we should know about',1,lines=2,hint='optional'))}
{row(fld('h_ename','Emergency contact name',1.6), fld('h_erel','Relationship to learner',1), fld('h_ecell','Emergency contact number',1.2))}

{h3('F','How did you hear about ZARQ?')}
{checks('f_src',[('ig','Instagram'),('fb','Facebook or WhatsApp'),('web','zarq.co.za'),('school','School or college'),('friend','Friend or family'),('comm','Community event or poster'),('other','Other')])}

{h3('G','Declaration')}
<div class="box small">I confirm that the information in this application is true and complete to the best of my knowledge. I understand that ZARQ Academy is free, that places may be limited, and that my place is confirmed only once ZARQ has received the completed and signed registration pack. <b>If the learner is under 18, a parent or guardian must also sign below and complete page 4.</b></div>
<div class="sig">
{row(fld('d_lsig','Learner signature',1.6), fld('d_lname','Learner name',1.6), fld('d_ldate','Date',1))}
{row(fld('d_psig','Parent or guardian signature (under 18)',1.6), fld('d_pname','Parent or guardian name',1.6), fld('d_pdate','Date',1))}
</div>
"""))

# ---------------- Page 4: parent consent ----------------
pages.append(page(4, 'Parent or guardian consent', f"""
<div class="eyebrow">Form 02 · Learners under 18 only</div>
<h2>Parent or guardian consent</h2>
<p class="muted">To be completed and signed by a parent or legal guardian of every learner under the age of 18.</p>

{h3('A','Parent or guardian details')}
{row(fld('g_name','Full name and surname',2), fld('g_rel','Relationship to learner',1))}
{row(fld('g_id','ID number',1), fld('g_cell','Cell number',1), fld('g_email','Email address',1.3,hint='if any'))}
{row(fld('g_addr','Home address',1))}
{row(fld('g_learner','Name of the learner',2), fld('g_ldob','Learner date of birth',1))}

{h3('B','Consent')}
<p class="small">Please tick each statement you agree to. The first two are required for the learner to take part.</p>
<div class="checks" style="flex-direction:column;gap:2mm">
{ck('c_part','I give permission for my child to take part in ZARQ Academy classes and activities. (Required)')}
{ck('c_terms','I have read the programme terms on pages 5 and 6 and the code of conduct on page 8, and I agree to them on behalf of my child. (Required)')}
{ck('c_online','I give permission for my child to take part in online classes, using the platforms ZARQ chooses.')}
{ck('c_med','In an emergency, if I cannot be reached, I give permission for ZARQ to arrange urgent medical help for my child.')}
{ck('c_self','My child may travel to and from in-person classes on their own. (Not applicable to ZARQ Juniors.)')}
</div>

{h3('C','Collection of younger learners')}
<p class="small">Learners aged 5 to 12 will be released only to a parent or guardian, or to an adult named below. ZARQ may ask to see identification.</p>
{row(fld('k1_name','Authorised adult 1: name',1.6), fld('k1_rel','Relationship',1), fld('k1_cell','Cell number',1))}
{row(fld('k2_name','Authorised adult 2: name',1.6), fld('k2_rel','Relationship',1), fld('k2_cell','Cell number',1))}

{h3('D','Signature')}
<div class="box small">I confirm that I am the parent or legal guardian of the learner named above, that the information I have given is correct, and that I will inform ZARQ of any changes. I understand that I may withdraw my child from the programme, or withdraw any consent given here, at any time by telling ZARQ in writing.</div>
<div class="sig">{row(fld('g_sig','Parent or guardian signature',1.6), fld('g_signame','Name',1.6), fld('g_date','Date',1))}</div>
"""))

# ---------------- Pages 5-6: programme terms ----------------
pages.append(page(5, 'Programme terms and learner agreement', f"""
<div class="eyebrow">Form 03 · Please read and keep pages 5 and 6</div>
<h2>Programme terms and learner agreement</h2>
<p class="muted">These terms explain how ZARQ Academy works and what learners, parents and guardians, and ZARQ can expect from each other. They are accepted by signing page 8.</p>
<div class="cols">
<div class="blk">{h3('1','About the programme')}
<ol class="terms"><li>ZARQ Academy is a youth technology education programme run by ZARQ (PTY) LTD, registration number 2026/828877/07 ("ZARQ").</li><li>It is open to learners aged 5 to 30, grouped into ZARQ Juniors (5 to 12), ZARQ Youth (13 to 17) and ZARQ Future (18 to 30). ZARQ may place a learner in a different group based on age, experience or available space.</li><li>Classes take place in Matatiele and online. Dates, times and venues are confirmed in writing before each cohort starts.</li></ol></div>
<div class="blk">{h3('2','Cost')}
<ol class="terms" start="4"><li>The programme is free. ZARQ does not charge registration, class, material or certificate fees.</li><li>Learners are responsible for their own transport to in-person classes, and for their own data for online classes unless ZARQ states otherwise.</li></ol></div>
<div class="blk">{h3('3','Registration and places')}
<ol class="terms" start="6"><li>A place is confirmed only once ZARQ has received the completed and signed registration pack and has confirmed the place in writing.</li><li>Places may be limited. Where there are more applicants than places, ZARQ may keep a waiting list.</li><li>Learners must give true information and tell ZARQ about any changes to their contact or health details.</li></ol></div>
<div class="blk">{h3('4','Attendance')}
<ol class="terms" start="9"><li>Learners are expected to attend every session on time and to let ZARQ know in advance if they cannot attend.</li><li>If a learner misses three sessions in a row without letting ZARQ know, ZARQ may offer the place to someone on the waiting list, after first trying to make contact.</li></ol></div>
<div class="blk">{h3('5','Devices and equipment')}
<ol class="terms" start="11"><li>Devices, robotics kits and other equipment provided by ZARQ remain the property of ZARQ and are for use during classes unless ZARQ agrees otherwise in writing.</li><li>Learners must handle equipment with care, use it only for learning, and report any damage or loss straight away. Deliberate damage or theft may lead to removal from the programme.</li><li>Learners may not install software, change settings or save personal files on ZARQ devices without a facilitator's permission.</li></ol></div>
</div>
"""))

pages.append(page(6, 'Programme terms and learner agreement', f"""
<div class="cols">
<div class="blk">{h3('6','Online classes')}
<ol class="terms" start="14"><li>Online classes take place only on platforms chosen by ZARQ, using links shared by ZARQ.</li><li>Learners must not share class links, and must not record, screenshot or share sessions or other learners' images without permission.</li><li>ZARQ will record a session only after telling participants beforehand, and only for learning purposes.</li></ol></div>
<div class="blk">{h3('7','Safety and safeguarding')}
<ol class="terms" start="17"><li>The safety and wellbeing of learners comes first. ZARQ facilitators communicate with learners under 18 only through official ZARQ channels, and include parents or guardians where appropriate.</li><li>Learners aged 5 to 12 are released only to a parent, guardian or adult authorised on the consent form.</li><li>Any concern about a learner's safety will be shared with the parent or guardian and, where the law requires, with the relevant authorities.</li><li>Learners who need someone to talk to can also contact Childline South Africa free on 116.</li></ol></div>
<div class="blk">{h3('8','Digital Kindness and conduct')}
<ol class="terms" start="21"><li>Every ZARQ class includes Digital Kindness: being kind, safe and responsible online, including when using AI.</li><li>All learners must follow the code of conduct on page 8. Serious or repeated breaches may lead to a warning, a meeting with the parent or guardian, or removal from the programme.</li></ol></div>
<div class="blk">{h3('9','Learners’ work')}
<ol class="terms" start="23"><li>Learners own the projects they create during the programme.</li><li>ZARQ may show learners' work at events, on its website or on social media only where permission has been given on page 7, and will credit learners as agreed.</li></ol></div>
<div class="blk">{h3('10','Certificates')}
<ol class="terms" start="25"><li>Learners who meet the attendance and project requirements for their course will receive a ZARQ certificate of completion. The requirements are shared at the start of each course.</li><li>A ZARQ certificate confirms completion of a ZARQ course. It is not a formal qualification registered on the National Qualifications Framework unless the certificate clearly states otherwise.</li><li>Where a course includes a certificate or badge from a partner organisation, the partner's own rules apply to it.</li></ol></div>
<div class="blk">{h3('11','Changes and withdrawal')}
<ol class="terms" start="28"><li>ZARQ may change schedules, venues or course content where needed and will give as much notice as possible.</li><li>A learner, parent or guardian may withdraw from the programme at any time by telling ZARQ.</li><li>ZARQ may end a learner's place for a serious breach of these terms or the code of conduct, after giving the learner (and parent or guardian, for learners under 18) a chance to respond.</li></ol></div>
<div class="blk">{h3('12','Responsibility')}
<ol class="terms" start="31"><li>ZARQ takes reasonable care to provide a safe learning environment. ZARQ is not responsible for learners' personal belongings, or for learners outside class times and venues.</li></ol></div>
<div class="blk">{h3('13','Questions and complaints')}
<ol class="terms" start="32"><li>Questions or complaints can be sent to info@zarq.co.za or 073 028 6401. ZARQ will acknowledge a complaint within five working days.</li><li>These terms are governed by the laws of South Africa.</li></ol></div>
</div>
"""))

# ---------------- Page 7: privacy and media ----------------
pages.append(page(7, 'Privacy and media consent', f"""
<div class="eyebrow">Form 04 · Every learner</div>
<h2>Privacy and media consent</h2>
<p class="muted">ZARQ follows the Protection of Personal Information Act (POPIA). This page explains how we use the information in this pack and asks for your permission. For learners under 18, a parent or guardian must sign.</p>

<div class="cols" style="margin-top:2mm">
<div class="blk">{h3('A','What we collect and why')}
<p class="small">The details in this pack: contact, education, technology access, health and emergency details, and consents. We use them only to register and place learners, run classes safely, contact learners and families, issue certificates and improve the programme.</p></div>
<div class="blk">{h3('B','Who sees it')}
<p class="small">Only ZARQ staff and facilitators who need it. Reports to funders or partners use combined, anonymous numbers only. We do not sell personal information. If a learner joins a partner course, we share only the details needed to enrol them, and only with permission.</p></div>
<div class="blk">{h3('C','How long we keep it')}
<p class="small">For as long as the learner is in the programme, and afterwards only for as long as needed to verify certificates and meet legal requirements. It is then deleted or destroyed securely.</p></div>
<div class="blk">{h3('D','Your rights')}
<p class="small">You may ask to see, correct or delete your information, or withdraw consent, at any time. Our Information Officer is Lesedi Siyaya: info@zarq.co.za. You may also complain to the Information Regulator of South Africa.</p></div>
</div>

{h3('E','Personal information consent')}
<div class="checks" style="flex-direction:column;gap:2mm">
{ck('pr_main','I agree that ZARQ may collect and use the information in this pack for the purposes above. (Required)')}
{ck('pr_partner','I agree that ZARQ may share the learner’s name and contact details with a partner organisation to enrol them in a partner course or certification.')}
{ck('pr_news','I would like to receive news about ZARQ programmes and opportunities by WhatsApp or email.')}
</div>

{h3('F','Photos, videos and learners’ work')}
<p class="small">ZARQ may take photos and videos during classes to share what learners are learning. Please choose what you are comfortable with. You can change your mind at any time.</p>
<div class="checks" style="flex-direction:column;gap:2mm">
{ck('m_yes','Yes: the learner may appear in photos and videos that ZARQ publishes.')}
{ck('m_noface','Only where the learner’s face cannot be seen (for example hands, screens or projects).')}
{ck('m_no','No: please do not publish photos or videos of the learner.')}
{ck('m_name','ZARQ may use the learner’s first name with published photos or work (never the surname or school for learners under 18).')}
{ck('m_work','ZARQ may share projects the learner creates, credited as agreed.')}
</div>
<div class="sig" style="margin-top:3mm">{row(fld('pr_sig','Signature of learner (18 and over) or parent or guardian',1.6), fld('pr_name','Name',1.6), fld('pr_date','Date',1))}</div>
"""))

# ---------------- Page 8: code of conduct and signatures ----------------
pages.append(page(8, 'Code of conduct and agreement', f"""
<div class="eyebrow">Form 05 · Every learner</div>
<h2>Code of conduct</h2>
<p class="muted">Smart with tech. Kind with people. As a ZARQ learner, I will:</p>
<div class="cols" style="margin-top:2mm">
<ul class="terms">
<li><b>Show respect</b> to every learner, facilitator and visitor, in person and online.</li>
<li><b>Be kind online.</b> No bullying, hurtful messages, hate speech or sharing of other people's images or details without permission.</li>
<li><b>Be on time</b> and let ZARQ know if I cannot attend.</li>
<li><b>Look after equipment</b> and report any damage straight away.</li>
<li><b>Use technology for learning</b> during class, and only visit websites and apps my facilitator allows.</li>
<li><b>Do my own work.</b> I may use AI tools and others' code only when my facilitator allows it, and I will say when I have.</li>
<li><b>Keep myself and others safe:</b> keep passwords and personal details private, and tell a facilitator or trusted adult if something online or in class feels wrong.</li>
<li><b>Not bring</b> alcohol, drugs, weapons or anything unsafe to any ZARQ activity.</li>
<li><b>Help others learn</b>, share ideas and ask questions.</li>
</ul>
</div>

{h3('✓','Agreement and signatures')}
<div class="box small">By signing below, I confirm that I have read and understood the programme terms (pages 5 and 6) and this code of conduct, and I agree to follow them. For learners under 18, the parent or guardian confirms that they have explained these terms to the learner and agrees to them on the learner's behalf.</div>
<div class="sig">
{row(fld('a_lsig','Learner signature',1.6), fld('a_lname','Learner name',1.6), fld('a_ldate','Date',1))}
{row(fld('a_psig','Parent or guardian signature (under 18)',1.6), fld('a_pname','Parent or guardian name',1.6), fld('a_pdate','Date',1))}
</div>

<div class="box ink small" style="margin-top:4mm">
<span class="eyebrow" style="color:#b9bcc6">For ZARQ</span>
<p style="margin-top:1.5mm">Accepted on behalf of ZARQ (PTY) LTD.</p>
<div class="sig">{row(fld('z_sig','Signature',1.6), fld('z_name','Name and role',1.6), fld('z_date','Date',1))}</div>
</div>
"""))

doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>ZARQ Academy registration pack</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
open(os.path.join(HERE, 'pack.html'), 'w').write(doc)
print('pages', len(pages))
