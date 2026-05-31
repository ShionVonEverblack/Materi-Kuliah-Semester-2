import { NodePOI, BeamState } from "./registry"; // Mengimpor tipe/interface NodePOI dan BeamState dari registry.ts untuk pengecekan tipe

// =========================================================================
// MODUL 1 — Hash Indexing
// =========================================================================
// Fungsi formulaHash menerima input string 'str' dan parameter pembagi tabel 'M' (default 200)
export function formulaHash(str: string, M = 200): number {
  let sum = 0; // Menginisialisasi variabel penampung hasil penjumlahan dengan nilai awal 0
  // Melakukan perulangan untuk menjumlahkan nilai ASCII setiap karakter dikali dengan posisinya (1-based)
  for (let i = 0; i < str.length; i++) sum += str.charCodeAt(i) * (i + 1);
  return sum % M; // Mengembalikan sisa hasil bagi (modulo) dari sum terhadap M agar nilai masuk indeks tabel
}

// =========================================================================
// HELPER — Haversine Distance (km)
// =========================================================================
// Menghitung jarak lengkung bumi antara dua koordinat geografis (lat/lon) dalam satuan kilometer
export function haversineDistance(
  lat1: number, lon1: number,
  lat2: number, lon2: number
): number {
  const R    = 6371; // Jari-jari rata-rata planet Bumi dalam satuan kilometer
  const dLat = (lat2 - lat1) * (Math.PI / 180); // Selisih latitude diubah dari derajat ke radian
  const dLon = (lon2 - lon1) * (Math.PI / 180); // Selisih longitude diubah dari derajat ke radian
  // Rumus matematika bagian pertama Haversine (kuadrat setengah tali busur koordinat)
  const a    =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(lat1 * (Math.PI / 180)) * Math.cos(lat2 * (Math.PI / 180)) *
    Math.sin(dLon / 2) ** 2;
  // Menghitung jarak sudut lingkaran besar dan dikalikan dengan faktor detour 1.25 untuk rute belokan nyata
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a)) * 1.25;
}

// Fungsi pembantu untuk mempermudah pemanggilan rumus Haversine langsung menggunakan dua objek NodePOI
export function haversineKm(a: NodePOI, b: NodePOI): number {
  return haversineDistance(a.lat, a.lon, b.lat, b.lon); // Mengirim data lat/lon objek a dan b ke haversineDistance
}

// =========================================================================
// MODUL 3B — Hard Constraints Filter
// Jam operasional, maks 50 km/hari, family, sudah dikunjungi
// =========================================================================
// Memeriksa apakah tempat wisata (POI) layak dikunjungi berdasarkan batasan rute dan preferensi pengguna
export function passesConstraints(
  poi: NodePOI,
  state: BFSState,
  withFamily: boolean,
  distanceFromLastKm: number,
  dailyDistanceSoFar: number
): boolean {
  const hour = Math.floor(state.time / 60); // Mengonversi waktu saat ini (dalam menit) menjadi jam bulat
  if (hour < (poi.openHour  ?? 8))  return false; // Jika waktu saat ini sebelum jam buka POI, maka ditolak
  if (hour > (poi.closeHour ?? 21)) return false; // Jika waktu saat ini setelah jam tutup POI, maka ditolak
  if (dailyDistanceSoFar + distanceFromLastKm > 50) return false; // Jika total jarak hari itu melebihi 50 km, ditolak
  if (withFamily && !poi.familyFriendly) return false;            // Jika membawa keluarga tetapi POI tidak ramah keluarga, ditolak
  if (state.visited.has(poi.id)) return false;                    // Jika tempat wisata sudah dikunjungi hari ini, ditolak
  return true; // Mengembalikan true jika semua batasan keras di atas terpenuhi
}

// =========================================================================
// MODUL 3C — BFS per hari
// BFS: ekspansi level per level (step = 1 aktivitas).
// Tidak ada scoring/cost — semua node yang valid di-expand rata.
// Dari semua state di level terakhir, pilih path terpanjang (maks aktivitas).
// Jika ada tie, pilih path dengan budget terpakai paling kecil.
// =========================================================================

// Mendefinisikan interface BFSState untuk melacak status perjalanan di setiap cabang BFS
interface BFSState {
  location:   NodePOI; // Lokasi tempat wisata saat ini
  time:       number; // Waktu saat ini (dalam menit dari tengah malam)
  visited:    Set<string>; // Kumpulan ID tempat wisata yang sudah dikunjungi hari ini
  budgetUsed: number; // Jumlah anggaran/biaya yang telah terpakai
  path:       NodePOI[]; // Rekaman urutan perjalanan untuk melacak rute
}

