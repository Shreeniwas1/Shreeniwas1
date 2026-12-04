# Builds the profile README panels in the Blue Pencil style.
#   python build.py          -> writes assets/*.svg and README.md
# Reuses the art and helpers from the blue-pencil skill (examples/readme).
import os, sys
SK = os.path.expanduser('~/.claude/skills/blue-pencil')
sys.path[:0] = [os.path.join(SK, 'scripts'), os.path.join(SK, 'examples', 'readme')]
from pencil import *
import gen as G   # the original profile generator: work rows, stack, link cells

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'assets') + os.sep

# ---------------- opening ----------------
TOP = 'BTech CS, VIT-AP ’27 · India'
INTRO = ('Full-stack developer and software architect building practical web products, developer tools, and automation. '
         'BTech Computer Science, VIT-AP, class of 2027. India. Open to work. ' + ' '.join(G.FOCUS))

def intro(m):
    if not m:
        p = Panel(860, 366, INTRO, 3); p.corners = '12'; r = p.r; x = 48
        p.text(x, 64, TOP, 15, 'regular', MUTE); p.add(hand(r, 812, 66, 'open to work', 31, anchor='end', rot=-1)); p.add(loop(r, 742, 58, 86, 21, 1.2, w=2))
        s = 42; ls = -1.1
        for i, t in enumerate(['Full-stack developer and software', 'architect building practical web products,', 'developer tools, and automation.']): p.text(x, 142 + i * 52, t, s, 'light', INK, ls)
        a = x + width('light', 'architect building ', s, ls); b = width('light', 'practical', s, ls); p.add(loop(r, a + b / 2, 183, b / 2 + 11, 27, 1.1, w=2.1, start=-2.0))
        w = width('light', 'developer tools', s, ls); p.add(pencil(r, [(x, 257), (x + w * .35, 254), (x + w * .7, 257), (x + w, 253)], 2.4, passes=2))
        p.add(arrow(r, [(x + 150, 300), (x + 116, 296), (x + 98, 284), (x + 96, 266)])); p.add(hand(r, x + 160, 311, 'incl. one desktop cat', 31, rot=-2))
        for i, t in enumerate(G.FOCUS): p.text(490, 284 + i * 24, t, 16, 'regular', MUTE, 0)
    else:
        p = Panel(400, 470, INTRO, 3); p.corners = '12'; r = p.r; x = 24
        p.text(x, 46, 'VIT-AP ’27 · India', 15, 'regular', MUTE); p.add(hand(r, 372, 49, 'open to work', 29, anchor='end', rot=-1)); p.add(loop(r, 308, 41, 78, 19, 1.2, w=1.9))
        s = 32; ls = -.8
        for i, t in enumerate(['Full-stack developer', 'and software architect', 'building practical web', 'products, developer tools,', 'and automation.']): p.text(x, 112 + i * 40, t, s, 'light', INK, ls)
        a = x + width('light', 'building ', s, ls); b = width('light', 'practical', s, ls); p.add(loop(r, a + b / 2, 183, b / 2 + 12, 21, 1.12, w=2))
        a = x + width('light', 'products, ', s, ls); w = width('light', 'developer tools', s, ls); p.add(pencil(r, [(a, 241), (a + w * .4, 239), (a + w, 240)], 2.2, passes=2))
        p.add(arrow(r, [(a + 36, 314), (a + 70, 306), (a + 90, 290), (a + 92, 250)])); p.add(hand(r, a - 26, 338, 'incl. one desktop cat', 29, rot=-2))
        for i, t in enumerate(G.FOCUS): p.text(x, 386 + i * 25, t, 16.5, 'regular', MUTE, 0)
    return p

