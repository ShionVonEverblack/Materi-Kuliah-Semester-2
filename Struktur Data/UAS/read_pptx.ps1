$path = 'c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Struktur Data\UAS\Presentasi_Hashing_5menit.pptx'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip = [System.IO.Compression.ZipFile]::OpenRead($path)
$entry = $zip.Entries | Where-Object { $_.FullName -eq 'ppt/slides/slide5.xml' }
if ($entry) {
    $stream = $entry.Open()
    $reader = New-Object IO.StreamReader($stream)
    $xml = [xml]$reader.ReadToEnd()
    $reader.Close()
    $stream.Close()
    $xml.SelectNodes("//*[local-name()='t']") | ForEach-Object { $_.InnerText }
} else {
    Write-Host "Slide 5 not found."
}
$zip.Dispose()
