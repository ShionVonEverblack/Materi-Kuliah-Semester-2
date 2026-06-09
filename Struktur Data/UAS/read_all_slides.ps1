$path = 'c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Struktur Data\UAS\Presentasi_Hashing_5menit.pptx'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip = [System.IO.Compression.ZipFile]::OpenRead($path)
foreach ($entry in $zip.Entries) {
    if ($entry.FullName -match '^ppt/slides/slide\d+\.xml$') {
        Write-Host ""
        Write-Host "--- $($entry.FullName) ---"
        $stream = $entry.Open()
        $reader = New-Object IO.StreamReader($stream)
        $xml = [xml]$reader.ReadToEnd()
        $reader.Close()
        $stream.Close()
        $xml.SelectNodes("//*[local-name()='t']") | ForEach-Object { Write-Output $_.InnerText }
    }
}
$zip.Dispose()
