"""
Insert architecture and dataflow images into the existing docx report,
replacing the placeholder text for Gambar 1 and Gambar 2.
"""
import docx
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

REPORT = r'c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Konsep Dasar Kecerdasan Artifisial\UAS\Laporan_Technical_Report_Liburan_Pintar_FINAL.docx'
ARCH_IMG = r'C:\Users\Hype\.gemini\antigravity\brain\d7327623-9a2d-4f00-8875-562220289ad3\architecture_diagram_1780073535379.png'
FLOW_IMG = r'C:\Users\Hype\.gemini\antigravity\brain\d7327623-9a2d-4f00-8875-562220289ad3\dataflow_diagram_1780073551062.png'

doc = docx.Document(REPORT)

# Find and replace placeholder blocks
# Strategy: find paragraphs containing "TARUH SCREENSHOT" and the matching "Gambar X" label,
# then replace the 5-paragraph placeholder block with an image + caption.

def find_placeholder_indices(doc, gambar_num):
    """Find the start index of the 5-paragraph placeholder block for a given Gambar number."""
    indices = []
    for i, p in enumerate(doc.paragraphs):
        if 'TARUH SCREENSHOT' in p.text:
            # Check if the next paragraph has the right Gambar number
            if i+1 < len(doc.paragraphs):
                next_text = doc.paragraphs[i+1].text
                if f'Gambar {gambar_num}.' in next_text:
                    # The block is: line_before(-1), "TARUH SCREENSHOT"(i), "Gambar X..."(i+1), location(i+2), line_after(i+3)
                    # But actually, the structure is:
                    # i-1: ━━━ line
                    # i:   TARUH SCREENSHOT
                    # i+1: Gambar X. Description
                    # i+2: Location
                    # i+3: ━━━ line
                    return i-1  # start of the 5-paragraph block
    return None

def delete_paragraph(paragraph):
    """Delete a paragraph from the document."""
    p = paragraph._element
    p.getparent().remove(p)

def insert_image_before_paragraph(doc, paragraph, image_path, width_inches=6.0):
    """Insert an image paragraph before the given paragraph."""
    # We'll add the image by manipulating the XML
    from docx.oxml.ns import qn
    
    # Create a new paragraph element
    new_p = docx.oxml.OxmlElement('w:p')
    
    # Insert before the target paragraph
    paragraph._element.addprevious(new_p)
    
    # Now get the actual paragraph object
    # We need to find it in doc.paragraphs
    # Instead, let's use a different approach - work with the paragraph directly
    
    return new_p

# Approach: Instead of complex XML manipulation, rebuild the placeholder sections.
# We'll iterate through paragraphs, find the placeholder blocks, 
# clear them and insert images.

# For each Gambar (1 and 2), find the 5-line block and replace it.

replacements = [
    (1, ARCH_IMG, 'Gambar 1. Arsitektur Tingkat Tinggi Sistem Liburan Pintar'),
    (2, FLOW_IMG, 'Gambar 2. Diagram Alur Data (Data Flow) Pipeline AI'),
]

for gambar_num, img_path, caption in replacements:
    # Find the placeholder block
    start_idx = None
    for i, p in enumerate(doc.paragraphs):
        if 'TARUH SCREENSHOT' in p.text:
            # Check nearby paragraphs for the Gambar number
            for j in range(max(0, i-2), min(len(doc.paragraphs), i+4)):
                if f'Gambar {gambar_num}.' in doc.paragraphs[j].text:
                    start_idx = i
                    break
            if start_idx is not None:
                break
    
    if start_idx is None:
        print(f'[WARN] Could not find placeholder for Gambar {gambar_num}')
        continue
    
    # Find the full block (5 paragraphs: ━━━, TARUH, Gambar, Location, ━━━)
    # The ━━━ line is 1 paragraph before TARUH SCREENSHOT
    block_start = start_idx - 1  # ━━━ line before
    
    # Find how many paragraphs in this block (up to next ━━━ line)
    block_end = block_start
    for k in range(block_start, min(len(doc.paragraphs), block_start + 8)):
        block_end = k
        if k > block_start + 1 and chr(9473) in doc.paragraphs[k].text:  # ━ character
            break
    
    # Clear all paragraphs in the block except the first one (which we'll repurpose)
    # Delete from last to first to avoid index shifting
    paragraphs_to_delete = []
    for k in range(block_start + 1, block_end + 1):
        paragraphs_to_delete.append(doc.paragraphs[k])
    
    for p in reversed(paragraphs_to_delete):
        delete_paragraph(p)
    
    # Now repurpose the first paragraph (block_start) for the image
    first_p = doc.paragraphs[block_start]
    first_p.clear()
    first_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    first_p.space_before = Pt(8)
    first_p.space_after = Pt(4)
    
    # Add image to this paragraph
    run = first_p.add_run()
    run.add_picture(img_path, width=Inches(5.8))
    
    # Add caption paragraph after the image
    # We need to add a new paragraph after first_p
    from docx.oxml import OxmlElement
    new_p_element = OxmlElement('w:p')
    first_p._element.addnext(new_p_element)
    
    # Find the new paragraph in doc.paragraphs
    # It should be at block_start + 1
    cap_p = doc.paragraphs[block_start + 1]
    cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap_p.space_before = Pt(4)
    cap_p.space_after = Pt(8)
    cap_run = cap_p.add_run(caption)
    cap_run.bold = True
    cap_run.font.size = Pt(8)
    cap_run.font.name = 'Times New Roman'
    
    print(f'[OK] Replaced placeholder for {caption}')

output_path = REPORT.replace('_FINAL.docx', '_FINAL_v2.docx')
doc.save(output_path)
print(f'\n[OK] Report updated with images saved to:\n{output_path}')
