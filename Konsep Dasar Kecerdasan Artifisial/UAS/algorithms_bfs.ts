import { NodePOI, BeamState } from "./registry"; // Mengimpor antarmuka NodePOI dan BeamState dari file registry.ts

// =========================================================================
// MODUL 1 — Hash Indexing
// =========================================================================
export function formulaHash(str: string, M = 200): number { // Mendeklarasikan fungsi formulaHash yang diekspor, menerima teks str dan batas bucket M (default 200)
  let sum = 0; // Menginisialisasi variabel penampung sum dengan nilai 0
  for (let i = 0; i < str.length; i++) sum += str.charCodeAt(i) * (i + 1); // Looping karakter teks, mengalikan nilai ASCII dengan posisi (i + 1), dan menambahkannya ke sum
  return sum % M; // Mengembalikan sisa bagi dari sum dibagi M (hasil berupa angka indeks 0 s/d 199)
}

// =========================================================================
// HELPER — Haversine Distance (km)
// =========================================================================
export function haversineDistance( // Deklarasi fungsi haversineDistance untuk menghitung jarak antara dua koordinat
  lat1: number, lon1: number, // Parameter latitude dan longitude titik asal
  lat2: number, lon2: number // Parameter latitude dan longitude titik tujuan
): number {
  const R    = 6371; // Deklarasi konstanta R = 6371 (jari-jari rata-rata Bumi dalam kilometer)
  const dLat = (lat2 - lat1) * (Math.PI / 180); // Menghitung selisih latitude dan mengonversinya dari derajat ke radian
  const dLon = (lon2 - lon1) * (Math.PI / 180); // Menghitung selisih longitude dan mengonversinya dari derajat ke radian
  const a    = // Menerapkan rumus setengah chord length (tali busur) pangkat dua dari Haversine
    Math.sin(dLat / 2) ** 2 + // Bagian 1 rumus (latitude)
    Math.cos(lat1 * (Math.PI / 180)) * Math.cos(lat2 * (Math.PI / 180)) * // Bagian 2 rumus (mengalikan cosinus dua latitude)
    Math.sin(dLon / 2) ** 2; // Bagian 3 rumus (longitude)
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a)) * 1.25; // Menghitung jarak final dan mengalikannya dengan 1.25 (toleransi jalan berkelok)
}

export function haversineKm(a: NodePOI, b: NodePOI): number { // Fungsi pembantu haversineKm yang menerima obyek NodePOI a dan b
  return haversineDistance(a.lat, a.lon, b.lat, b.lon); // Memanggil fungsi haversineDistance menggunakan atribut koordinat dari obyek POI a dan b
}

// =========================================================================
// MODUL 3B — Hard Constraints Filter
// Jam operasional, maks 50 km/hari, family, sudah dikunjungi
// =========================================================================
export function passesConstraints( // Mendeklarasikan fungsi filter kelayakan passesConstraints
  poi: NodePOI, // Tempat yang sedang dinilai kelayakannya
  state: BFSState, // Status pencarian saat ini (waktu, lokasi, riwayat kunjungan)
  withFamily: boolean, // Penanda apakah user bepergian bersama keluarga
  distanceFromLastKm: number, // Jarak dari lokasi sebelumnya ke POI ini dalam kilometer
  dailyDistanceSoFar: number // Total jarak harian yang sudah ditempuh sejauh ini
): boolean {
  const hour = Math.floor(state.time / 60); // Mengonversi total menit di state.time menjadi format jam (hour) dengan pembulatan ke bawah
  if (hour < (poi.openHour  ?? 8))  return false; // Jika waktu tiba sebelum jam buka POI (asumsi default jam 8), tolak (false)
  if (hour > (poi.closeHour ?? 21)) return false; // Jika waktu tiba melebihi jam tutup POI (asumsi default jam 21), tolak (false)
  if (dailyDistanceSoFar + distanceFromLastKm > 50) return false; // Jika total jarak tempuh harian + jarak baru melebihi limit 50 km, tolak
  if (withFamily && !poi.familyFriendly) return false; // Jika user membawa keluarga tapi POI tidak family-friendly, tolak
  if (state.visited.has(poi.id)) return false; // Jika ID tempat ini sudah ada di daftar memori kunjungan, tolak untuk mencegah perulangan
  return true; // Jika lolos semua persyaratan di atas, nyatakan layak (true)
}

