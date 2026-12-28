# Editable Word file (script + storyboard). Called by build.js: make_docx.py <tmpdir> <out.docx>
import sys, json
from docx import Document
from docx.shared import Cm, Pt
from docx.oxml.ns import qn

tmp, out = sys.argv[1], sys.argv[2]
d = json.load(open(tmp + '/data.json', encoding='utf-8'))
doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(1.6)
# Tahoma covers Thai in Word
for name in ('Normal', 'Title', 'Heading 1', 'Heading 2', 'List Bullet'):
    rpr = doc.styles[name].element.get_or_add_rPr()
    fonts = rpr.get_or_add_rFonts()
    for k in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        fonts.set(qn(k), 'Tahoma')
    for k in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):
        fonts.attrib.pop(qn(k), None)
doc.styles['Normal'].font.size = Pt(11)

doc.add_heading(d['title'], 0)
doc.add_heading('Script', 1)
for sc in d['scenes']:
    doc.add_heading(f"{sc['h']}  ({sc['t']})", 2)
    for para in sc['n'].strip().split('\n\n'):
        doc.add_paragraph(para)

doc.add_page_break()
doc.add_heading('Storyboard', 1)
n = 0
for sc in d['scenes']:
    doc.add_heading(f"{sc['h']}  ({sc['t']})", 2)
    t = doc.add_table(rows=1, cols=3)
    t.style = 'Table Grid'
    for c, label in zip(t.rows[0].cells, ('Frame', 'What we see', 'Footage')):
        c.text = label
    for _, big, what, fid in sc['s']:
        n += 1
        row = t.add_row().cells
        row[0].paragraphs[0].add_run().add_picture(f'{tmp}/{n}.png', width=Cm(6))
        row[0].add_paragraph(f'{n}. {big}')
        row[1].text = what
        row[2].text = fid
    for row in t.rows:
        for c, w in zip(row.cells, (Cm(6.4), Cm(9), Cm(2.2))):
            c.width = w

doc.add_heading('Real footage to film', 1)
t = doc.add_table(rows=0, cols=3)
t.style = 'Table Grid'
for f in d['footage']:
    for c, v in zip(t.add_row().cells, f):
        c.text = v
for row in t.rows:
    for c, w in zip(row.cells, (Cm(1.6), Cm(13.5), Cm(2.2))):
        c.width = w
doc.add_paragraph('Graphics: ' + d['graphics'])
doc.add_heading('Check before recording', 1)
for c in d['check']:
    doc.add_paragraph(c, style='List Bullet')
doc.add_heading('Sources', 1)
for a, u in d['sources']:
    doc.add_paragraph(f'{a}: {u}', style='List Bullet')
doc.save(out)
