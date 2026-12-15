"""ZARQ Academy learner documents, same formal edition as the registration pack.

  ZA-06  Confirmation of placement (letter, 1 page)   -> placement.html
  ZA-07  Learner pass (8 cards per A4, front + back)   -> pass.html
  ZA-08  Skills and pathways guide (learner handout)   -> skills.html

Usage:  python3 build_docs.py                 (blank templates)
        python3 build_docs.py learner.json    (filled letter + pass for one learner)
Then render each HTML with:  node render.cjs $PWD/<file>.html   (writes design.pdf; rename it)

learner.json keys: name, number, group, areas (list), delivery, issued, valid
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build.py')).read()
exec(src[:src.index('\npages = []')])  # CSS, seal(), esc(), frm(), r(), part(), blk() ...

REV = 'Rev. 1 · December 2026'
GROUPS = {'ZARQ Juniors': ('5 to 12', '#A0D2D6'), 'ZARQ Youth': ('13 to 17', '#B3AAD2'),
          'ZARQ Future': ('18 to 30', '#E4AEB1')}

EXTRA = """
.val{font-size:10.5pt;padding:.6mm 0 1.6mm;min-height:6.2mm}
.val.blank{min-height:6.2mm}
.lt p{font-size:9.8pt;line-height:1.55;margin:0 0 3mm}
.lt .to{font-size:9.8pt;line-height:1.5;margin:0 0 3mm}
.meta{display:flex;justify-content:space-between;font-family:GM;font-size:7.2pt;letter-spacing:.1em;text-transform:uppercase;color:#444;margin-bottom:5mm}
ul.nx{margin:0 0 3mm 5mm;font-size:9.4pt;line-height:1.5}
ul.nx li{margin-bottom:1.2mm}
.sigblock{display:flex;gap:6mm;align-items:flex-end;margin-top:2mm}
.sigblock .who{flex:1}
.sigline{border-bottom:.6pt solid #111;height:11mm;width:70mm;margin-bottom:1.6mm}
.who .nm{font-family:IS;font-size:15pt;line-height:1.1}
.who .ds{font-family:GM;font-size:7pt;letter-spacing:.12em;text-transform:uppercase;color:#444;margin-top:.8mm}

/* pass sheet */
.sheet{display:grid;grid-template-columns:85.6mm 85.6mm;grid-auto-rows:54mm;gap:3mm 6mm;justify-content:center;margin-top:2mm}
.card{width:85.6mm;height:54mm;border:.4pt dashed #999;border-radius:3mm;position:relative;overflow:hidden;background:#fff}
.card .band{position:absolute;left:0;top:0;bottom:0;width:4mm}
.card .in2{position:absolute;left:7mm;right:4.5mm;top:4mm;bottom:3.5mm}
.cf .top{display:flex;align-items:center;gap:2mm}
.cf .top .t{font-family:IS;font-size:13pt;line-height:1;letter-spacing:.04em}
.cf .top .k{margin-left:auto;font-family:GM;font-size:5.6pt;letter-spacing:.16em;text-transform:uppercase;border:.5pt solid #111;padding:.5mm 1.4mm}
.cf .body{display:flex;gap:3.2mm;margin-top:3mm}
.cf .ph{width:19mm;height:24mm;border:.5pt solid #111;flex:none;display:flex;align-items:center;justify-content:center;font-family:GM;font-size:5pt;letter-spacing:.12em;color:#888;text-transform:uppercase;text-align:center}
.cf .rows{flex:1;min-width:0}
.cf .l{font-family:GM;font-size:5pt;letter-spacing:.14em;text-transform:uppercase;color:#555;margin-top:.6mm}
.cf .v{font-size:8.4pt;line-height:1.2;border-bottom:.4pt solid #bbb;min-height:4.2mm;padding-bottom:.4mm;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.cf .v.nm{font-family:IS;font-size:11pt}
.cf .ft{position:absolute;left:0;right:0;bottom:0;font-family:GM;font-size:4.8pt;letter-spacing:.1em;color:#666;text-transform:uppercase}
.cb2 .h{font-family:GM;font-size:5.8pt;letter-spacing:.16em;text-transform:uppercase;margin-bottom:1.4mm}
.cb2 ol{margin:0 0 0 3.4mm;font-size:6.5pt;line-height:1.38}
.cb2 .ret{position:absolute;left:0;right:0;bottom:0;border-top:.4pt solid #111;padding-top:1.2mm;font-size:6.1pt;line-height:1.35}
.cb2 .ret b{font-weight:600}
.cut{font-family:GM;font-size:6.4pt;letter-spacing:.1em;color:#666;text-transform:uppercase;text-align:center;margin-top:2mm}

/* skills guide */
table.sk{width:100%;border-collapse:collapse;font-size:8.5pt;margin:1mm 0 2mm}
table.sk th{font-family:GM;font-weight:500;font-size:6.6pt;letter-spacing:.12em;text-transform:uppercase;text-align:left;border-bottom:.6pt solid #111;padding:1.4mm 2.5mm 1.4mm 0}
table.sk td{padding:1.7mm 2.5mm 1.7mm 0;border-bottom:.4pt solid #bbb;vertical-align:top;line-height:1.4}
table.sk td:first-child{font-weight:600;width:34mm}
table.sk td.u{font-family:GM;font-size:7.4pt;white-space:nowrap}
.ex{border:.6pt solid #111;padding:2.4mm 3.2mm;font-size:8.6pt;line-height:1.5;margin:1.4mm 0 2.4mm}
.ex .eh{font-family:GM;font-size:6.6pt;letter-spacing:.14em;text-transform:uppercase;color:#444;margin-bottom:1mm}
"""


def foot2(formno, n, total):
    return (f'<div class="foot"><span>ZARQ (PTY) LTD · Reg. no. 2026/828877/07 · {esc(formno)}</span>'
            f'<span>{REV} · Page {n} of {total}</span></div>')


def letterhead():
    return f"""<div class="lh">{seal(27, uid='lh')}
  <div><div class="name">ZARQ</div><div class="legal">ZARQ (PTY) LTD · Reg. no. 2026/828877/07</div></div>
  <div class="addr">Maluti, Matatiele<br>Eastern Cape, South Africa<br>info@zarq.co.za<br>073 028 6401<br>zarq.co.za</div>
</div><div class="rule2"></div>"""


def cell(label, value, flex=1):
    v = esc(value) if value else ''
    return (f'<div class="c" style="flex:{flex}"><span class="lab">{esc(label)}</span>'
            f'<div class="val{"" if v else " blank"}">{v}</div></div>')


def doc(title, pages):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(title)}</title>'
            f'<style>{CSS}{EXTRA}</style></head><body>{"".join(pages)}</body></html>')


# ---------------- ZA-06 Confirmation of placement ----------------
def placement(L):
    blank = not L.get('name')
    name = L.get('name', '')
    first = name.split()[0] if name else ''
    group = L.get('group', '')
    ages = GROUPS.get(group, ('', ''))[0]
    areas = ', '.join(L.get('areas', []))
    greet = f'Dear {esc(first)},' if first else 'Dear ____________________,'
    grp_txt = f'<b>{esc(group)}</b> group (ages {ages})' if group else 'the group shown below'
    body = f"""{letterhead()}
<div class="meta"><span>Form ZA-06 · Confirmation of placement</span><span>Learner no. {esc(L.get('number','')) or '__________'} · Issued {esc(L.get('issued','')) or '__________'}</span></div>
<div class="lt">
<div class="to">{esc(name) if name else '________________________________'}<br>{esc(L.get('address','')) or ''}</div>
<h1>Confirmation of placement</h1>
<p>{greet}</p>
<p>Thank you for completing your registration pack. We are pleased to confirm your place in the <b>first cohort of ZARQ Academy</b>, in the {grp_txt}.</p>
{frm(r(cell('Learner full name', name, 2), cell('Learner number', L.get('number',''), 1)),
     r(cell('Learner group', f'{group} ({ages})' if group else '', 1.3), cell('Delivery', L.get('delivery',''), 1.7)),
     r(cell('Learning areas', areas, 1)),
     r(cell('Programme year', L.get('valid',''), 1), cell('Start date and schedule', 'Being finalised' if not blank else '', 1), cell('Cost', 'Free' if not blank else '', .7)))}
<p style="margin-top:4mm">ZARQ Academy is free. Devices and robotics kits are provided during classes. Your start date, class schedule and venue details are being finalised, and we will share them with you in writing as soon as they are confirmed.</p>
<div class="part"><span>What happens next</span></div>
<ul class="nx">
<li>You will receive your <b>ZARQ Academy learner pass</b> before your first in-person class. Please bring it to every class.</li>
<li>Your learner number appears on your pass and on any ZARQ certificate you earn. Please keep this letter for your records.</li>
<li>Learners who meet the attendance and project requirements of a course receive a ZARQ certificate of completion, as set out in Form ZA-03.</li>
<li>If your contact details change, or you can no longer take up your place, please let us know on 073 028 6401 or info@zarq.co.za.</li>
</ul>
<p>We look forward to learning and building with you.</p>
<p>Kind regards,</p>
<div class="sigblock"><div class="who"><div class="sigline"></div><div class="nm">Lesedi Siyaya</div><div class="ds">Founder &amp; Director · ZARQ (PTY) LTD</div></div>
<div class="stamp"><div class="seal-slot" style="width:30mm;height:30mm">{seal(19, uid='st')}<span>Official stamp</span></div></div></div>
</div>"""
    return doc('ZARQ Academy confirmation of placement',
               [f'<section class="page"><div class="wmark">{seal(150, ring=False, uid="w")}</div>{body}{foot2("Form ZA-06", 1, 1)}</section>'])


# ---------------- ZA-07 Learner pass ----------------
def card_front(L, uid):
    group = L.get('group', '')
    col = GROUPS.get(group, ('', '#DAD5EC'))[1]
    def row(l, v, cls=''):
        return f'<div class="l">{l}</div><div class="v {cls}">{esc(v) if v else "&nbsp;"}</div>'
    return f"""<div class="card cf"><div class="band" style="background:{col}"></div><div class="in2">
<div class="top">{seal(8.5, uid=uid)}<span class="t">ZARQ Academy</span><span class="k">Learner pass</span></div>
<div class="body"><div class="ph">Learner<br>photo</div><div class="rows">
{row('Name', L.get('name',''), 'nm')}{row('Learner no.', L.get('number',''))}{row('Group', group)}{row('Valid', L.get('valid',''))}
</div></div>
<div class="ft">ZARQ (PTY) LTD · Reg. 2026/828877/07 · Matatiele</div>
</div></div>"""


def card_back():
    return """<div class="card cb2"><div class="band" style="background:#111"></div><div class="in2">
<div class="h">Rules for in-person classes</div>
<ol><li>Bring this pass to every class and show it on arrival.</li>
<li>This pass is personal. Do not lend it to anyone.</li>
<li>Arrive on time and sign the attendance register.</li>
<li>Look after ZARQ devices and kits, and report any damage.</li>
<li>Follow the ZARQ code of conduct (Form ZA-05).</li></ol>
<div class="ret"><b>Lost or found?</b> Please contact ZARQ on 073 028 6401 or info@zarq.co.za. If found, please return this pass to ZARQ, Maluti, Matatiele.</div>
</div></div>"""


def passes(L, count=8):
    learners = [L] * count
    fronts = ''.join(card_front(x, f'c{i}') for i, x in enumerate(learners))
    # backs in mirrored column order so they line up when printed double-sided (flip on long edge)
    backs = ''.join(card_back() for _ in learners)
    intro = ('<p class="intro small" style="margin-bottom:1mm">Print page 1 and page 2 double-sided (flip on long edge) on card, or print both and glue back to back. '
             'Cut along the dashed lines, add the learner photo and laminate. Each card is bank-card size (85.6 × 54 mm).</p>')
    p1 = f'<section class="page">{runhead("Form ZA-07", "Learner pass · Front", "r1")}{intro}<div class="sheet">{fronts}</div>{foot2("Form ZA-07", 1, 2)}</section>'
    p2 = f'<section class="page">{runhead("Form ZA-07", "Learner pass · Back", "r2")}{intro}<div class="sheet">{backs}</div>{foot2("Form ZA-07", 2, 2)}</section>'
    return doc('ZARQ Academy learner pass', [p1, p2])


# ---------------- ZA-08 Skills and pathways guide ----------------
def skills():
    areas = [
        ('Coding', 'Logic, sequences, loops and conditions; writing and fixing simple programs; Scratch, then Python or JavaScript for older groups.', 'Working programs and games you built yourself.'),
        ('Robotics and electronics', 'Circuits, sensors, motors and simple controllers; building and programming robots safely.', 'A robot or device you designed, built and tested.'),
        ('AI literacy', 'What AI is and is not; using AI tools responsibly; prompts, checking answers and protecting privacy.', 'A project that uses AI tools, with honest notes on how you used them.'),
        ('App and web development', 'How websites and apps work; HTML, CSS and basic JavaScript; planning, building and publishing a simple site.', 'A live website or app you can link to.'),
        ('UI/UX design', 'Designing for real users; sketches, wireframes and simple prototypes; testing ideas with people.', 'Design screens and a short case study.'),
        ('Cybersecurity awareness', 'Strong passwords, scams and phishing, safe use of phones and social media, protecting personal data.', 'A personal security checklist and an awareness project.'),
        ('Digital literacy', 'Using a computer and the internet confidently; email, files, online forms and searching well.', 'Everyday digital tasks done independently.'),
        ('Digital productivity', 'Documents, spreadsheets and presentations; working with cloud tools and sharing work.', 'A CV, a budget sheet and a presentation.'),
        ('Entrepreneurship', 'Spotting problems worth solving, testing an idea, basic costing and pitching.', 'A one-page business idea and a short pitch.'),
    ]
    rows = ''.join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a, b, c in areas)
    free = [
        ('Cisco Networking Academy · Skills for All', 'Free self-paced courses such as Introduction to Cybersecurity, plus networking and programming courses.', 'Digital badge and certificate of completion, on passing', 'skillsforall.com'),
        ('HP LIFE', 'More than 30 free courses in digital business skills, AI, entrepreneurship and communication.', 'Certificate of completion for each course finished', 'life-global.org'),
        ('IBM SkillsBuild', 'Free courses in AI, cybersecurity, data and workplace skills.', 'Digital credentials on completing a course or pathway', 'skillsbuild.org'),
        ('Microsoft Learn', 'Free training modules and learning paths on digital and cloud skills.', 'Badges and trophies on your Learn profile', 'learn.microsoft.com'),
    ]
    frows = ''.join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td class="u">{esc(d)}</td></tr>' for a, b, c, d in free)

    p1 = f"""{letterhead()}
<div class="formno">Form ZA-08 · ZARQ Academy</div>
<h1>Skills and pathways guide</h1>
<p class="intro">This guide explains what you will learn at ZARQ Academy, how your learning is recognised, and how to keep building your skills with free online courses. Keep it with your registration documents.</p>
<div class="part"><b>1</b><span>What you will gain</span></div>
<table class="sk"><tr><th>Learning area</th><th>What you will learn</th><th>What you can show</th></tr>{rows}</table>
<div class="part"><b>2</b><span>How you learn</span></div>
<table class="list">
<tr><td><b>Hands-on classes</b></td><td>Practical sessions in Matatiele and online, with devices and kits provided during classes.</td></tr>
<tr><td><b>Projects and portfolio</b></td><td>Every course ends in something real that you built, which you can show to employers, colleges and clients.</td></tr>
<tr><td><b>Mentorship</b></td><td>Guidance from ZARQ facilitators on your projects, your next steps and your career direction.</td></tr>
<tr><td><b>Career support</b></td><td>Help with your CV, your LinkedIn profile and how to talk about your skills.</td></tr>
</table>"""

    p2 = f"""{runhead('Form ZA-08', 'Skills and pathways guide', 'r1')}
<div class="part"><b>3</b><span>ZARQ certificates</span></div>
<p>Learners who meet the attendance and project requirements of a course receive a <b>ZARQ certificate of completion</b>, issued by ZARQ (PTY) LTD and carrying your learner number. Each certificate lists the skills covered and the project you completed, so you can show exactly what you can do. The requirements are explained at the start of each course.</p>
<div class="note shade">A ZARQ certificate recognises learning completed with ZARQ. It is not a formal qualification registered on the National Qualifications Framework.</div>

<div class="part"><b>4</b><span>Recommended free online learning</span></div>
<p>These well-known organisations offer free online courses that anyone can join with their own free account. They are a good way to go further in the areas you enjoy. Your ZARQ facilitators can help you choose courses, set up your account and keep going.</p>
<table class="sk"><tr><th>Provider</th><th>What you can learn</th><th>What you can earn</th><th>Sign up at</th></tr>{frows}</table>
<p class="small muted">Certificates and badges from these courses are issued by the course provider, under its own rules. Course lists can change, so check the provider's website for what is currently offered.</p>

<div class="part"><b>5</b><span>Adding your learning to LinkedIn and your CV</span></div>
<table class="list">
<tr><td style="width:40mm"><b>LinkedIn · Education</b></td><td>School: ZARQ Academy. Field of study: your learning areas, for example Coding and Cybersecurity awareness.</td></tr>
<tr><td><b>LinkedIn · Licences &amp; certifications</b></td><td>Name: the course on your certificate. Issuing organisation: ZARQ (PTY) LTD. Credential ID: your certificate number. Add certificates and badges from free online courses the same way, with the provider as the issuer.</td></tr>
<tr><td><b>LinkedIn · Projects and Skills</b></td><td>Add each project you built with a short description and a link. List the skills you used, such as Python, HTML or robotics.</td></tr>
<tr><td><b>Your CV</b></td><td>Add a section called "Training and certificates", and a "Projects" section describing what you built and the skills you used.</td></tr>
</table>
<div class="ex"><div class="eh">Example CV entry</div>
<b>ZARQ Academy, Matatiele</b> · Youth technology programme · 2027<br>
Completed hands-on training in coding and cybersecurity awareness, with mentorship from ZARQ facilitators. Built and presented a personal website (link). ZARQ certificate of completion, no. 273000123.</div>
<p class="small">Only list what you have completed. If you are still busy with a course, write "in progress".</p>"""
    pages = [f'<section class="page"><div class="wmark">{seal(150, ring=False, uid="w")}</div>{p1}{foot2("Form ZA-08", 1, 2)}</section>',
             f'<section class="page">{p2}{foot2("Form ZA-08", 2, 2)}</section>']
    return doc('ZARQ Academy skills and pathways guide', pages)


if __name__ == '__main__':
    out = sys.argv[2] if len(sys.argv) > 2 else HERE
    L = json.load(open(sys.argv[1])) if len(sys.argv) > 1 and sys.argv[1] != '-' else {}
    open(os.path.join(out, 'placement.html'), 'w').write(placement(L))
    open(os.path.join(out, 'pass.html'), 'w').write(passes(L, 8 if not L else 2))
    if not L:
        open(os.path.join(out, 'skills.html'), 'w').write(skills())
    print('written to', out)
