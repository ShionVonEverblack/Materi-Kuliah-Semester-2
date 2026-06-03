### 🖥️ Slide 5 – Arsitektur & Data Flow Pipeline

**Script Pengembangan:**
"Bapak/Ibu dan teman-teman sekalian, mari kita masuk ke 'dapur' dari sistem P.L.E.N.G.E.R. Pada slide 5 ini, kita bisa melihat arsitektur sistem yang kami rancang secara modular dan terbagi menjadi 3 layer utama agar mudah dikembangkan ke depannya. 

- **Layer pertama (Presentasi)**, kami menggunakan teknologi Next.js 14 dengan fitur *App Router* dan *Server-Side Rendering (SSR)*. Tujuannya? Agar antarmuka pengguna tidak hanya interaktif, tetapi juga sangat cepat saat diakses.
- **Layer kedua (Logika Bisnis)**, ini adalah otak dari sistem kami, yaitu AI Pipeline yang menampung 6 modul algoritma cerdas yang telah kita bahas sebelumnya.
- **Layer ketiga (Data)**, kami menggunakan PostgreSQL yang dipadukan dengan Prisma ORM untuk menjamin keamanan dan efisiensi manajemen basis data.

Lalu, bagaimana aliran datanya saat user menggunakan aplikasi ini? Prosesnya berjalan melalui pipeline 10 langkah yang sangat mulus. 

Begitu pengguna memasukkan data, sistem secara *real-time* (1) mengambil data hotel melalui API eksternal Booking.com. Kemudian, data tersebut (2) diindeks menggunakan *Hash Indexing* agar pencariannya instan. Selanjutnya, sistem (3) melakukan *Weighted Scoring* dan memfilter *budget*, lalu (4) memilih destinasi serta transportasi.

Tidak berhenti di situ, sistem juga (5) mengambil titik-titik Point of Interest (POI) secara *real-time* dari OpenTripMap. Setelah semua bahan terkumpul, barulah (6) *Beam Search* bekerja menyusun *itinerary* atau jadwal harian. Sebagai pelengkap, kami juga menerapkan (7) *Cosine Similarity* untuk memberikan rekomendasi alternatif jika pengguna ingin opsi lain. Terakhir, seluruh hasil komputasi (8) dikembalikan dalam bentuk JSON *response* lengkap ke pengguna. 

Semua pemanggilan API eksternal ini, baik Booking.com, OpenTripMap, maupun Skyscanner, berjalan secara dinamis demi memberikan rekomendasi yang akurat dan *up-to-date*."

***

### 📊 Slide 6 – Hasil Simulasi

**Script Pengembangan:**
"Tentu, arsitektur yang canggih harus bisa dibuktikan secara nyata. Pada Slide 6, kami menyajikan hasil simulasi untuk melihat bagaimana algoritma ini menyelesaikan masalah di dunia nyata. 

Mari kita bayangkan sebuah skenario: Ada seorang wisatawan dari Surabaya yang ingin berlibur ke Bali. Ia memiliki keterbatasan waktu, yaitu hanya **2 hari 1 malam**, dengan *budget* ketat sebesar **Rp 3.000.000**, serta memiliki preferensi yang spesifik: ia ingin mengunjungi **Pantai** dan menikmati wisata **Kuliner**.

Bagaimana sistem P.L.E.N.G.E.R menangani hal ini? Hasilnya sangat memuaskan!
1. **Pertama, dari segi personalisasi:** Algoritma *Beam Search* kami berhasil menyeleksi destinasi dengan tingkat *Match Preferensi* hingga **100%**. Artinya, rute yang dihasilkan benar-benar didominasi oleh pantai dan kuliner sesuai keinginan pengguna.
2. **Kedua, dari segi efisiensi biaya:** Algoritma *Uniform Cost Search (UCS)* berhasil mencari kombinasi transportasi dengan biaya paling minimum, menekan ongkos hingga ke angka **Rp 85.000** saja.
3. **Ketiga, dari segi kecepatan:** Meskipun melakukan banyak proses komputasi yang rumit dan penarikan data API, sistem kami mampu mengembalikan *response* hanya dalam waktu sekitar **50 milidetik**. 

Waktu 50 milidetik ini bahkan lebih cepat dari kedipan mata, memastikan pengguna mendapatkan pengalaman perencanaan liburan yang sangat responsif, cerdas, dan tentunya bebas stres."

***

**Tips Tambahan saat Presentasi:**
*   Pada bagian **Slide 5**, gunakan gestur tangan (seperti menunjuk ke atas-tengah-bawah) saat menjelaskan 3 Layer untuk membantu audiens memvisualisasikan arsitekturnya.
*   Pada bagian **Slide 6**, berikan penekanan suara (intonasi) pada angka-angka metrik keberhasilan seperti **"100%"**, **"Rp 85 ribu"**, dan **"50 milidetik"** karena ini adalah poin *selling value* utama dari proyek kalian.
