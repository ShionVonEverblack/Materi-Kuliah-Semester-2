$ErrorActionPreference = "Stop"
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0 # wdAlertsNone
    
    $docPath = 'c:\Users\Hype\OneDrive\Desktop\Kuliah\Semester2\Struktur Data\UAS\Laporan UAS Struktur Data Revisi v4.docx'
    $doc = $word.Documents.Open($docPath)
    
    Function ReplaceText([string]$fText, [string]$rText) {
        $find = $doc.Content.Find
        $find.ClearFormatting()
        $find.Replacement.ClearFormatting()
        
        $matchCase = $false; $matchWholeWord = $false; $matchWildcards = $false; $matchSoundsLike = $false;
        $matchAllWordForms = $false; $forward = $true; $wrap = 1; $format = $false; $replace = 2;
        
        $find.Execute([ref]$fText, [ref]$matchCase, [ref]$matchWholeWord, [ref]$matchWildcards, [ref]$matchSoundsLike, [ref]$matchAllWordForms, [ref]$forward, [ref]$wrap, [ref]$format, [ref]$rText, [ref]$replace) | Out-Null
    }

    ReplaceText -fText "Operasi utamanya adalah Insert (saat Register) dan Search (saat Login)." -rText "Struktur data ini mendukung tiga operasi dominan: Penambahan (Insert saat Register), Pencarian (Search saat Login), dan Penghapusan (Delete saat hapus akun)."

    ReplaceText -fText "tidak dapat dikembalikan (one-way function)." -rText "tidak dapat dikembalikan (one-way function). Jika struktur data tidak efisien, sistem rentan terhadap peretasan (brute force) dan operasi masal akan memicu bottleneck yang menurunkan performa aplikasi."

    ReplaceText -fText "Loop karakter memiliki kompleksitas O(n)" -rText "Analisis Kompleksitas Waktu (Time Complexity): Loop karakter memiliki kompleksitas O(n)"

    ReplaceText -fText "Kompleksitas ruang per pengguna adalah O(1): hash" -rText "Analisis Kompleksitas Ruang (Space Complexity): Kompleksitas ruang per pengguna adalah O(1): hash"

    $find = $doc.Content.Find
    $find.ClearFormatting()
    $find.Text = "return inputHash === user.hash;"
    $find.Forward = $true
    if ($find.Execute()) {
        $rng = $find.Parent
        $rng.Collapse(0) # wdCollapseEnd
        $rng.Move(4, 2) | Out-Null # wdParagraph
        
        $deleteCode = "Kode Hapus Akun (Operasi Delete):`nfunction deleteUser(username, inputPassword) {`n    if (loginUser(username, inputPassword)) {`n        const index = database.findIndex(u => u && u.username === username);`n        if (index !== -1) {`n            database[index] = null; // Menandai slot kosong`n            return true;`n        }`n    }`n    return false;`n}`n`n"
        
        $rng.InsertBefore($deleteCode)
    }

    $doc.Save()
    $doc.Close([ref]$false)
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    Write-Host "Success"
} catch {
    Write-Host "Error: $_"
    if ($word) {
        $word.Quit()
        [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    }
}
