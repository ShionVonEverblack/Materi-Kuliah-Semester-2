import zipfile
import xml.etree.ElementTree as ET

def read_docx(path):
    print('=== DOCX CONTENT ===')
    try:
        with zipfile.ZipFile(path) as docx:
            xml_content = docx.read('word/document.xml')
            tree = ET.XML(xml_content)
            for p in tree.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
                texts = [node.text for node in p.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t') if node.text]
                if texts:
                    print(''.join(texts))
    except Exception as e:
        print('Error reading docx:', e)

def read_pptx(path):
    print('\n=== PPTX CONTENT ===')
    try:
        with zipfile.ZipFile(path) as pptx:
            slides = [f for f in pptx.namelist() if f.startswith('ppt/slides/slide') and f.endswith('.xml')]
            slides.sort(key=lambda x: int(x.split('slide')[1].split('.xml')[0]))
            for slide in slides:
                print(f'\n--- {slide} ---')
                xml_content = pptx.read(slide)
                tree = ET.XML(xml_content)
                texts = []
                for elem in tree.iter():
                    if elem.tag.endswith('}t') and elem.text:
                        texts.append(elem.text)
                print('\n'.join(texts))
    except Exception as e:
        print('Error reading pptx:', e)

read_docx(r'c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Konsep Dasar Kecerdasan Artifisial\UAS\Slide 1.docx')
read_pptx(r'c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Konsep Dasar Kecerdasan Artifisial\UAS\PLENGER_Presentasi (1).pptx')
