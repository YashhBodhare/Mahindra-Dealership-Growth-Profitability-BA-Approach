from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT

def shade(cell, color):
    pr=cell._tc.get_or_add_tcPr()
    node=OxmlElement('w:shd'); node.set(qn('w:fill'),color); pr.append(node)

def table(doc, headers, rows, widths):
    t=doc.add_table(rows=1, cols=len(headers))
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.autofit=False
    borders=OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        e=OxmlElement('w:'+edge); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'5'); e.set(qn('w:color'),'D9D9D9'); borders.append(e)
    t._tbl.tblPr.append(borders)
    for i,width in enumerate(widths): t.columns[i].width=Inches(width)
    for row_index, values in enumerate([headers]+rows):
        cells=t.rows[0].cells if row_index==0 else t.add_row().cells
        trpr=cells[0]._tc.getparent().get_or_add_trPr()
        keep=OxmlElement('w:cantSplit'); trpr.append(keep)
        if row_index==0:
            repeat=OxmlElement('w:tblHeader'); trpr.append(repeat)
        for i,value in enumerate(values):
            c=cells[i]; c.width=Inches(widths[i]); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            margins=OxmlElement('w:tcMar')
            for side,v in [('top',95),('bottom',95),('left',105),('right',105)]:
                x=OxmlElement('w:'+side); x.set(qn('w:w'),str(v)); x.set(qn('w:type'),'dxa'); margins.append(x)
            c._tc.get_or_add_tcPr().append(margins)
            shade(c, '17324D' if row_index==0 else ('F2F5F8' if row_index%2 else 'FFFFFF'))
            p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.08
            p.paragraph_format.keep_with_next=False
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER if widths[i]<0.8 else WD_ALIGN_PARAGRAPH.LEFT
            run=p.add_run(value); run.font.size=Pt(10.3); run.font.color.rgb=RGBColor.from_string('FFFFFF' if row_index==0 else '000000'); run.bold=row_index==0
    after=doc.add_paragraph(); after.paragraph_format.space_after=Pt(6); after.paragraph_format.space_before=Pt(0); after.paragraph_format.line_spacing=1
    after.paragraph_format.keep_with_next=True
    after.add_run().font.size=Pt(2)

