from docx import Document

def extract_full_text(filepath):
    try:
        doc = Document(filepath)
    except Exception as e:
        return f"Error reading {filepath}: {e}"
        
    output = []
    output.append(f"--- FULL TEXT: {filepath} ---")
    
    for para in doc.paragraphs:
        if para.text.strip() != '':
            output.append(para.text.strip())
            
    return "\n\n".join(output)

report_path = r"c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Konsep Dasar Kecerdasan Artifisial\UAS\Laporan UAS KDKA.docx"

with open("docx_full.txt", "w", encoding="utf-8") as f:
    f.write(extract_full_text(report_path))
    
print("Extraction complete. Results saved to docx_full.txt")
