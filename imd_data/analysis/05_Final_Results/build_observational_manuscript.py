from pathlib import Path
import re

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "Observational_Manuscript.md"
OUTPUT = HERE / "Observational_Manuscript.docx"


def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        if edge not in kwargs:
            continue
        tag = "w:" + edge
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        for key, value in kwargs[edge].items():
            element.set(qn("w:" + key), str(value))


def add_inline(paragraph, text):
    pattern = re.compile(r"(\*\*.*?\*\*|\*.*?\*)")
    position = 0
    for match in pattern.finditer(text):
        if match.start() > position:
            paragraph.add_run(text[position : match.start()])
        token = match.group(0)
        if token.startswith("**"):
            run = paragraph.add_run(token[2:-2])
            run.bold = True
        else:
            run = paragraph.add_run(token[1:-1])
            run.italic = True
        position = match.end()
    if position < len(text):
        paragraph.add_run(text[position:])


def add_table(document, rows):
    table = document.add_table(rows=0, cols=len(rows[0]))
    table.style = "Table Grid"
    table.autofit = True
    border = {"val": "single", "sz": "4", "color": "B8C5D1"}
    for row_index, values in enumerate(rows):
        cells = table.add_row().cells
        for cell, value in zip(cells, values):
            cell.text = ""
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(1)
            if row_index == 0:
                shade_cell(cell, "DCE6F1")
            run = p.add_run(value)
            run.font.name = "Cambria"
            run.font.size = Pt(8.5)
            if row_index == 0:
                run.bold = True
            set_cell_border(
                cell,
                top=border,
                bottom=border,
                left=border,
                right=border,
            )
    document.add_paragraph().paragraph_format.space_after = Pt(0)


def add_image(document, line):
    match = re.fullmatch(r"!\[(.*?)\]\((.*?)\)", line)
    if not match:
        return False
    caption, relative_path = match.groups()
    image_path = (HERE / relative_path).resolve()
    if not image_path.exists():
        raise FileNotFoundError(image_path)
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.keep_with_next = True
    run = paragraph.add_run()
    picture = run.add_picture(str(image_path), width=Inches(6.1))
    doc_pr = picture._inline.docPr
    doc_pr.set("descr", caption)
    cap = document.add_paragraph(style="Caption")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.keep_with_next = False
    cap.paragraph_format.space_after = Pt(10)
    cap.add_run(caption)
    return True


def parse_table(lines):
    parsed = []
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells):
            continue
        parsed.append(cells)
    return parsed


def main():
    source_text = SOURCE.read_text(encoding="utf-8-sig")
    document = Document()
    section = document.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.72)
    section.bottom_margin = Inches(0.72)
    section.left_margin = Inches(0.82)
    section.right_margin = Inches(0.82)

    normal = document.styles["Normal"]
    normal.font.name = "Cambria"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(30, 35, 40)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.12

    title_style = document.styles["Title"]
    title_style.font.name = "Cambria"
    title_style.font.size = Pt(23)
    title_style.font.bold = True
    title_style.font.color.rgb = RGBColor(0, 0, 0)
    title_style.paragraph_format.space_after = Pt(5)

    subtitle_style = document.styles["Subtitle"]
    subtitle_style.font.name = "Cambria"
    subtitle_style.font.size = Pt(12)
    subtitle_style.font.italic = True
    subtitle_style.font.color.rgb = RGBColor(60, 68, 77)
    subtitle_style.paragraph_format.space_after = Pt(14)

    for name, size in (("Heading 1", 15), ("Heading 2", 12), ("Heading 3", 11)):
        style = document.styles[name]
        style.font.name = "Cambria"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor(28, 58, 88)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.space_before = Pt(12 if name == "Heading 1" else 8)
        style.paragraph_format.space_after = Pt(4)

    document.styles["Caption"].font.name = "Cambria"
    document.styles["Caption"].font.size = Pt(9)
    document.styles["Caption"].font.color.rgb = RGBColor(55, 60, 65)

    lines = source_text.splitlines()
    i = 0
    title_added = False
    subtitle_added = False
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("| "):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            add_table(document, parse_table(block))
            continue
        if add_image(document, line):
            i += 1
            continue
        if line.startswith("# "):
            paragraph = document.add_paragraph(style="Title" if not title_added else "Heading 1")
            if not title_added:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
                title_added = True
            add_inline(paragraph, line[2:].strip())
            i += 1
            continue
        if line.startswith("## "):
            text = line[3:].strip()
            if title_added and not subtitle_added and not re.match(r"\d+\.", text):
                paragraph = document.add_paragraph(style="Subtitle")
                add_inline(paragraph, text)
                subtitle_added = True
            else:
                paragraph = document.add_paragraph(style="Heading 1")
                add_inline(paragraph, text)
            i += 1
            continue
        if line.startswith("### "):
            paragraph = document.add_paragraph(style="Heading 2")
            add_inline(paragraph, line[4:].strip())
            i += 1
            continue
        if line.startswith("**") and line.endswith("**") and len(line) > 4:
            paragraph = document.add_paragraph()
            paragraph.paragraph_format.keep_with_next = True
            run = paragraph.add_run(line[2:-2])
            run.bold = True
            run.font.name = "Cambria"
            run.font.size = Pt(9.5)
            i += 1
            continue
        paragraph = document.add_paragraph()
        add_inline(paragraph, line)
        i += 1

    document.core_properties.title = "Recent rainfall records over India"
    document.core_properties.subject = "Observational analysis of Indian rainfall records, 1901 to 2024"
    document.core_properties.keywords = "rainfall, records, India, RX1, RX3, permutation"
    document.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