def create_document(pages, output_path):
    d=Document(); sec=d.sections[0]
    sec.page_width=Inches(8.5); sec.page_height=Inches(11)
    sec.top_margin=Inches(.62); sec.bottom_margin=Inches(.62)
    sec.left_margin=Inches(.8); sec.right_margin=Inches(.8)
    sec.footer_distance=Inches(.28)
    styles=d.styles
    for name in ['Normal','Title','Subtitle','Heading 1','Heading 2','List Bullet','List Number','Caption']:
        st=styles[name]; st.font.name='Arial'; st.font.color.rgb=RGBColor(0,0,0)
        rpr=st.element.get_or_add_rPr()
        for x in list(rpr):
            if x.tag==qn('w:color') and x.get(qn('w:themeColor')): x.attrib.pop(qn('w:themeColor'))
    normal=styles['Normal']; normal.font.size=Pt(11)
    normal.paragraph_format.space_after=Pt(7); normal.paragraph_format.line_spacing=1.13
    normal.paragraph_format.widow_control=True
    for name,size,before,after in [('Title',23,0,10),('Subtitle',13,0,10),('Heading 1',18,0,12),('Heading 2',12.4,10,5)]:
        st=styles[name]; st.font.size=Pt(size); st.font.bold=name!='Subtitle'
        st.paragraph_format.space_before=Pt(before); st.paragraph_format.space_after=Pt(after)
        st.paragraph_format.keep_with_next=True
    for name in ['List Bullet','List Number']:
        styles[name].paragraph_format.space_after=Pt(5)
        styles[name].paragraph_format.line_spacing=1.1
    # Remove the default template's title rule and other paragraph border residue.
    for border in list(styles.element.iter(qn('w:pBdr'))):
        border.getparent().remove(border)
    styles['Subtitle'].font.italic=False
    numbering=d.part.numbering_part.element
    aid=max([int(x.get(qn('w:abstractNumId'))) for x in numbering.findall(qn('w:abstractNum'))]+[-1])+1
    nid=max([int(x.get(qn('w:numId'))) for x in numbering.findall(qn('w:num'))]+[0])+1
    abstract=OxmlElement('w:abstractNum'); abstract.set(qn('w:abstractNumId'),str(aid))
    level=OxmlElement('w:lvl'); level.set(qn('w:ilvl'),'0')
    for tag,value in [('start','1'),('numFmt','bullet'),('lvlText','•'),('lvlJc','left'),('suff','tab')]:
        e=OxmlElement('w:'+tag); e.set(qn('w:val'),value); level.append(e)
    ppr=OxmlElement('w:pPr'); tabs=OxmlElement('w:tabs'); tab=OxmlElement('w:tab')
    tab.set(qn('w:val'),'num'); tab.set(qn('w:pos'),'300'); tabs.append(tab); ppr.append(tabs)
    ind=OxmlElement('w:ind'); ind.set(qn('w:left'),'300'); ind.set(qn('w:hanging'),'300'); ppr.append(ind)
    level.append(ppr); abstract.append(level); numbering.append(abstract)
    num=OxmlElement('w:num'); num.set(qn('w:numId'),str(nid))
    reference=OxmlElement('w:abstractNumId'); reference.set(qn('w:val'),str(aid)); num.append(reference); numbering.append(num)
    d.core_properties.title='Mahindra Dealership Functional Requirements Specification'
    d.core_properties.subject='Business Analysis Report'
    d.core_properties.author='Yash Bodhare'
    d.core_properties.keywords='Mahindra, Business Analysis, Functional Requirements Specification'
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=footer.add_run('Functional Requirements  |  '); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string('555555')
    f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE')
    fr=OxmlElement('w:r'); fpr=OxmlElement('w:rPr'); size=OxmlElement('w:sz'); size.set(qn('w:val'),'17'); fpr.append(size); fr.append(fpr)
    value=OxmlElement('w:t'); value.text='1'; fr.append(value); f.append(fr); footer._p.append(f)
    for n,blocks in enumerate(pages):
        if n: d.add_page_break()
        for block in blocks:
            kind=block[0]
            if kind=='table': table(d,*block[1:]); continue
            if kind=='link':
                p=d.add_paragraph();p.paragraph_format.space_after=Pt(8)
                hyperlink=OxmlElement('w:hyperlink')
                hyperlink.set(qn('r:id'),d.part.relate_to(block[2],RT.HYPERLINK,is_external=True))
                run=OxmlElement('w:r');pr=OxmlElement('w:rPr')
                color=OxmlElement('w:color');color.set(qn('w:val'),'1F4E79');pr.append(color)
                size=OxmlElement('w:sz');size.set(qn('w:val'),'19');pr.append(size)
                underline=OxmlElement('w:u');underline.set(qn('w:val'),'single');pr.append(underline)
                run.append(pr);text=OxmlElement('w:t');text.text=block[1];run.append(text)
                hyperlink.append(run);p._p.append(hyperlink)
                continue
            if kind in ('bullets','numbered','definitions'):
                for index,item in enumerate(block[1],1):
                    p=d.add_paragraph(style='Normal')
                    if kind=='numbered':
                        p.add_run(f'{index}  {item[0]}').bold=True
                        p.add_run('\n'+item[1]); p.paragraph_format.space_after=Pt(10)
                    elif kind=='definitions':
                        p.add_run(item[0]+'. ').bold=True; p.add_run(item[1]); p.paragraph_format.space_after=Pt(4)
                        for run in p.runs: run.font.size=Pt(10.3)
                    else:
                        p.paragraph_format.left_indent=Pt(15)
                        p.paragraph_format.first_line_indent=Pt(-15)
                        p.paragraph_format.space_after=Pt(5)
                        p.paragraph_format.tab_stops.add_tab_stop(Pt(15))
                        numpr=OxmlElement('w:numPr')
                        ilvl=OxmlElement('w:ilvl'); ilvl.set(qn('w:val'),'0'); numpr.append(ilvl)
                        numref=OxmlElement('w:numId'); numref.set(qn('w:val'),str(nid)); numpr.append(numref)
                        p._p.get_or_add_pPr().append(numpr)
                        p.add_run(item)
                continue
            st={'title':'Title','subtitle':'Subtitle','h1':'Heading 1','h2':'Heading 2'}.get(kind,'Normal')
            p=d.add_paragraph(block[1],style=st)
            if kind in ('meta','source'):
                for r in p.runs: r.font.size=Pt(9.3 if kind=='meta' else 9.2)
                p.paragraph_format.space_after=Pt(5 if kind=='meta' else 3)
                p.paragraph_format.line_spacing=1.07
    for border in list(d.element.iter(qn('w:pBdr'))):
        border.getparent().remove(border)
    d.save(output_path)
