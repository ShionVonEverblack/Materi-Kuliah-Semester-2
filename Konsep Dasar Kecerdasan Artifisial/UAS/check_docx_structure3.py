from docx import Document
import sys

def extract_structure(filepath):
    try:
        doc = Document(filepath)
    except Exception as e:
        return f"Error reading {filepath}: {e}"
        
    output = []
    output.append(f"--- Document Structure for: {filepath} ---")
    
    for para in doc.paragraphs:
        if para.style.name.startswith('Heading'):
            output.append(f"[{para.style.name}] {para.text}")
        elif para.text.strip() != '':
            words = para.text.split()
            preview = " ".join(words[:15]) + ("..." if len(words) > 15 else "")
            
            # Check specifically for typical heading markers, tables, and images labels
            if para.text.strip().upper().startswith(("I.", "II.", "III.", "IV.", "V.", "VI.")):
                output.append(f"[Heading L1?] {para.text.strip()}")
            elif para.text.strip().startswith(("A.", "B.", "C.", "D.")):
                output.append(f"[Heading L2?] {para.text.strip()}")
            elif para.text.strip().startswith(("1)", "2)", "3)", "4)")) or para.text.strip().startswith(("1.", "2.", "3.", "4.")):
                output.append(f"[Heading L3?] {para.text.strip()}")
            elif para.text.strip().lower().startswith("tabel "):
                output.append(f"[Table Label] {para.text.strip()}")
            elif para.text.strip().lower().startswith("gambar "):
                output.append(f"[Figure Label] {para.text.strip()}")
            elif para.text.strip().lower().startswith("intisari"):
                output.append(f"[INTISARI] {preview}")
            elif para.text.strip().lower().startswith("kata kunci"):
                output.append(f"[KATA KUNCI] {preview}")
            else:
                output.append(f"[Paragraph] {preview}")
                
    output.append(f"Tables: {len(doc.tables)}")
    output.append(f"Inline Shapes (Images): {len(doc.inline_shapes)}")
    
    return "\n".join(output)

report_path = r"c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Konsep Dasar Kecerdasan Artifisial\UAS\Laporan UAS KDKA.docx"

with open("docx_struct3.txt", "w", encoding="utf-8") as f:
    f.write(extract_structure(report_path))
    
print("Extraction complete. Results saved to docx_struct3.txt")
