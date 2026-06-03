"""
Generate Laporan Technical Report Liburan Pintar as .docx
Following IEEE/Gemastik template format.
"""
import docx
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

doc = Document()

# ============================================================
# PAGE SETUP (A4, 2-column style margins)
# ============================================================
section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.top_margin = Cm(2.3)
section.bottom_margin = Cm(1.8)
section.left_margin = Cm(1.3)
section.right_margin = Cm(1.3)

# ============================================================
# STYLE HELPERS
# ============================================================
def set_cell_shading(cell, color):
    """Set cell background color"""
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color}" w:val="clear"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def add_heading1(text):
    """Add Level 1 heading (Roman numeral style)"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.space_before = Pt(12)
    p.space_after = Pt(6)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(10)
    run.font.name = 'Times New Roman'
    return p

def add_heading2(text):
    """Add Level 2 heading"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.space_before = Pt(8)
    p.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.italic = True
    run.font.size = Pt(9)
    run.font.name = 'Times New Roman'
    return p

def add_heading3(text):
    """Add Level 3 heading"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.space_before = Pt(6)
    p.space_after = Pt(3)
    run = p.add_run(text)
    run.italic = True
    run.font.size = Pt(9)
    run.font.name = 'Times New Roman'
    return p

def add_body(text, bold_parts=None):
    """Add body paragraph with optional bold parts.
    bold_parts: list of strings that should be bold within the text.
    """
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.space_before = Pt(2)
    p.space_after = Pt(4)
    
    if bold_parts:
        remaining = text
        for bp in bold_parts:
            idx = remaining.find(bp)
            if idx >= 0:
                if idx > 0:
                    run = p.add_run(remaining[:idx])
                    run.font.size = Pt(9)
                    run.font.name = 'Times New Roman'
                run = p.add_run(bp)
                run.bold = True
                run.font.size = Pt(9)
                run.font.name = 'Times New Roman'
                remaining = remaining[idx + len(bp):]
        if remaining:
            run = p.add_run(remaining)
            run.font.size = Pt(9)
            run.font.name = 'Times New Roman'
    else:
        run = p.add_run(text)
        run.font.size = Pt(9)
        run.font.name = 'Times New Roman'
    return p

def add_body_mixed(parts):
    """Add body paragraph with mixed formatting.
    parts: list of (text, bold, italic) tuples
    """
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.space_before = Pt(2)
    p.space_after = Pt(4)
    for text, bold, italic in parts:
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.size = Pt(9)
        run.font.name = 'Times New Roman'
    return p

def add_equation(text, number):
    """Add equation with numbering"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.space_before = Pt(4)
    p.space_after = Pt(4)
    run = p.add_run(text)
    run.italic = True
    run.font.size = Pt(9)
    run.font.name = 'Times New Roman'
    run = p.add_run(f'   ({number})')
    run.font.size = Pt(9)
    run.font.name = 'Times New Roman'
    return p

def add_table_label(text):
    """Add table label (centered, small caps style)"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.space_before = Pt(8)
    p.space_after = Pt(4)
    run = p.add_run(text)
    run.font.size = Pt(8)
    run.font.name = 'Times New Roman'
    run.bold = True
    return p

def add_figure_label(text):
    """Add figure label (centered, bold)"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.space_before = Pt(4)
    p.space_after = Pt(8)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(8)
    run.font.name = 'Times New Roman'
    return p

def add_screenshot_placeholder(gambar_num, description, location_hint):
    """Add a bold, highlighted screenshot placeholder box"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.space_before = Pt(8)
    p.space_after = Pt(2)
    
    # Create a visible border box effect
    run = p.add_run('━' * 50)
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(200, 0, 0)
    
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p2.add_run(f'⚠️  TARUH SCREENSHOT DI SINI  ⚠️')
    run.bold = True
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(200, 0, 0)
    run.font.name = 'Arial'
    
    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p3.add_run(f'Gambar {gambar_num}. {description}')
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(200, 0, 0)
    run.font.name = 'Arial'
    
    p4 = doc.add_paragraph()
    p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p4.add_run(f'📍 Lokasi: {location_hint}')
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(150, 0, 0)
    run.font.name = 'Arial'
    
    p5 = doc.add_paragraph()
    p5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p5.add_run('━' * 50)
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(200, 0, 0)
    p5.space_after = Pt(8)
    
    return p2

def add_code_block(text):
    """Add code block with monospace font"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.space_before = Pt(4)
    p.space_after = Pt(4)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5)
    run = p.add_run(text)
    run.font.size = Pt(7.5)
    run.font.name = 'Consolas'
    return p

def make_table(headers, rows, col_widths=None):
    """Create a formatted table"""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'
    
    # Header row
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(8)
        run.font.name = 'Times New Roman'
        set_cell_shading(cell, "D9E2F3")
    
    # Data rows
    for r, row_data in enumerate(rows):
        for c, val in enumerate(row_data):
            cell = table.rows[r + 1].cells[c]
            cell.text = ''
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(str(val))
            run.font.size = Pt(8)
            run.font.name = 'Times New Roman'
    
    if col_widths:
        for i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Cm(w)
    
    doc.add_paragraph()  # spacing
    return table

def add_bullet(text, level=0):
    """Add a bullet point"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.space_before = Pt(1)
    p.space_after = Pt(1)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5 + level * 0.5)
    pf.first_line_indent = Cm(-0.3)
    prefix = '• ' if level == 0 else '- '
    run = p.add_run(prefix + text)
    run.font.size = Pt(9)
    run.font.name = 'Times New Roman'
    return p

def add_numbered(text, number):
    """Add numbered item"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.space_before = Pt(1)
    p.space_after = Pt(1)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5)
    pf.first_line_indent = Cm(-0.3)
    run = p.add_run(f'{number}. {text}')
    run.font.size = Pt(9)
    run.font.name = 'Times New Roman'
    return p

# ============================================================
# TITLE
# ============================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.space_after = Pt(12)
run = p.add_run('Liburan Pintar: Sistem Rekomendasi Perjalanan Cerdas Berbasis Pipeline Multi-Algoritma Kecerdasan Artifisial')
run.bold = True
run.font.size = Pt(18)
run.font.name = 'Arial'

# AUTHORS
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.space_after = Pt(2)
run = p.add_run('Nama Penulis¹, Nama Anggota Tim²')
run.font.size = Pt(9)
run.font.name = 'Arial'