// =========================================================================
// MODUL 3C — BFS per hari
// BFS: ekspansi level per level (step = 1 aktivitas).
// Tidak ada scoring/cost — semua node yang valid di-expand rata.
// Dari semua state di level terakhir, pilih path terpanjang (maks aktivitas).
// Jika ada tie, pilih path dengan budget terpakai paling kecil.
// =========================================================================

interface BFSState { // Mendefinisikan antarmuka BFSState untuk menyimpan keadaan eksplorasi sementara
  location:   NodePOI; // Menyimpan obyek tempat terakhir yang dikunjungi
  time:       number; // Menyimpan total waktu dalam menit sejauh perjalanan ini
  visited:    Set<string>; // Menyimpan Set/himpunan ID dari tempat-tempat yang telah dikunjungi
  budgetUsed: number; // Menyimpan akumulasi pengeluaran biaya perjalanan
  path:       NodePOI[]; // Array yang berisi rekam jejak urutan rute obyek POI
}

export function bfsDay( // Deklarasi fungsi penyusun rute harian bfsDay
  startPOI: NodePOI, // Obyek tempat awal / start
  candidates: NodePOI[], // Array berisi semua opsi obyek tempat turisme
  dailyBudget: number, // Batas pengeluaran uang maksimal dalam sehari
  withFamily: boolean, // Preferensi apakah sedang membawa keluarga
  maxActivities: number // Batas kedalaman iterasi / berapa aktivitas maksimal per hari
): NodePOI[] {
  // Queue BFS: level 0 = state awal
  const queue: BFSState[] = [{ // Membuat antrian dasar (level 0) dengan memori State awal
    location:   startPOI, // Memasang posisi sekarang di tempat start
    time:       8 * 60, // Memutar waktu ke jam 8 pagi (8 dikali 60 menit)
    visited:    new Set([startPOI.id]), // Memasukkan ID startPOI ke daftar tempat yang sudah dikunjungi
    budgetUsed: 0, // Mereset uang terpakai menjadi 0
    path:       [], // Mengosongkan memori daftar rute perjalanan
  }];

  let bestPath: NodePOI[]  = []; // Menyiapkan array penampung untuk menyimpan rute (path) terbaik
  let dailyDistanceSoFar   = 0; // Menyiapkan meteran jarak tempuh harian (dimulai dari 0)

  // BFS level per level, tiap level = 1 langkah aktivitas
  let currentLevel = queue; // Menyalin daftar antrian level 0 ke variabel iterasi currentLevel

  for (let step = 0; step < maxActivities; step++) { // Melakukan iterasi langkah sebanyak target batas aktivitas (maxActivities)
    const nextLevel: BFSState[] = []; // Menyiapkan array memori kosong untuk menampung kondisi cabang yang baru di langkah berikutnya

    for (const state of currentLevel) { // Melakukan iterasi memeriksa semua kondisi State di antrean cabang saat ini
      for (const poi of candidates) { // Melakukan persilangan setiap State tersebut dengan seluruh POI yang ada di dalam database candidates
        const distKm        = haversineKm(state.location, poi); // Menghitung jarak haversineKm dari posisi state ke kandidat poi
        const travelMinutes = (distKm / 40) * 60; // Menaksir waktu tempuh (menit) mengacu pada kecepatan konstan 40 km/jam

        if (!passesConstraints(poi, state, withFamily, distKm, dailyDistanceSoFar)) continue; // Memfilter POI, jika fungsi false, abaikan opsi POI ini dan lanjut iterasi berikutnya

        const newBudget = state.budgetUsed + poi.cost; // Mensimulasikan pengeluaran jika masuk ke POI ini dengan menambahkan budget awal dan biaya masuk
        if (newBudget > dailyBudget) continue; // Jika ternyata simulasinya jebol (budget berlebih), abaikan opsi POI ini

        const newTime = state.time + travelMinutes + 90; // Mensimulasikan jadwal waktu baru: waktu sekarang + perjalanan di jalan + estimasi main 90 menit di lokasi

        nextLevel.push({ // Jika semua ujian lolos, dorong opsi baru ini ke antrean langkah depan (nextLevel)
          location:   poi, // Menetapkan tempat bari ini sebagai posisi terkini
          time:       newTime, // Memperbarui kalkulasi total menit yang baru
          visited:    new Set([...state.visited, poi.id]), // Memperbarui himpunan kunjungan lama ditambah ID kunjungan baru
          budgetUsed: newBudget, // Memperbarui sisa anggaran menggunakan budget yang terkalkulasi tadi
          path:       [...state.path, poi], // Mencatat rekam jejak array rute lama ditambah dengan rute POI yang baru lolos
        });
      }
    }

    if (nextLevel.length === 0) break; // Jika perulangan di atas nihil menghasilkan opsi rute tambahan di level ini, hentikan paksa perulangan langkah keseluruhan

    // Update dailyDistanceSoFar dari best state di level ini
    // (ambil node pertama sebagai representasi — BFS tidak membedakan cost)
    const repPrev = currentLevel[0].location; // Mengambil cuplikan sampel data lokasi dari level masa lalu sebagai referensi hitung jarak
    const repNext = nextLevel[0].location; // Mengambil cuplikan sampel data lokasi baru dari level masa depan
    dailyDistanceSoFar += haversineKm(repPrev, repNext); // Memperbarui perhitungan pengeluaran jarak (dailyDistanceSoFar) untuk diakumulasikan

    // Simpan path terbaik di level ini:
    // tie-breaking: budget terpakai paling kecil
    nextLevel.sort((a, b) => a.budgetUsed - b.budgetUsed); // Melakukan penyortiran isi array masa depan secara ascending untuk memprioritaskan budgetUsed terendah
    bestPath = nextLevel[0].path; // Mengabadikan nilai path dari indeks pertama hasil sorting ke dalam laci bestPath

    currentLevel = nextLevel; // Menyulap array memori level masa depan menjadi level sekarang untuk diproses dalam putaran langkah selanjutnya
  }

  return bestPath; // Mengembalikan output program berupa rute terbaik yang berhasil dirancang pada algoritma ini
}

