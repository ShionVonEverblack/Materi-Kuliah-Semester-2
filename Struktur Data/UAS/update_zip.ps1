$ErrorActionPreference = "Stop"

# Copy v3 to v4
Copy-Item "c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Struktur Data\UAS\Laporan UAS Struktur Data Revisi v3.docx" "c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Struktur Data\UAS\Laporan UAS Struktur Data Revisi v4.docx" -Force

Add-Type -AssemblyName System.IO.Compression.FileSystem

$zipPath = "c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Struktur Data\UAS\Laporan UAS Struktur Data Revisi v4.docx"
$zip = [System.IO.Compression.ZipFile]::Open($zipPath, [System.IO.Compression.ZipArchiveMode]::Update)
$entry = $zip.GetEntry("word/document.xml")

$stream = $entry.Open()
$reader = New-Object System.IO.StreamReader($stream)
$xml = $reader.ReadToEnd()
$stream.Close()
$reader.Close()

# Modifications
$xml = $xml -replace 'Operasi utamanya adalah Insert \(saat Register\) dan Search \(saat Login\)\.', 'Struktur data ini mendukung tiga operasi dominan: Penambahan (Insert saat Register), Pencarian (Search saat Login), dan Penghapusan (Delete saat hapus akun).'
$xml = $xml -replace 'tidak dapat dikembalikan \(one-way function\)\.', 'tidak dapat dikembalikan (one-way function). Jika struktur data tidak efisien, sistem rentan terhadap peretasan (brute force) dan operasi masal akan memicu bottleneck.'
$xml = $xml -replace 'Loop karakter memiliki kompleksitas O\(n\)', 'Analisis Kompleksitas Waktu (Time Complexity): Loop karakter memiliki kompleksitas O(n)'
$xml = $xml -replace 'Kompleksitas ruang per pengguna adalah O\(1\): hash', 'Analisis Kompleksitas Ruang (Space Complexity): Kompleksitas ruang per pengguna adalah O(1): hash'

$deleteCode = 'return inputHash === user.hash;</w:t><w:br/><w:br/><w:t xml:space="preserve">Kode Hapus Akun (Operasi Delete):</w:t><w:br/><w:t xml:space="preserve">function deleteUser(username, inputPassword) {</w:t><w:br/><w:t xml:space="preserve">    if (loginUser(username, inputPassword)) {</w:t><w:br/><w:t xml:space="preserve">        const index = database.findIndex(u =&gt; u &amp;&amp; u.username === username);</w:t><w:br/><w:t xml:space="preserve">        if (index !== -1) {</w:t><w:br/><w:t xml:space="preserve">            database[index] = null; // Menandai slot sebagai kosong</w:t><w:br/><w:t xml:space="preserve">            return true;</w:t><w:br/><w:t xml:space="preserve">        }</w:t><w:br/><w:t xml:space="preserve">    }</w:t><w:br/><w:t xml:space="preserve">    return false;</w:t><w:br/><w:t xml:space="preserve">'
$xml = $xml -replace 'return inputHash === user\.hash;', $deleteCode

# Delete old entry and create new one to avoid size mismatch issues
$entry.Delete()
$newEntry = $zip.CreateEntry("word/document.xml")
$newStream = $newEntry.Open()
$writer = New-Object System.IO.StreamWriter($newStream)
$writer.Write($xml)
$writer.Flush()
$newStream.Close()
$writer.Close()

$zip.Dispose()
Write-Host "Success"
