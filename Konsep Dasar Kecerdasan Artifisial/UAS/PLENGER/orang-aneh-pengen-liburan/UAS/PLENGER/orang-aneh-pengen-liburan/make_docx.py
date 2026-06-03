import sys
import subprocess
import os

def install_and_import():
    try:
        from docx import Document
        from docx.shared import Pt, RGBColor
    except ImportError:
        print("Installing python-docx...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
        from docx import Document
        from docx.shared import Pt, RGBColor
    return Document, Pt, RGBColor

Document, Pt, RGBColor = install_and_import()

def create_docx(txt_file, docx_file):
    doc = Document()
    doc.add_heading('Penjelasan Code BFS (algorithms_bfs.ts)', 0)

    with open(txt_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    in_code_block = False
    for line in lines:
        line = line.replace('\n', '')
        
        if line.startswith('### '):
            doc.add_heading(line[4:], level=1)
            continue
            
        if line.startswith('```'):
            in_code_block = not in_code_block
            continue
            
        if in_code_block:
            p = doc.add_paragraph()
            run = p.add_run(line)
            run.font.name = 'Courier New'
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(0, 102, 204)
        else:
            if line.startswith('- '):
                doc.add_paragraph(line[2:], style='List Bullet')
            elif line.startswith('Kode:') or line.startswith('Penjelasan:') or line.startswith('Analogi:'):
                p = doc.add_paragraph()
                run = p.add_run(line.split(':')[0] + ':')
                run.bold = True
                p.add_run(line[len(line.split(':')[0])+1:])
            else:
                if line.strip():
                    doc.add_paragraph(line)

    doc.save(docx_file)
    print(f"Successfully created {docx_file}")

if __name__ == "__main__":
    create_docx('penjelasan_bfs.txt', 'penjelasan bfs.docx')
