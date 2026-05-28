# 🌽 Panduan Deploy — Gudang Jagung
## GitHub Pages + Supabase

---

## BAGIAN 1 — SETUP SUPABASE (Database)

### Langkah 1: Buat Akun Supabase
1. Buka https://supabase.com
2. Klik **"Start your project"** → Sign up dengan GitHub/Google
3. Klik **"New Project"**
4. Isi:
   - **Name**: `gudang-jagung`
   - **Database Password**: buat password yang kuat (simpan baik-baik)
   - **Region**: pilih `Southeast Asia (Singapore)`
5. Klik **"Create new project"** → tunggu ~2 menit

---

### Langkah 2: Buat Tabel Database
1. Di dashboard Supabase, klik menu **"SQL Editor"** (ikon terminal di sidebar kiri)
2. Klik **"New query"**
3. Copy-paste SQL berikut, lalu klik **"Run"**:

```sql
-- Tabel Penerimaan
CREATE TABLE penerimaan (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  slot TEXT NOT NULL,
  nopol TEXT NOT NULL,
  sopir TEXT NOT NULL,
  supplier TEXT NOT NULL,
  ka_list JSONB DEFAULT '[]',
  total_karung INTEGER DEFAULT 0,
  tanggal TIMESTAMPTZ DEFAULT NOW(),
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Tabel Pengiriman
CREATE TABLE pengiriman (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  metode TEXT NOT NULL,
  nopol TEXT NOT NULL,
  sopir TEXT NOT NULL,
  ekspedisi TEXT NOT NULL,
  hp TEXT NOT NULL,
  total_karung INTEGER DEFAULT 0,
  detail JSONB DEFAULT '{}',
  tanggal TIMESTAMPTZ DEFAULT NOW(),
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Izinkan akses publik (tanpa login)
ALTER TABLE penerimaan ENABLE ROW LEVEL SECURITY;
ALTER TABLE pengiriman ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Public read penerimaan" ON penerimaan FOR SELECT USING (true);
CREATE POLICY "Public insert penerimaan" ON penerimaan FOR INSERT WITH CHECK (true);

CREATE POLICY "Public read pengiriman" ON pengiriman FOR SELECT USING (true);
CREATE POLICY "Public insert pengiriman" ON pengiriman FOR INSERT WITH CHECK (true);
```

---

### Langkah 3: Ambil API Keys
1. Di sidebar kiri, klik **"Project Settings"** (ikon gear)
2. Klik tab **"API"**
3. Catat dua hal:
   - **Project URL**: `https://xxxxxx.supabase.co`
   - **anon public key**: `eyJhbGc...` (kunci panjang)

---

## BAGIAN 2 — SETUP GITHUB PAGES

### Langkah 1: Buat Repository
1. Buka https://github.com → Login
2. Klik **"New repository"** (tombol + di pojok kanan atas)
3. Isi:
   - **Repository name**: `gudang-jagung`
   - Pilih **Public**
4. Klik **"Create repository"**

### Langkah 2: Upload File
1. Di halaman repository, klik **"uploading an existing file"**
2. Drag & drop file `index.html`
3. Klik **"Commit changes"**

### Langkah 3: Aktifkan GitHub Pages
1. Di repository, klik tab **"Settings"**
2. Di sidebar kiri, klik **"Pages"**
3. Di bagian **"Source"**, pilih:
   - Branch: `main`
   - Folder: `/ (root)`
4. Klik **"Save"**
5. Tunggu ~1 menit, lalu URL aplikasi Anda akan muncul:
   `https://username-github-anda.github.io/gudang-jagung/`

---

## BAGIAN 3 — SAMBUNGKAN SUPABASE KE APLIKASI

### Edit file index.html
Cari bagian ini di `index.html` (sekitar baris 10 dari bawah file):

```javascript
// ============================================================
// SUPABASE CONFIG — ISI DI SINI
// ============================================================
const SUPABASE_URL = 'GANTI_DENGAN_PROJECT_URL_ANDA';
const SUPABASE_KEY = 'GANTI_DENGAN_ANON_KEY_ANDA';
```

Ganti dengan URL dan key yang Anda catat di Langkah 3 Supabase tadi.

### Update file di GitHub
1. Di repository GitHub, klik file `index.html`
2. Klik ikon pensil (Edit)
3. Cari dan ubah `SUPABASE_URL` dan `SUPABASE_KEY`
4. Klik **"Commit changes"**
5. Tunggu ~1 menit, lalu refresh URL GitHub Pages Anda

---

## BAGIAN 4 — TEST APLIKASI

1. Buka URL GitHub Pages Anda di HP
2. Coba isi form Penerimaan dan klik Simpan
3. Buka Supabase → **Table Editor** → tabel `penerimaan`
4. Data seharusnya sudah masuk ✅

---

## TIPS TAMBAHAN

### Tambah ke Home Screen HP (PWA-like)
- **Android (Chrome)**: Buka URL → ketuk menu ⋮ → "Add to Home screen"
- **iPhone (Safari)**: Buka URL → ketuk icon Share → "Add to Home Screen"

### Lihat Data di Supabase
- Buka **Table Editor** di Supabase untuk lihat semua data
- Bisa filter, sort, dan export langsung dari sana

### Backup Data
- Di Supabase → **Table Editor** → pilih tabel → klik **"Export"** untuk download CSV

---

## TROUBLESHOOTING

| Masalah | Solusi |
|---------|--------|
| Data tidak tersimpan | Cek SUPABASE_URL dan SUPABASE_KEY sudah benar |
| History kosong | Pastikan RLS policy sudah dibuat (ulangi Langkah 2) |
| Halaman tidak terbuka | Pastikan GitHub Pages sudah aktif, tunggu beberapa menit |
| Export PDF tidak muncul | Pastikan browser tidak memblokir popup |
