from pathlib import Path
import re

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "India_Rainfall_Record_Project_Report.md"
OUTPUT = HERE / "India_Rainfall_Record_Comprehensive_Project_Report_Final.docx"

def shade(cell, color):
    node = OxmlElement("w:shd")
    node.set(qn("w:fill"), color)
    cell._tc.get_or_add_tcPr().append(node)

def repeat_header(row):
    node = OxmlElement("w:tblHeader")
    node.set(qn("w:val"), "true")
    row._tr.get_or_add_trPr().append(node)

def inline(p, text):
    pattern = re.compile(r"(\*\*.*?\*\*|\*.*?\*)")
    start = 0
    for m in pattern.finditer(text):
        if m.start() > start:
            p.add_run(text[start:m.start()])
        token = m.group()
        run = p.add_run(token[2:-2] if token.startswith("**") else token[1:-1])
        run.bold = token.startswith("**")
        run.italic = token.startswith("*") and not token.startswith("**")
        start = m.end()
    if start < len(text):
        p.add_run(text[start:])

def add_table(doc, lines):
    rows = []
    for line in lines:
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", x.replace(" ", "")) for x in cells):
            continue
        rows.append(cells)
    table = doc.add_table(rows=0, cols=len(rows[0]))
    table.style = "Table Grid"
    table.autofit = True
    for idx, vals in enumerate(rows):
        row = table.add_row()
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        if idx == 0:
            repeat_header(row)
        for cell, value in zip(row.cells, vals):
            cell.text = ""
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if idx == 0:
                shade(cell, "DCE6F1")
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(value)
            run.font.name = "Aptos"
            run.font.size = Pt(8 if len(vals) >= 5 else 9)
            run.bold = idx == 0
    doc.add_paragraph().paragraph_format.space_after = Pt(1)

def add_page_field(p):
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.add_run("Page ")
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    p._p.append(field)

def main():
    lines = SOURCE.read_text(encoding="utf-8-sig").splitlines()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    sec.top_margin, sec.bottom_margin = Inches(.72), Inches(.68)
    sec.left_margin, sec.right_margin = Inches(.78), Inches(.78)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Aptos", Pt(10.5)
    normal.font.color.rgb = RGBColor(34, 40, 46)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.1
    title = doc.styles["Title"]
    title.font.name, title.font.size, title.font.bold = "Aptos Display", Pt(24), True
    title.font.color.rgb = RGBColor(0, 0, 0)
    # Remove the built-in Title style's decorative border so the cover stays clean.
    title_ppr = title._element.get_or_add_pPr()
    for border in title_ppr.findall(qn("w:pBdr")):
        title_ppr.remove(border)
    title.paragraph_format.space_after = Pt(7)
    subtitle = doc.styles["Subtitle"]
    subtitle.font.name, subtitle.font.size, subtitle.font.italic = "Aptos", Pt(12), True
    subtitle.font.color.rgb = RGBColor(75, 85, 95)
    for name, size in (("Heading 1",16),("Heading 2",12),("Heading 3",11)):
        s=doc.styles[name]
        s.font.name, s.font.size, s.font.bold = "Aptos Display", Pt(size), True
        s.font.color.rgb=RGBColor(31,78,121)
        s.paragraph_format.keep_with_next=True
        s.paragraph_format.space_before=Pt(14 if name=="Heading 1" else 9)
        s.paragraph_format.space_after=Pt(5)
    doc.styles["Caption"].font.name="Aptos"
    doc.styles["Caption"].font.size=Pt(9)
    doc.styles["Caption"].font.color.rgb=RGBColor(65,70,74)
    head=sec.header.paragraphs[0]
    head.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    run=head.add_run("India rainfall record project")
    run.font.size=Pt(8)
    add_page_field(sec.footer.paragraphs[0])

    title_done=False
    subtitle_done=False
    i=0
    while i < len(lines):
        line=lines[i].strip()
        if not line:
            i+=1; continue
        if line.startswith("|"):
            block=[]
            while i<len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip()); i+=1
            add_table(doc,block); continue
        im=re.fullmatch(r"!\[(.*?)\]\((.*?)\)",line)
        if im:
            caption,rel=im.groups()
            image=(HERE/rel).resolve()
            if not image.exists(): raise FileNotFoundError(image)
            p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next=True
            pic=p.add_run().add_picture(str(image),width=Inches(5.8))
            pic._inline.docPr.set("descr",caption)
            cp=doc.add_paragraph(style="Caption"); cp.alignment=WD_ALIGN_PARAGRAPH.CENTER
            cp.paragraph_format.space_after=Pt(10); cp.add_run(caption)
            i+=1; continue
        if line.startswith("# "):
            if not title_done:
                p=doc.add_paragraph(style="Title"); inline(p,line[2:].strip()); title_done=True
            else:
                p=doc.add_paragraph(style="Heading 1"); inline(p,line[2:].strip())
            i+=1; continue
        if line.startswith("## "):
            txt=line[3:].strip()
            if title_done and not subtitle_done:
                p=doc.add_paragraph(style="Subtitle"); inline(p,txt); subtitle_done=True
            else:
                p=doc.add_paragraph(style="Heading 1"); inline(p,txt)
            i+=1; continue
        if line.startswith("### "):
            p=doc.add_paragraph(style="Heading 2"); inline(p,line[4:].strip()); i+=1; continue
        if line.startswith("- "):
            p=doc.add_paragraph(style="List Bullet"); inline(p,line[2:]); i+=1; continue
        if re.match(r"\d+\. ",line):
            p=doc.add_paragraph(); inline(p,line); i+=1; continue
        p=doc.add_paragraph(); inline(p,line); i+=1
    doc.core_properties.title="India rainfall record analysis project report"
    doc.core_properties.subject="Summary of completed observational analyses through 3 December 2026"
    doc.core_properties.keywords="India, rainfall, records, RX1, RX3, project report"
    doc.save(OUTPUT)
    print(OUTPUT)

if __name__=="__main__":
    main()