// =========================================================================
// MODUL 4 — Cosine Similarity
// =========================================================================
export function cosineSimilarity(vecA: number[], vecB: number[]): number { // Mendeklarasikan fungsi kemiripan cosine (menerima array angka vecA dan vecB)
  let dot = 0, normA = 0, normB = 0; // Menginisialisasi nilai awal 0 untuk dot product, serta kuadrat panjang normA dan normB
  for (let i = 0; i < vecA.length; i++) { // Mengulang loop untuk sebanyak isi indeks array vektor A
    dot   += vecA[i] * vecB[i]; // Menjumlahkan hasil kali antar nilai indeks yang sama di vecA dan vecB
    normA += vecA[i] ** 2; // Mengakumulasikan pangkat dua setiap angka dalam vecA ke normA
    normB += vecB[i] ** 2; // Mengakumulasikan pangkat dua setiap angka dalam vecB ke normB
  }
  return normA === 0 || normB === 0 ? 0 : dot / (Math.sqrt(normA) * Math.sqrt(normB)); // Mengembalikan hasil bagi dari dot dan perkalian akar (guard agar nilai mutlak 0 tidak merusak komputasi pembagian)
}

// =========================================================================
// MODUL 2 — Weighted Scoring (untuk pilih hotel/kota tujuan)
// w1*nBudget + w2*nTag + w3*nDist
// =========================================================================
export function weightedScore( // Mendeklarasikan fungsi nilai probabilitas tertimbang/Weighted Scoring
  nBudget: number, // Menampung input probabilitas normalisasi harga
  nTag: number, // Menampung input probabilitas normalisasi tag kategori
  nDist: number, // Menampung input probabilitas normalisasi jarak
  w1 = 0.5, w2 = 0.3, w3 = 0.2 // Mengunci konstanta bobot untuk dihitung: 50% w1, 30% w2, 20% w3
): number {
  return w1 * nBudget + w2 * nTag + w3 * nDist; // Mengembalikan jumlah kalkulasi antara bobot dan probabilitas dari tiga sumber di atas menjadi satu bilangan nilai total akhir
}