# ---------------- at a glance: what recruiters look for ----------------
FACTS = [
    ('Looking for', ['Internships and full-time software roles'], ['Internships and full-time', 'software roles']),
    ('Education', ['BTech Computer Science, VIT-AP, 2027 · CGPA 8.19'], ['BTech Computer Science,', 'VIT-AP, 2027 · CGPA 8.19']),
    ('Experience', ['Co-Lead, Technical Team, Next Nexus club'], ['Co-Lead, Technical Team,', 'Next Nexus club']),
    ('Recognition', ['Best Local Impact, NASA Space Apps 2024'], ['Best Local Impact,', 'NASA Space Apps 2024']),
    ('Certified', ['AWS Academy Cloud Foundations, Cloud Architecting'], ['AWS Academy Cloud', 'Foundations, Cloud Architecting']),
]
FACTS_ALT = 'At a glance. ' + ' '.join('%s: %s.' % (a, ' '.join(b)) for a, b, _ in FACTS)

def glance(m):
    if not m:
        p = Panel(860, 262, FACTS_ALT, 50); r = p.r; p.add(line(r, 40, .8, 818, .8, 1.5))
        x, vx, y0, dy = 48, 220, 62, 42
        for i, (a, b, _) in enumerate(FACTS):
            y = y0 + i * dy; p.text(x, y, a, 15, 'regular', MUTE); p.text(vx, y, b[0], 19, 'regular', INK, -.2)
        # experience row: underline the title, note what it took
        y = y0 + 2 * dy; w = width('regular', 'Co-Lead', 19, -.2)
        p.add(pencil(r, [(vx - 1, y + 9), (vx + w * .5, y + 7.5), (vx + w + 2, y + 9.5)], 1.8, passes=2))
        p.add(hand(r, 812, y + 2, 'promoted from member', 29, anchor='end', rot=-2))
    else:
        p = Panel(400, 452, FACTS_ALT, 50); r = p.r; p.add(line(r, 22, .8, 378, .8, 1.5))
        x, y = 24, 46
        for i, (a, _, b) in enumerate(FACTS):
            p.text(x, y, a, 14.5, 'regular', MUTE)
            for j, t in enumerate(b): p.text(x, y + 26 + j * 23, t, 17, 'regular', INK, -.2)
            if i == 2:
                w = width('regular', 'Co-Lead', 17, -.2); yy = y + 26
                p.add(pencil(r, [(x - 1, yy + 8), (x + w * .5, yy + 6.5), (x + w + 2, yy + 8.5)], 1.7, passes=2))
                p.add(hand(r, 376, y + 2, 'promoted from member', 24, anchor='end', rot=-2))
            y += 26 + len(b) * 23 + 14
    return p

# ---------------- also built (pinned below, so one line each) ----------------
ALSO = [
    ('Pixel Pet', 'A desktop pet that tracks tasks and focus. Rust.'),
    ('StopSpoti', 'Pauses Spotify when another app plays sound. Python.'),
    ('ProFarm', 'Crop, rainfall and yield maps for farmers. NASA Space Apps.'),
]
ALSO_ALT = 'Also built, pinned below. ' + ' '.join('%s: %s' % q for q in ALSO)

def also(m):
    if not m:
        p = Panel(860, 214, ALSO_ALT, 60); r = p.r; p.add(line(r, 40, .8, 818, .8, 1.5))
        x = 48; p.text(x, 56, 'Also built', 15, 'regular', MUTE)
        w = width('regular', 'Also built', 15); p.add(pencil(r, [(x - 1, 66), (x + w * .5, 64.5), (x + w + 3, 66.5)], 1.7))
        for i, (n, d) in enumerate(ALSO):
            y = 104 + i * 38; p.text(x, y, n, 21, 'regular', INK, -.3); p.text(200, y, d, 16.5, 'regular', BODY)
        p.add(hand(r, 812, 58, 'pinned below', 30, anchor='end', rot=-2))
        p.add(arrow(r, [(760, 74), (772, 108), (790, 150), (796, 188)], head=10))
    else:
        p = Panel(400, 330, ALSO_ALT, 60); r = p.r; p.add(line(r, 22, .8, 378, .8, 1.5))
        x = 24; p.text(x, 46, 'Also built', 14.5, 'regular', MUTE)
        w = width('regular', 'Also built', 14.5); p.add(pencil(r, [(x - 1, 56), (x + w * .5, 54.5), (x + w + 3, 56.5)], 1.7))
        p.add(hand(r, 376, 48, 'pinned below', 26, anchor='end', rot=-2))
        DM = [['A desktop pet that tracks', 'tasks and focus. Rust.'], ['Pauses Spotify when another', 'app plays sound. Python.'], ['Crop, rainfall and yield maps', 'for farmers. NASA Space Apps.']]
        y = 92
        for (n, _), d in zip(ALSO, DM):
            p.text(x, y, n, 19, 'regular', INK, -.3)
            for j, t in enumerate(d): p.text(x, y + 23 + j * 21, t, 15.5, 'regular', BODY)
            y += 80
    return p

