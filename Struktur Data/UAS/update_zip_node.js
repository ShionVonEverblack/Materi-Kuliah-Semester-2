const AdmZip = require('adm-zip');
const fs = require('fs');

try {
    const zip = new AdmZip('Laporan UAS Struktur Data Revisi v3.docx');
    let xml = zip.readAsText('word/document.xml');

    xml = xml.replace(/Operasi utamanya adalah Insert \(saat Register\) dan Search \(saat Login\)\./g, 'Struktur data ini mendukung tiga operasi dominan: Penambahan (Insert saat Register), Pencarian (Search saat Login), dan Penghapusan (Delete saat hapus akun).');
    
    xml = xml.replace(/tidak dapat dikembalikan \(one-way function\)\./g, 'tidak dapat dikembalikan (one-way function). Jika struktur data tidak efisien, sistem rentan terhadap peretasan (brute force) dan operasi masal akan memicu bottleneck yang menurunkan performa aplikasi.');
    
    xml = xml.replace(/Loop karakter memiliki kompleksitas O\(n\)/g, 'Analisis Kompleksitas Waktu (Time Complexity): Loop karakter memiliki kompleksitas O(n)');
    
    xml = xml.replace(/Kompleksitas ruang per pengguna adalah O\(1\): hash/g, 'Analisis Kompleksitas Ruang (Space Complexity): Kompleksitas ruang per pengguna adalah O(1): hash');

    const deleteCode = 'return inputHash === user.hash;</w:t><w:br/><w:br/><w:t xml:space="preserve">Kode Hapus Akun (Operasi Delete):</w:t><w:br/><w:t xml:space="preserve">function deleteUser(username, inputPassword) {</w:t><w:br/><w:t xml:space="preserve">    if (loginUser(username, inputPassword)) {</w:t><w:br/><w:t xml:space="preserve">        const index = database.findIndex(u =&gt; u &amp;&amp; u.username === username);</w:t><w:br/><w:t xml:space="preserve">        if (index !== -1) {</w:t><w:br/><w:t xml:space="preserve">            database[index] = null; // Menandai slot sebagai kosong</w:t><w:br/><w:t xml:space="preserve">            return true;</w:t><w:br/><w:t xml:space="preserve">        }</w:t><w:br/><w:t xml:space="preserve">    }</w:t><w:br/><w:t xml:space="preserve">    return false;</w:t><w:br/><w:t xml:space="preserve">';
    
    xml = xml.replace(/return inputHash === user\.hash;/g, deleteCode);

    zip.updateFile('word/document.xml', Buffer.from(xml, 'utf8'));
    zip.writeZip('Laporan UAS Struktur Data Revisi v4.docx');
    console.log('Success');
} catch (e) {
    console.error('Error:', e);
}
