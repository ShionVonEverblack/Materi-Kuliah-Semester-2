$path = 'c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Struktur Data\UAS\Script_Presentasi_5menit_copy.docx'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip = [System.IO.Compression.ZipFile]::OpenRead($path)
$entry = $zip.Entries | Where-Object { $_.FullName -eq 'word/document.xml' }
$stream = $entry.Open()
$reader = New-Object IO.StreamReader($stream)
$xml = [xml]$reader.ReadToEnd()
$reader.Close()
$stream.Close()
$zip.Dispose()
$xml.document.body.p | ForEach-Object { $_.InnerText }