# ---------------- README ----------------
GH = 'https://github.com/Shreeniwas1'
LI = 'https://www.linkedin.com/in/shreeniwas-b-790262218/'
SITE = 'https://devlogue.pages.dev/'
CV = 'https://devlogue.pages.dev/resume.pdf'

PLAIN = '''
<details>
<summary><sub>Plain text</sub></summary>

Full-stack developer building practical web products, developer tools, and automation. Based in India, open to internships and full-time software roles.

| | |
|:--|:--|
| Looking for | Internships and full-time software roles |
| Education | BTech Computer Science, VIT-AP University, 2027 · CGPA 8.19 |
| Experience | Co-Lead, Technical Team, Next Nexus club, VIT-AP (promoted from member) |
| Recognition | Best Local Impact, NASA Space Apps 2024 |
| Certified | AWS Academy Cloud Foundations, Cloud Architecting |

**Building now:** [ThreadCase](https://threadcase.in): pin sources to a board, join them with string, and share the finished case. TypeScript, React, Durable Objects.

**Also built** (pinned below): [Pixel Pet](https://pixel-pet.pages.dev) · [StopSpoti](https://github.com/Shreeniwas1/stopspoti) · [ProFarm](https://github.com/Shreeniwas1/ProFarm-NASA-space-apps-)

**Skills:** Java, Python, C++, JavaScript, TypeScript · React, Next.js · Node.js, SQL, Supabase · AWS, Docker, Git

[LinkedIn](%s) · [Portfolio](%s) · [Résumé](%s)

</details>
''' % (LI, SITE, CV)

if __name__ == '__main__':
    for m, sx in ((0, ''), (1, '-m')):
        intro(m).save(OUT + 'intro%s.svg' % sx)
        glance(m).save(OUT + 'glance%s.svg' % sx)
        G.work(0, m).save(OUT + 'work-threadcase%s.svg' % sx)
        also(m).save(OUT + 'also%s.svg' % sx)
        G.stack(m).save(OUT + 'stack%s.svg' % sx)
        for a in (('hire-me', 'Hire me', 292.4, 136, '4', 1), ('portfolio', 'Portfolio', 283.8, 132, '', 0), ('resume', 'Résumé', 283.8, 132, '3', 0)):
            G.link(*a, m).save(OUT + 'link-%s%s.svg' % (a[0], sx))
    tc = G.work(0, 0).alt
    md = readme_sheet(
        rows=[('intro', SITE, INTRO), ('glance', CV, FACTS_ALT), ('work-threadcase', 'https://threadcase.in', tc),
              ('also', GH + '?tab=repositories', ALSO_ALT), ('stack', SITE, G.stack(0).alt)],
        cells=[('link-hire-me', LI, 'Hire me', '34%'), ('link-portfolio', SITE, 'Portfolio', '33%'), ('link-resume', CV, 'Résumé', '33%')])
    with open(os.path.join(HERE, 'README.md'), 'w', encoding='utf-8', newline='\n') as f: f.write(md + PLAIN)
    print('README.md written')