// Fungsi utama BFS harian untuk mencari rute perjalanan optimal
export function bfsDay(
  startPOI: NodePOI,
  candidates: NodePOI[],
  dailyBudget: number,
  withFamily: boolean,
  maxActivities: number
): NodePOI[] {
  // Antrean utama BFS: Inisialisasi level 0 berisi satu state awal (misal: hotel)
  const queue: BFSState[] = [{
    location:   startPOI, // Lokasi awal keberangkatan
    time:       8 * 60, // Perjalanan dimulai pada pukul 08:00 (480 menit)
    visited:    new Set([startPOI.id]), // Riwayat kunjungan diawali dari ID titik mulai
    budgetUsed: 0, // Biaya awal terpakai bernilai 0
    path:       [], // Urutan rute dimulai dari array kosong
  }];

  let bestPath: NodePOI[]  = []; // Menyimpan rute terbaik yang berhasil ditemukan
  let dailyDistanceSoFar   = 0; // Melacak akumulasi total jarak yang telah ditempuh sepanjang hari

  // Menyalin antrean awal ke currentLevel untuk memulai eksplansi tingkat BFS pertama
  let currentLevel = queue;

  // Melakukan pencarian level demi level (setiap level mewakili satu langkah aktivitas/wisata)
  for (let step = 0; step < maxActivities; step++) {
    const nextLevel: BFSState[] = []; // Menampung semua kemungkinan state baru di tingkat berikutnya

    // Menjelajahi setiap skenario rute dari tingkat saat ini
    for (const state of currentLevel) {
      // Menguji setiap calon tempat wisata tujuan berikutnya
      for (const poi of candidates) {
        const distKm        = haversineKm(state.location, poi); // Menghitung jarak dari lokasi saat ini ke kandidat POI
        const travelMinutes = (distKm / 40) * 60; // Menghitung waktu perjalanan (menit) dengan asumsi kecepatan rata-rata 40 km/jam

        // Memeriksa kelayakan calon destinasi menggunakan penyaring batasan keras
        if (!passesConstraints(poi, state, withFamily, distKm, dailyDistanceSoFar)) continue;

        const newBudget = state.budgetUsed + poi.cost; // Mengakumulasikan anggaran jika mengunjungi POI baru ini
        if (newBudget > dailyBudget) continue; // Jika melebihi batas anggaran harian pengguna, dilewati

        const newTime = state.time + travelMinutes + 90; // Waktu baru dihitung dari waktu sekarang + perjalanan + 90 menit wisata

        // Memasukkan state baru yang valid ke dalam penampung tingkat berikutnya
        nextLevel.push({
          location:   poi, // Lokasi diperbarui ke tempat wisata baru
          time:       newTime, // Waktu saat ini diperbarui
          visited:    new Set([...state.visited, poi.id]), // ID tempat wisata ditambahkan ke daftar riwayat kunjungan
          budgetUsed: newBudget, // Anggaran terpakai diperbarui
          path:       [...state.path, poi], // Menambahkan POI baru ini ke dalam riwayat urutan perjalanan
        });
      }
    }

    if (nextLevel.length === 0) break; // Jika tidak ada destinasi baru yang valid untuk dikunjungi, pencarian berhenti

    // Mengambil lokasi perwakilan di level sebelumnya dan level baru untuk memperbarui akumulasi jarak harian
    const repPrev = currentLevel[0].location; // Lokasi representatif di tingkat saat ini
    const repNext = nextLevel[0].location; // Lokasi representatif di tingkat berikutnya
    dailyDistanceSoFar += haversineKm(repPrev, repNext); // Menambahkan jarak tempuh antar-tingkat ke akumulasi jarak harian

    // Mengurutkan skenario rute di tingkat berikutnya dari biaya termurah ke termahal
    nextLevel.sort((a, b) => a.budgetUsed - b.budgetUsed);
    bestPath = nextLevel[0].path; // Mengambil rute perjalanan dari state dengan biaya paling hemat sebagai yang terbaik

    currentLevel = nextLevel; // Memperbarui tingkat pencarian BFS ke tingkat berikutnya untuk langkah selanjutnya
  }

  return bestPath; // Mengembalikan rute perjalanan terbaik yang berhasil disusun
}

// =========================================================================
// MODUL 4 — Cosine Similarity
// =========================================================================
// Menghitung kemiripan kosinus antara dua buah vektor numerik untuk pencocokan minat/profil
export function cosineSimilarity(vecA: number[], vecB: number[]): number {
  let dot = 0, normA = 0, normB = 0; // Menginisialisasi perkalian titik, kuadrat norma A, dan kuadrat norma B
  // Melakukan perulangan di setiap dimensi untuk menghitung nilai dot product dan norma vektor
  for (let i = 0; i < vecA.length; i++) {
    dot   += vecA[i] * vecB[i]; // Menjumlahkan hasil kali antar elemen sejajar
    normA += vecA[i] ** 2; // Menjumlahkan kuadrat elemen vektor A
    normB += vecB[i] ** 2; // Menjumlahkan kuadrat elemen vektor B
  }
  // Mencegah pembagian nol (jika norma 0 return 0), jika aman mengembalikan hasil bagi dot product terhadap panjang kedua vektor
  return normA === 0 || normB === 0 ? 0 : dot / (Math.sqrt(normA) * Math.sqrt(normB));
}

// =========================================================================
// MODUL 2 — Weighted Scoring (untuk pilih hotel/kota tujuan)
// w1*nBudget + w2*nTag + w3*nDist
// =========================================================================
// Memberikan bobot nilai gabungan dari kriteria anggaran, tag kecocokan, dan jarak tempuh
export function weightedScore(
  nBudget: number, // Nilai kecocokan anggaran ter-normalisasi
  nTag: number, // Nilai kecocokan tag/kategori ter-normalisasi
  nDist: number, // Nilai jarak tempuh ter-normalisasi
  w1 = 0.5, w2 = 0.3, w3 = 0.2 // Bobot masing-masing kriteria (default Budget 50%, Minat 30%, Jarak 20%)
): number {
  return w1 * nBudget + w2 * nTag + w3 * nDist; // Mengembalikan hasil perkalian metrik dengan bobotnya masing-masing
}