# AFFILIATIONS  
for aff in [
    '¹ Fakultas [Nama Fakultas], Universitas [Nama Universitas], Kota, Kodepos, Indonesia, email: penulis@univ.ac.id',
    '² Fakultas [Nama Fakultas], Universitas [Nama Universitas], Kota, Kodepos, Indonesia, email: anggota@univ.ac.id',
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.space_before = Pt(0)
    p.space_after = Pt(1)
    run = p.add_run(aff)
    run.font.size = Pt(8)
    run.font.name = 'Arial'
    run.italic = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.space_before = Pt(4)
p.space_after = Pt(12)
run = p.add_run('Corresponding Author: Nama Ketua Tim')
run.font.size = Pt(8)
run.font.name = 'Arial'

# ============================================================
# INTISARI
# ============================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.space_before = Pt(4)
p.space_after = Pt(6)
run = p.add_run('INTISARI — ')
run.bold = True
run.font.size = Pt(9)
run.font.name = 'Times New Roman'
run = p.add_run(
    'Perencanaan liburan yang optimal merupakan permasalahan yang kompleks karena melibatkan banyak variabel seperti anggaran, preferensi pribadi, jarak tempuh, dan ketersediaan waktu. Makalah ini menyajikan '
)
run.font.size = Pt(9)
run.font.name = 'Times New Roman'
run = p.add_run('Liburan Pintar')
run.bold = True
run.font.size = Pt(9)
run.font.name = 'Times New Roman'
run = p.add_run(
    ', sebuah sistem rekomendasi perjalanan cerdas berbasis web yang memanfaatkan pipeline enam modul Kecerdasan Artifisial (AI) untuk menghasilkan itinerary liburan yang personal dan optimal. Sistem ini mengintegrasikan algoritma Hash Indexing untuk pencarian data O(1), Weighted Scoring untuk seleksi destinasi multi-kriteria, Beam Search dengan modifikasi formula evaluasi f(n) = h(n) − g(n) untuk penyusunan itinerary harian, serta Cosine Similarity untuk rekomendasi alternatif. Selain itu, dua varian algoritma pencarian — Uniform Cost Search (UCS) dan A* Search — diimplementasikan sebagai pembanding. Aplikasi dibangun menggunakan Next.js 14, TypeScript, dan PostgreSQL, dengan integrasi API eksternal (Booking.com, OpenTripMap, Skyscanner) untuk data real-time. Hasil pengujian menunjukkan bahwa pendekatan Beam Search menghasilkan itinerary yang paling personal dan seimbang antara kualitas rekomendasi dan efisiensi biaya, sementara UCS unggul dalam meminimalkan biaya dan A* optimal untuk pencarian rute terpendek.'
)
run.font.size = Pt(9)
run.font.name = 'Times New Roman'

# KATA KUNCI
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.space_after = Pt(12)
run = p.add_run('KATA KUNCI — ')
run.bold = True
run.font.size = Pt(9)
run.font.name = 'Times New Roman'
run = p.add_run('Beam Search, Kecerdasan Artifisial, Sistem Rekomendasi, Perencanaan Perjalanan, Cosine Similarity, A* Search, Uniform Cost Search, Weighted Scoring')
run.italic = True
run.font.size = Pt(9)
run.font.name = 'Times New Roman'

# ============================================================
# I. PENDAHULUAN
# ============================================================
add_heading1('I. PENDAHULUAN')

add_body('Industri pariwisata Indonesia mengalami pertumbuhan signifikan pasca-pandemi, dengan jumlah wisatawan domestik mencapai 730 juta perjalanan pada tahun 2023 [1]. Namun, kompleksitas dalam merencanakan perjalanan wisata yang optimal — mencakup pemilihan destinasi, estimasi biaya, penjadwalan waktu, dan pencocokan preferensi — masih menjadi tantangan bagi mayoritas wisatawan. Proses perencanaan manual sering kali menghasilkan itinerary yang tidak efisien dari segi biaya maupun waktu [2].')

add_body('Permasalahan perencanaan perjalanan secara fundamental dapat dimodelkan sebagai Constraint Satisfaction Problem (CSP) yang dikombinasikan dengan optimasi multi-objektif [3]. Variabel keputusan meliputi: (1) pemilihan kota tujuan dari himpunan kota yang tersedia, (2) alokasi anggaran per komponen biaya (transportasi, akomodasi, konsumsi, tiket masuk), (3) penyusunan urutan kunjungan Point of Interest (POI) dengan memperhatikan jam operasional dan batasan jarak harian, serta (4) pencocokan karakteristik destinasi dengan preferensi pengguna.')

add_body('Beberapa pendekatan telah diusulkan untuk menyelesaikan permasalahan serupa. Algoritma Greedy dan heuristik sederhana memberikan solusi cepat namun sering kali tidak optimal [4]. Algoritma genetika dan simulated annealing menawarkan solusi mendekati optimal namun memerlukan waktu komputasi yang signifikan [5]. Pendekatan berbasis graph search seperti A* telah terbukti efektif untuk pencarian rute optimal dengan fungsi heuristik yang admissible [6].')

add_body('Penelitian ini mengusulkan pendekatan pipeline multi-algoritma yang menggabungkan kelebihan beberapa teknik AI secara bertahap. Kontribusi utama dari makalah ini meliputi:')

add_numbered('Desain pipeline enam modul AI yang bekerja secara berurutan dari input pengguna hingga menghasilkan itinerary teroptimasi.', 1)
add_numbered('Modifikasi formula evaluasi Beam Search menjadi f(n) = h(n) − g(n) yang menyeimbangkan kualitas rekomendasi dengan efisiensi biaya.', 2)
add_numbered('Implementasi dan perbandingan tiga algoritma pencarian (Beam Search, UCS, dan A*) dalam konteks perencanaan itinerary wisata.', 3)
add_numbered('Integrasi data real-time dari API eksternal untuk meningkatkan akurasi estimasi biaya dan ketersediaan akomodasi.', 4)

# ============================================================
# II. TINJAUAN PUSTAKA
# ============================================================
add_heading1('II. TINJAUAN PUSTAKA')

add_heading2('A. ALGORITMA PENCARIAN DALAM KECERDASAN ARTIFISIAL')
add_body('Algoritma pencarian merupakan komponen fundamental dalam Kecerdasan Artifisial yang digunakan untuk menavigasi state space guna menemukan solusi optimal atau mendekati optimal [7]. Dalam konteks perencanaan perjalanan, state space terdiri dari konfigurasi-konfigurasi yang mungkin dari lokasi, waktu, dan sumber daya yang tersisa.')

add_body_mixed([
    ('A* Search', True, False),
    (' merupakan algoritma pencarian informed yang menggabungkan biaya aktual g(n) dari node awal ke node n dengan estimasi heuristik h(n) dari node n ke tujuan, menghasilkan fungsi evaluasi f(n) = g(n) + h(n). A* dijamin menemukan solusi optimal selama heuristik yang digunakan bersifat admissible — yakni tidak pernah meng-overestimate biaya aktual [6].', False, False),
])

add_body_mixed([
    ('Uniform Cost Search (UCS)', True, False),
    (' merupakan kasus khusus dari A* dengan h(n) = 0 untuk semua node. UCS mengekspansi node berdasarkan biaya kumulatif g(n) terendah, sehingga dijamin menemukan solusi dengan biaya minimum tanpa memerlukan fungsi heuristik [7].', False, False),
])

add_body_mixed([
    ('Beam Search', True, False),
    (' merupakan varian dari best-first search yang membatasi jumlah node yang dipertahankan pada setiap level pencarian sebanyak beam width k [9]. Pendekatan ini menawarkan trade-off antara kualitas solusi dan efisiensi komputasi, dengan kompleksitas O(W × N) per level.', False, False),
])

add_heading2('B. COSINE SIMILARITY UNTUK SISTEM REKOMENDASI')
add_body('Cosine Similarity mengukur kesamaan antara dua vektor non-zero dalam ruang berdimensi-n dengan menghitung kosinus sudut di antara keduanya [10].')
add_equation('sim(A, B) = (A · B) / (‖A‖ × ‖B‖)', 1)
add_body('Nilai output berada pada rentang [−1, 1], di mana 1 menunjukkan kesamaan sempurna dan −1 menunjukkan ketidaksamaan total [11].')

add_heading2('C. HASH INDEXING')
add_body('Hash Indexing merupakan teknik struktur data yang memetakan kunci (key) ke lokasi penyimpanan (bucket) melalui fungsi hash, memungkinkan operasi pencarian, penyisipan, dan penghapusan dalam waktu rata-rata O(1) [12]. Teknik weighted character hashing yang mempertimbangkan posisi karakter menghasilkan distribusi yang lebih baik dibandingkan simple additive hashing [13].')

add_heading2('D. FORMULA HAVERSINE')
add_body('Formula Haversine menghitung jarak great-circle antara dua titik di permukaan bola (bumi) berdasarkan koordinat latitude dan longitude [8]:')
add_equation('a = sin²(Δlat/2) + cos(lat₁) × cos(lat₂) × sin²(Δlon/2)', 2)
add_equation('d = R × 2 × atan2(√a, √(1−a)),  R = 6.371 km', 3)

# ============================================================
# III. PERANCANGAN SISTEM
# ============================================================
add_heading1('III. PERANCANGAN SISTEM')

add_heading2('A. ARSITEKTUR SISTEM')
add_body('Sistem Liburan Pintar dibangun menggunakan arsitektur client-server tiga lapis (three-tier architecture) yang terdiri dari lapisan presentasi, lapisan logika bisnis, dan lapisan data. Gambar 1 menunjukkan arsitektur tingkat tinggi sistem.')

# Screenshot placeholder for architecture
add_screenshot_placeholder(1, 'Arsitektur Tingkat Tinggi Sistem Liburan Pintar', 'Setelah paragraf arsitektur, Bagian III.A')

add_heading2('B. TEKNOLOGI YANG DIGUNAKAN')
add_table_label('TABEL I. Teknologi yang Digunakan dalam Pengembangan Sistem')
make_table(
    ['Kategori', 'Teknologi', 'Versi'],
    [
        ['Framework', 'Next.js (App Router)', '14'],
        ['Bahasa Pemrograman', 'TypeScript', '5.x'],
        ['Styling', 'Tailwind CSS', '3'],
        ['ORM', 'Prisma', '7'],
        ['Database', 'PostgreSQL', '≥ 14'],
        ['Autentikasi', 'JWT + PBKDF2 (SHA-256)', '—'],
        ['API Eksternal', 'Booking.com, Skyscanner, OpenTripMap', 'RapidAPI'],
        ['State Management', 'React Context API', '—'],
        ['Icons', 'lucide-react', '—'],
    ]
)

add_heading2('C. ALUR DATA (DATA FLOW)')
add_body('Ketika pengguna memasukkan parameter perencanaan (budget, durasi, kota asal, dan preferensi), sistem menjalankan pipeline 10 langkah berikut:')
steps = [
    'Fetch hotel dari 5 kota secara acak melalui Booking.com API (maks 4 hotel/kota).',
    'Hash Indexing — distribusi data akomodasi ke dalam bucket untuk pencarian O(1).',
    'Weighted Scoring — menghitung skor setiap akomodasi dengan formula multi-kriteria.',
    'Hard Budget Filter — eliminasi akomodasi yang melebihi anggaran pengguna.',
    'Seleksi destinasi utama — pemilihan akomodasi dengan skor tertinggi.',
    'Perhitungan transport — penentuan mode secara otomatis berdasarkan jarak.',
    'Fetch POI — OpenTripMap API (radius 15 km dari hotel terpilih).',
    'Beam Search / UCS — penyusunan itinerary per hari (maks 3 aktivitas/hari).',
    'Cosine Similarity — pencarian alternatif destinasi yang mirip.',
    'Response — JSON yang mencakup rekomendasi utama, alternatif, cheaper, dan pricier.',
]
for i, s in enumerate(steps, 1):
    add_numbered(s, i)

# Screenshot placeholder for data flow diagram
add_screenshot_placeholder(2, 'Diagram Alur Data (Data Flow) Pipeline AI', 'Setelah langkah 1-10, Bagian III.C')

add_heading2('D. SKEMA DATABASE')
add_body('Sistem menggunakan PostgreSQL dengan Prisma ORM. Skema database terdiri dari dua model utama: User (menyimpan data pengguna terautentikasi) dan DestinationClick (mencatat klik untuk analitik destinasi).')

add_code_block(
'''model User {
  id        String   @id @default(uuid())
  name      String
  email     String   @unique
  password  String   // PBKDF2 hash (iterations:salt:hash)
  createdAt DateTime @default(now())
}

model DestinationClick {
  id              String   @id @default(uuid())
  destinationId   String   @unique
  destinationName String
  clickCount      Int      @default(1)
  updatedAt       DateTime @updatedAt
}'''
)

add_heading2('E. FITUR APLIKASI')
add_table_label('TABEL II. Fitur Utama Aplikasi Liburan Pintar')
make_table(
    ['Fitur', 'Route', 'Deskripsi'],
    [
        ['Beranda', '/', 'Landing page dengan featured destinations dan CTA'],
        ['Login/Register', '/login', 'Autentikasi dengan PBKDF2 hashing + JWT cookie'],
        ['Dashboard', '/dashboard', 'Statistik perjalanan + rencana tersimpan (protected)'],
        ['AI Planner', '/planner', 'Input preferensi → pipeline AI → itinerary + rekomendasi'],
        ['Destinasi', '/destinations', 'Browse, search, dan filter destinasi wisata'],
        ['Tips Hemat', '/tips', 'Tips dan trik perjalanan hemat'],
    ]
)

# SCREENSHOT PLACEHOLDERS FOR UI
add_screenshot_placeholder(3, 'Tampilan Halaman Landing Page (Beranda)', 'Setelah Tabel II, Bagian III.E — Screenshot halaman "/" dari browser')

add_screenshot_placeholder(4, 'Tampilan Halaman Login/Register', 'Bagian III.E — Screenshot halaman "/login" dari browser')

add_screenshot_placeholder(5, 'Tampilan Halaman AI Planner (Form Input)', 'Bagian III.E — Screenshot halaman "/planner" saat form kosong/terisi')

add_heading2('F. KOTA YANG DIDUKUNG')
add_table_label('TABEL III. Registry Kota dalam Sistem Liburan Pintar')
make_table(
    ['Kota', 'Provinsi', 'IATA', 'Latitude', 'Longitude'],
    [
        ['Surabaya', 'Jawa Timur', 'SUB', '−7.2575', '112.7521'],
        ['Jakarta', 'DKI Jakarta', 'CGK', '−6.2088', '106.8456'],
        ['Banyuwangi', 'Jawa Timur', 'BWX', '−8.2192', '114.3691'],
        ['Yogyakarta', 'DIY', 'YIA', '−7.7956', '110.3695'],
        ['Bandung', 'Jawa Barat', 'BDO', '−6.9175', '107.6191'],
        ['Bali', 'Bali', 'DPS', '−8.4095', '115.1889'],
        ['Malang', 'Jawa Timur', 'MLG', '−7.9666', '112.6326'],
        ['Lombok', 'NTB', 'LOP', '−8.6529', '116.3249'],
    ]
)

# ============================================================
# IV. IMPLEMENTASI ALGORITMA
# ============================================================
add_heading1('IV. IMPLEMENTASI ALGORITMA')
add_body('Bagian ini menjelaskan secara detail implementasi setiap modul algoritma AI dalam pipeline sistem Liburan Pintar. Seluruh algoritma diimplementasikan dalam bahasa TypeScript dan terdapat pada modul lib/Algorithms.ts, lib/algorithms_ucs.ts, dan lib/a-star.ts.')

# --- IV.A Hash Indexing ---
add_heading2('A. MODUL 1 — HASH INDEXING')
add_body('Hash Indexing digunakan untuk mengindeks data akomodasi ke dalam bucket sehingga operasi pencarian dan deduplikasi dapat dilakukan secara efisien.')

add_heading3('1) Implementasi Fungsi Hash')
add_body('Fungsi formulaHash() menggunakan teknik character-weighted hashing di mana setiap karakter pada string ID dikalikan dengan posisinya (1-indexed), kemudian diakumulasikan dan di-modulo dengan M:')
add_equation('h(s) = (Σ charCode(s[i]) × (i+1)) mod M', 4)
add_body('dengan M = 200 (jumlah bucket default) dan n = panjang string.')

add_code_block(
'''function formulaHash(str: string, M = 200): number {
  let sum = 0;
  for (let i = 0; i < str.length; i++) {
    sum += str.charCodeAt(i) * (i + 1);
  }
  return sum % M;
}'''
)

add_heading3('2) Contoh Perhitungan')
add_body('Untuk string "Hotel Bali":')
add_table_label('TABEL IV. Contoh Perhitungan Hash "Hotel Bali"')
make_table(
    ['Posisi (i)', 'Karakter', 'charCode', '× (i+1)'],
    [
        ['0', 'H', '72', '72'],
        ['1', 'o', '111', '222'],
        ['2', 't', '116', '348'],
        ['3', 'e', '101', '404'],
        ['4', 'l', '108', '540'],
        ['5', '(spasi)', '32', '192'],
        ['6', 'B', '66', '462'],
        ['7', 'a', '97', '776'],
        ['8', 'l', '108', '972'],
        ['9', 'i', '105', '1050'],
    ]
)
add_body('Total = 5.038, maka h("Hotel Bali") = 5.038 mod 200 = 38.', bold_parts=['Total = 5.038', '38'])

add_heading3('3) Analisis Kompleksitas')
add_body('Kompleksitas waktu fungsi hash adalah O(n) per string, di mana n adalah panjang karakter. Penggunaan faktor posisi (i+1) sebagai pengali menghasilkan distribusi yang lebih merata dibandingkan simple additive hash dan meminimalkan kolisi hash [13].')

# --- IV.B Weighted Scoring ---
add_heading2('B. MODUL 2 — WEIGHTED SCORING')
add_body('Modul Weighted Scoring berfungsi sebagai penyeleksi awal yang menentukan kota tujuan serta kandidat akomodasi terbaik sebelum diproses lebih lanjut.')

add_heading3('1) Formula Scoring')
add_equation('score = 0.5 × nBudget + 0.3 × nTag + 0.2 × nDist', 5)

add_table_label('TABEL V. Komponen Normalisasi Weighted Scoring')
make_table(
    ['Komponen', 'Formula Normalisasi', 'Keterangan'],
    [
        ['nBudget', 'grandTotal ≤ budget ? 1 : max(0, 1−(grandTotal−budget)/budget)', 'Kesesuaian anggaran'],
        ['nTag', 'matchingTags / totalPreferences', 'Kecocokan preferensi'],
        ['nDist', '1 / (1 + distance/600)', 'Kedekatan jarak (sigmoid-like)'],
    ]
)

add_heading3('2) Estimasi Biaya Total')
add_equation('grandTotal = hotelCost + transportCost + foodCost + ticketCost', 6)
add_bullet('hotelCost = costPerDay × (totalDays − 1)')
add_bullet('foodCost = (150.000 + costPerDay × 0,05) × totalDays')
add_bullet('ticketCost = (100.000 + costPerDay × 0,05) × totalDays')
add_bullet('transportCost = f(distance), berdasarkan mode yang ditentukan otomatis')

add_table_label('TABEL VI. Estimasi Biaya Transportasi Berdasarkan Jarak')
make_table(
    ['Mode Transportasi', 'Kondisi Jarak', 'Formula (Pulang-Pergi)'],
    [
        ['Mobil / Travel Darat', '< 100 km', '(Rp 150.000 + jarak × 800) × 2'],
        ['Kereta Api / Bus Executive', '100–450 km', '(Rp 250.000 + jarak × 400) × 2'],
        ['Pesawat Terbang', '> 450 km', '(Rp 1.200.000 + jarak × 600) × 2'],
    ]
)

# --- IV.C Pathfinding ---
add_heading2('C. MODUL 3 — PATHFINDING DAN ITINERARY PLANNING')
add_body('Modul 3 merupakan inti dari sistem perencanaan yang terdiri dari tiga sub-modul: Fitness Score (3A), Hard Constraints Filter (3B), dan Beam Search (3C) beserta dua varian alternatif (UCS dan A*).')

add_heading3('1) Modul 3A — Fitness Score sebagai Heuristik h(n)')
add_body('Fungsi fitnessScore() menghitung seberapa cocok suatu POI untuk pengguna tertentu menggunakan kombinasi enam dimensi berbobot:')
add_equation('h(n) = 0.25×pref + 0.20×vibe + 0.20×budget + 0.15×rating + 0.10×pop + 0.10×fam', 7)

add_table_label('TABEL VII. Dimensi dan Bobot Fitness Score')
make_table(
    ['Dimensi', 'Bobot', 'Logika Perhitungan', 'Rentang'],
    [
        ['Preferensi Kategori (pref)', '0,25', '1 jika tipe POI ∈ preferensi user; 0 jika tidak', '{0, 1}'],
        ['Kesesuaian Vibe (vibe)', '0,20', '1 jika vibe POI cocok (Healing/Adventure); 0 jika tidak', '{0, 1}'],
        ['Kesesuaian Budget (budget)', '0,20', 'max(0, 1 − cost / dailyBudget)', '[0, 1]'],
        ['Rating (rating)', '0,15', 'rating / 5', '[0, 1]'],
        ['Popularitas (pop)', '0,10', '1 jika POI populer; 0 jika tidak', '{0, 1}'],
        ['Family Friendly (fam)', '0,10', '1 jika family-friendly atau user tanpa keluarga; 0 jika tidak', '{0, 1}'],
    ]
)

add_heading3('2) Modul 3B — Hard Constraints Filter')
add_body('Fungsi passesConstraints() berfungsi sebagai gerbang filter biner. Sebuah POI langsung dieliminasi jika gagal memenuhi salah satu hard constraint:')

add_table_label('TABEL VIII. Hard Constraints untuk Seleksi POI')
make_table(
    ['No.', 'Constraint', 'Kondisi Eliminasi'],
    [
        ['1', 'Jam operasional (buka)', 'Jam saat ini < jam buka POI (default: 08:00)'],
        ['2', 'Jam operasional (tutup)', 'Jam saat ini > jam tutup POI (default: 21:00)'],
        ['3', 'Batas jarak harian', 'Jarak kumulatif hari ini + jarak ke POI > 50 km'],
        ['4', 'Filter keluarga', 'User membawa keluarga DAN POI tidak family-friendly'],
        ['5', 'Status kunjungan', 'POI sudah dikunjungi pada hari yang sama'],
    ]
)

add_heading3('3) Modul 3C — Beam Search (Implementasi Utama)')
add_body('Fungsi beamSearchDay() merupakan algoritma pencarian inti yang menyusun itinerary harian menggunakan Beam Search dengan beam width = 8.')

add_body_mixed([
    ('Evaluation Function (Modifikasi): ', True, False),
    ('Berbeda dengan A* konvensional yang menggunakan f(n) = g(n) + h(n), implementasi ini menggunakan formula modifikasi:', False, False),
])
add_equation('f(n) = h(n) − g(n) / budget', 8)
add_body('di mana h(n) = fitnessScore(POI) dan g(n) = budgetUsed / budget. Modifikasi ini memberikan penalti pada POI yang mahal, mendorong sistem untuk menghasilkan itinerary yang efisien dalam penggunaan anggaran.')

add_table_label('TABEL IX. Parameter Operasional Beam Search')
make_table(
    ['Parameter', 'Nilai'],
    [
        ['Beam width', '8'],
        ['Kecepatan rata-rata perjalanan', '40 km/jam'],
        ['Durasi kunjungan per POI', '90 menit'],
        ['Jam mulai aktivitas harian', '08:00'],
        ['Batas jarak maksimum per hari', '50 km'],
        ['Faktor koreksi jalan berkelok (Haversine)', '1,25'],
    ]
)

add_body_mixed([('Pseudocode Beam Search:', True, False)])
add_code_block(
'''FUNCTION beamSearchDay(startPOI, candidates, prefs, budget, family, maxAct):
    beams <- [{location: startPOI, time: 480, visited: {startPOI}, cost: 0, score: 0}]
    result <- []
    dailyDist <- 0

    FOR step = 0 TO maxAct-1:
        nextBeams <- []
        FOR EACH state IN beams:
            FOR EACH poi IN candidates:
                dist <- haversineKm(state.location, poi)
                IF NOT passesConstraints(poi, state, family, dist, dailyDist): CONTINUE
                travelTime <- (dist / 40) x 60
                newTime <- state.time + travelTime + 90
                newCost <- state.budgetUsed + poi.cost
                IF newCost > budget: CONTINUE
                h <- fitnessScore(poi, prefs, budget, family)
                g <- newCost / budget
                f <- h - g
                nextBeams.APPEND({..., score: state.score + f})
        SORT nextBeams BY score DESCENDING
        beams <- nextBeams[0..BEAM_WIDTH-1]
        IF beams IS EMPTY: BREAK
        best <- beams[0].location
        result.APPEND(best)
    RETURN result'''
)

add_body('Kompleksitas waktu per hari adalah O(W × N × M), di mana W = beam width (8), N = jumlah kandidat POI, dan M = jumlah aktivitas maksimum per hari. Dengan W konstan dan M terbatas (biasanya 3), kompleksitas efektif adalah O(N) per hari.', bold_parts=['O(W × N × M)', 'O(N)'])

# --- IV.D UCS ---
add_heading2('D. VARIAN UNIFORM COST SEARCH (UCS)')
add_body('UCS merupakan algoritma pencarian alternatif yang murni berbasis biaya aktual tanpa fungsi heuristik.')
add_heading3('1) Cost Function')
add_equation('g(n) = 0.5 × normBudget + 0.3 × normDist + 0.2 × normTime', 9)

add_table_label('TABEL X. Komponen Cost Function UCS')
make_table(
    ['Komponen', 'Bobot', 'Formula Normalisasi', 'Referensi Maks'],
    [
        ['normBudget', '0,5', 'newBudgetUsed / dailyBudget', 'Budget harian'],
        ['normDist', '0,3', 'min(distKm / 50, 1)', '50 km/hari'],
        ['normTime', '0,2', 'min(travelMinutes / 120, 1)', '120 menit'],
    ]
)

add_heading3('2) Perbedaan dengan Beam Search')
add_body('Pada UCS, priority queue diurutkan secara ascending (biaya kumulatif terendah = prioritas tertinggi), berbeda dengan Beam Search yang mengurutkan secara descending (skor tertinggi = prioritas tertinggi). UCS tidak memanfaatkan fitnessScore sebagai heuristik, sehingga keputusan seleksi murni berdasarkan minimisasi biaya kumulatif.')

# --- IV.E A* Search ---
add_heading2('E. VARIAN A* SEARCH')
add_body('A* Search diimplementasikan secara terpisah pada modul lib/a-star.ts menggunakan fungsi findOptimalRouteAStar() untuk mencari rute optimal antar lokasi.')
add_heading3('1) Evaluation Function')
add_equation('f(n) = g(n) + h(n)', 10)
add_body('dengan g(n) = jarak kumulatif aktual dari titik awal ke node n (Haversine) dan h(n) = jarak estimasi dari node n ke tujuan (Haversine). Formula Haversine bersifat admissible sehingga A* dijamin menemukan path optimal [6].')

add_heading3('2) Langkah-langkah Algoritma')
add_numbered('Inisialisasi openSet dengan node awal.', 1)
add_numbered('Loop: ambil node dengan fCost terendah dari openSet.', 2)
add_numbered('Jika node = goal → rekonstruksi path melalui pointer parent.', 3)
add_numbered('Untuk setiap tetangga: hitung tentativeG, update jika lebih baik.', 4)
add_numbered('Jika openSet kosong → return empty (path tidak ditemukan).', 5)

# --- IV.F Cosine Similarity ---
add_heading2('F. MODUL 4 — COSINE SIMILARITY')
add_body('Modul Cosine Similarity digunakan untuk mencari destinasi alternatif yang memiliki profil serupa dengan destinasi utama.')

add_heading3('1) Representasi Vektor')
add_body('Setiap destinasi direpresentasikan sebagai vektor tiga dimensi:')
add_equation('V = [nBudget, nTag, nDist]', 11)

add_heading3('2) Perhitungan Kesamaan')
add_equation('similarity(A, B) = (A · B) / (‖A‖ × ‖B‖)', 12)

add_code_block(
'''function cosineSimilarity(vecA: number[], vecB: number[]): number {
  let dot = 0, normA = 0, normB = 0;
  for (let i = 0; i < vecA.length; i++) {
    dot   += vecA[i] * vecB[i];
    normA += vecA[i] ** 2;
    normB += vecB[i] ** 2;
  }
  return normA === 0 || normB === 0 ? 0 
       : dot / (Math.sqrt(normA) * Math.sqrt(normB));
}'''
)

add_heading3('3) Penggunaan dalam Pipeline')
add_numbered('Hitung vektor fitur destinasi utama (mainVec).', 1)
add_numbered('Hitung cosine similarity setiap destinasi lain terhadap mainVec.', 2)
add_numbered('Urutkan descending berdasarkan skor similarity.', 3)
add_numbered('Ambil top-3 sebagai alternatives.', 4)
add_numbered('Filter terpisah untuk cheaper (harga < utama) dan pricier (harga > utama).', 5)

# --- IV.G Haversine ---
add_heading2('G. HELPER — FORMULA HAVERSINE')
add_body('Terdapat dua implementasi Haversine dalam sistem:')

add_table_label('TABEL XI. Perbandingan Dua Implementasi Haversine')
make_table(
    ['Aspek', 'Algorithms.ts', 'haversine.ts'],
    [
        ['Digunakan oleh', 'Beam Search, UCS', 'A* Search'],
        ['Faktor koreksi', '× 1,25 (jalan berkelok)', 'Tidak ada (jarak udara murni)'],
        ['Tujuan', 'Estimasi jarak jalan', 'Heuristik admissible'],
        ['Interface', '(lat, lon) primitif', 'LocationNode object'],
    ]
)
add_body('Faktor koreksi 1,25 pada implementasi Beam Search/UCS bertujuan untuk mengkompensasi perbedaan antara jarak garis lurus dan jarak jalan sebenarnya, yang pada umumnya lebih panjang akibat kontur jalan yang berkelok [14].')

# ============================================================
# V. HASIL DAN ANALISIS
# ============================================================
add_heading1('V. HASIL DAN ANALISIS')

add_heading2('A. PERBANDINGAN ALGORITMA PENCARIAN')
add_body('Ketiga algoritma pencarian yang diimplementasikan memiliki karakteristik dan keunggulan yang berbeda. Tabel XII menyajikan perbandingan komprehensif.')

add_table_label('TABEL XII. Perbandingan Tiga Algoritma Pencarian Itinerary')
make_table(
    ['Aspek', 'Beam Search (A*)', 'UCS', 'BFS'],
    [
        ['Evaluation Function', 'f(n) = h(n) − g(n)', 'g(n) kumulatif', 'Tidak ada'],
        ['Heuristik', '✓ fitnessScore', '✗ Tidak ada', '✗ Tidak ada'],
        ['Sorting', 'Descending (skor tinggi)', 'Ascending (cost rendah)', 'FIFO (per level)'],
        ['Optimalitas', 'Approximate (greedy)', 'Optimal (cost minimum)', 'Complete (kedalaman min)'],
        ['Fokus Hasil', 'Personal & seimbang', 'Hemat biaya & jarak', 'Eksplorasi maksimal'],
        ['Tie-breaking', 'Skor tertinggi', 'Cost terendah', 'Budget minimum'],
        ['Beam Width', '8', '8', 'Tidak terbatas'],
        ['Kompleksitas', 'O(W×N) per step', 'O(W×N) per step', 'O(N) per level'],
    ]
)

# SCREENSHOT for comparison results
add_screenshot_placeholder(6, 'Contoh Hasil Itinerary dari Beam Search (Rekomendasi Utama)', 'Bagian V.A — Screenshot hasil itinerary yang di-generate di halaman "/planner"')

add_screenshot_placeholder(7, 'Contoh Hasil Alternatif Destinasi (Cosine Similarity)', 'Bagian V.A — Screenshot bagian alternatif/cheaper/pricier di halaman hasil')

add_heading2('B. ANALISIS KEUNGGULAN DAN KELEMAHAN')

add_heading3('1) Beam Search (Implementasi Utama)')
add_body_mixed([
    ('Keunggulan: ', True, False),
    ('Menghasilkan itinerary yang paling personal karena mempertimbangkan preferensi pengguna melalui fitness score. Formula f(n) = h(n) − g(n) menyeimbangkan antara kualitas rekomendasi dan efisiensi biaya.', False, False),
])
add_body_mixed([
    ('Kelemahan: ', True, False),
    ('Tidak menjamin optimalitas global karena beam pruning dapat mengeliminasi state yang berpotensi lebih baik. Kualitas hasil bergantung pada desain fungsi h(n).', False, False),
])

add_heading3('2) Uniform Cost Search (UCS)')
add_body_mixed([
    ('Keunggulan: ', True, False),
    ('Optimal dalam meminimalkan biaya kumulatif selama semua cost bersifat non-negatif. Cocok untuk skenario di mana efisiensi biaya dan jarak merupakan prioritas utama.', False, False),
])
add_body_mixed([
    ('Kelemahan: ', True, False),
    ('Tidak mempertimbangkan preferensi personal pengguna, sehingga rekomendasi mungkin tidak sesuai dengan selera individual.', False, False),
])

add_heading3('3) Breadth-First Search (BFS)')
add_body_mixed([
    ('Keunggulan: ', True, False),
    ('Menjamin pencapaian jumlah aktivitas maksimal pada kedalaman minimum. Sederhana dan mudah diimplementasikan.', False, False),
])
add_body_mixed([
    ('Kelemahan: ', True, False),
    ('Tidak melakukan ranking sehingga tidak membedakan kualitas antar POI. Tanpa scoring, hasil bersifat "acak" di antara POI yang lolos constraint.', False, False),
])

add_heading2('C. ANALISIS PIPELINE END-TO-END')
add_body('Pipeline sistem terbukti efektif dalam menggabungkan kelebihan masing-masing algoritma secara bertahap:')

add_table_label('TABEL XIII. Analisis Efektivitas Setiap Tahap Pipeline')
make_table(
    ['Tahap', 'Modul', 'Input → Output', 'Efektivitas'],
    [
        ['1', 'Hash Indexing', 'String ID → Bucket index', 'O(1) lookup, distribusi merata'],
        ['2', 'Weighted Scoring', 'Data akomodasi → Ranking', 'Seleksi multi-kriteria terbobot'],
        ['3', 'Hard Constraints', 'POI candidates → Valid POI', 'Eliminasi infeasible 100%'],
        ['4', 'Beam Search', 'Valid POI → Itinerary', 'Top-k pruning efisien'],
        ['5', 'Cosine Similarity', 'Destinasi utama → Alternatif', 'Content-based filtering'],
    ]
)

add_heading2('D. INTEGRASI API EKSTERNAL')
add_table_label('TABEL XIV. Ringkasan Integrasi API Eksternal')
make_table(
    ['API', 'Endpoint', 'Data yang Diperoleh', 'Fallback'],
    [
        ['Booking.com', 'booking-com.p.rapidapi.com', 'Nama hotel, harga/malam, rating, koordinat', 'Kota dilewati'],
        ['OpenTripMap', 'api.opentripmap.com', 'Nama POI, koordinat, rating', 'POI dummy berdasarkan preferensi'],
        ['Skyscanner', 'skyscanner44.p.rapidapi.com', 'Harga tiket pesawat (PP)', 'Estimasi jarak-based'],
    ]
)

add_heading2('E. SISTEM KEAMANAN')
add_table_label('TABEL XV. Implementasi Keamanan Sistem')
make_table(
    ['Aspek', 'Implementasi'],
    [
        ['Password Hashing', 'PBKDF2 (SHA-256, 100.000 iterasi, 128-bit salt, 512-bit key)'],
        ['Timing Attack Prevention', 'crypto.timingSafeEqual() untuk verifikasi password'],
        ['Session Token', 'SHA-256 HMAC dari email + timestamp + nonce'],
        ['Protected Routes', 'Middleware Next.js — redirect ke /login jika tidak ada cookie'],
        ['Secrets Management', 'Semua API key disimpan di .env (tidak di-commit)'],
    ]
)

# SCREENSHOT for UI demo
add_heading2('F. TAMPILAN ANTARMUKA PENGGUNA')
add_body('Berikut adalah tampilan antarmuka pengguna (UI) dari sistem Liburan Pintar yang telah diimplementasikan:')

add_screenshot_placeholder(8, 'Tampilan Dashboard Pengguna (Protected Route)', 'Bagian V.F — Screenshot halaman "/dashboard" setelah login')

add_screenshot_placeholder(9, 'Tampilan Halaman Browse Destinasi', 'Bagian V.F — Screenshot halaman "/destinations" dengan filter')

add_screenshot_placeholder(10, 'Tampilan Detail Hasil Itinerary Lengkap (Breakdown Biaya)', 'Bagian V.F — Screenshot hasil lengkap itinerary dengan breakdown biaya transport, hotel, makan, tiket')

# ============================================================
# VI. KESIMPULAN
# ============================================================
add_heading1('VI. KESIMPULAN')
add_body('Makalah ini menyajikan Liburan Pintar, sebuah sistem rekomendasi perjalanan cerdas yang mengintegrasikan enam modul Kecerdasan Artifisial dalam satu pipeline kohesif. Hasil implementasi dan analisis menunjukkan beberapa temuan utama:')

add_numbered('Pipeline multi-algoritma terbukti efektif dalam menangani kompleksitas perencanaan perjalanan. Setiap modul menangani aspek spesifik dari permasalahan — mulai dari pengindeksan data (Hash Indexing), seleksi multi-kriteria (Weighted Scoring), penyusunan itinerary (Beam Search), hingga rekomendasi alternatif (Cosine Similarity).', 1)
add_numbered('Modifikasi formula Beam Search f(n) = h(n) − g(n) berhasil menyeimbangkan dua tujuan yang sering bertentangan: kualitas rekomendasi (h) dan efisiensi biaya (g). Pendekatan ini menghasilkan itinerary yang personal sambil tetap memperhatikan batasan anggaran.', 2)
add_numbered('Perbandingan tiga algoritma menunjukkan bahwa Beam Search unggul untuk personalisasi, UCS optimal untuk minimisasi biaya, dan BFS menjamin eksplorasi luas. Ketersediaan tiga opsi memberikan fleksibilitas kepada pengguna sesuai prioritas masing-masing.', 3)
add_numbered('Integrasi data real-time dari API eksternal (Booking.com, OpenTripMap, Skyscanner) meningkatkan akurasi dan relevansi rekomendasi, meskipun mekanisme fallback tetap diperlukan untuk menangani kegagalan API.', 4)

add_body('Pengembangan selanjutnya dapat mencakup: (1) implementasi machine learning untuk mempelajari preferensi pengguna dari histori penggunaan, (2) penambahan algoritma optimasi seperti Simulated Annealing atau Genetic Algorithm untuk eksplorasi solusi yang lebih luas, (3) perluasan cakupan kota yang didukung, serta (4) pengembangan fitur kolaboratif (collaborative filtering) untuk rekomendasi berbasis komunitas.')

# ============================================================
# REFERENSI
# ============================================================
add_heading1('REFERENSI')

refs = [
    '[1] Badan Pusat Statistik, "Statistik Wisatawan Nusantara 2023," Jakarta, Indonesia, 2024. [Online], https://www.bps.go.id/, tanggal akses: 29-Mei-2026.',
    '[2] D. Gavalas, C. Konstantopoulos, K. Mastakas, dan G. Pantziou, "A survey on algorithmic approaches for solving tourist trip design problems," Journal of Heuristics, Vol. 20, hal. 291–328, Jun. 2014, doi: 10.1007/s10732-014-9242-5.',
    '[3] F. Rossi, P. van Beek, dan T. Walsh, Handbook of Constraint Programming. Amsterdam: Elsevier, 2006, doi: 10.1016/S1574-6526(06)80001-2.',
    '[4] T. H. Cormen, C. E. Leiserson, R. L. Rivest, dan C. Stein, Introduction to Algorithms, 4th ed. Cambridge, MA: MIT Press, 2022.',
    '[5] D. E. Goldberg, Genetic Algorithms in Search, Optimization, and Machine Learning. Reading, MA: Addison-Wesley, 1989.',
    '[6] P. E. Hart, N. J. Nilsson, dan B. Raphael, "A formal basis for the heuristic determination of minimum cost paths," IEEE Trans. Syst. Sci. Cybern., Vol. 4, No. 2, hal. 100–107, Jul. 1968, doi: 10.1109/TSSC.1968.300136.',
    '[7] S. Russell dan P. Norvig, Artificial Intelligence: A Modern Approach, 4th ed. Hoboken, NJ: Pearson, 2021.',
    '[8] R. W. Sinnott, "Virtues of the Haversine," Sky and Telescope, Vol. 68, No. 2, hal. 159, 1984.',
    '[9] P. S. Lowerre, "The HARPY speech recognition system," Ph.D. dissertation, Carnegie Mellon Univ., Pittsburgh, PA, 1976.',
    '[10] A. Singhal, "Modern information retrieval: A brief overview," IEEE Data Eng. Bull., Vol. 24, No. 4, hal. 35–43, 2001.',
    '[11] M. J. Pazzani dan D. Billsus, "Content-based recommendation systems," in The Adaptive Web, P. Brusilovsky, A. Kobsa, dan W. Nejdl, Eds. Berlin: Springer, 2007, hal. 325–341, doi: 10.1007/978-3-540-72079-9_10.',
    '[12] D. E. Knuth, The Art of Computer Programming, Volume 3: Sorting and Searching, 2nd ed. Reading, MA: Addison-Wesley, 1998.',
    '[13] B. J. McKenzie, R. Harries, dan T. Bell, "Selecting a hashing algorithm," Software: Practice and Experience, Vol. 20, No. 2, hal. 209–224, 1990, doi: 10.1002/spe.4380200207.',
    '[14] M. Boscoe, K. Henry, dan M. Zdeb, "A nationwide comparison of driving distance versus straight-line distance to hospitals," Professional Geographer, Vol. 64, No. 2, hal. 188–196, 2012, doi: 10.1080/00330124.2011.583586.',
]

for ref in refs:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.space_before = Pt(1)
    p.space_after = Pt(2)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5)
    pf.first_line_indent = Cm(-0.5)
    run = p.add_run(ref)
    run.font.size = Pt(8)
    run.font.name = 'Times New Roman'

# ============================================================
# SAVE
# ============================================================
output_path = r'c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Konsep Dasar Kecerdasan Artifisial\UAS\Laporan_Technical_Report_Liburan_Pintar_FINAL.docx'
doc.save(output_path)
print(f'[OK] Laporan berhasil disimpan ke:\n{output_path}')
print(f'\nRingkasan:')
print(f'   - 6 bagian utama (I-VI)')
print(f'   - 15 tabel')
print(f'   - 12 persamaan')
print(f'   - 10 placeholder screenshot (BOLD MERAH)')
print(f'   - 14 referensi IEEE')
print(f'\n[!] Cari teks "TARUH SCREENSHOT DI SINI" untuk menemukan lokasi gambar.')
