# Praktikum Teori Graf

Program visualisasi untuk menyelesaikan dua permasalahan teori graf menggunakan PyQt6.

## Permasalahan

### 1. The Knight's Tour Problem
Menyelesaikan perjalanan kuda pada papan catur 8x8 dengan fitur:
- Klik pada papan untuk memilih starting position (notasi catur: a1-h8)
- Pilihan Open Tour atau Closed Tour
- Highlight merah untuk kotak yang tidak bisa Closed Tour
- Animasi perjalanan kuda dengan path visualization
- Kontrol kecepatan animasi real-time

**Algoritma: Warnsdorff's Heuristic + Backtracking**

Menggunakan pendekatan greedy dengan heuristik Warnsdorff yang memilih langkah berikutnya berdasarkan jumlah kemungkinan langkah dari posisi tersebut:
1. Dari posisi saat ini, hitung semua kemungkinan posisi kuda (8 arah)
2. Untuk setiap posisi valid, hitung jumlah langkah lanjutan yang tersedia
3. Pilih posisi dengan jumlah langkah lanjutan paling sedikit (accessibility)
4. Jika menemui jalan buntu, gunakan backtracking untuk mencoba jalur lain
5. Untuk Closed Tour: validasi apakah posisi akhir dapat kembali ke posisi awal

Kompleksitas waktu: O(8^n) worst case, namun dengan heuristik menjadi jauh lebih efisien dalam praktik.

### 2. Largest Monotonically Increasing Subsequence (LIS)
Mencari subsequence terpanjang yang monoton meningkat:
- Sequence: [4, 1, 13, 7, 0, 2, 8, 11, 3]
- Visualisasi decision tree dengan format ASCII
- Algoritma Dynamic Programming
- Tampilan hasil LIS

**Algoritma: Dynamic Programming**

Menggunakan pendekatan bottom-up untuk menemukan LIS:
1. Inisialisasi array `dp[i]` yang menyimpan panjang LIS yang berakhir di index i
2. Inisialisasi array `parent[i]` untuk melacak elemen sebelumnya dalam LIS
3. Untuk setiap elemen i, bandingkan dengan semua elemen j < i:
   - Jika `sequence[j] < sequence[i]` dan `dp[j] + 1 > dp[i]`:
     - Update `dp[i] = dp[j] + 1`
     - Update `parent[i] = j`
4. Temukan index dengan nilai `dp` maksimal
5. Rekonstruksi LIS dengan backtrack menggunakan array `parent`

Kompleksitas waktu: O(n²), kompleksitas ruang: O(n)

## Requirements
- Python 3.9+
- PyQt6

## Installation & Running

### Linux

```bash
# 1. Masuk ke direktori project
cd praktikum-teori-graf

# 2. Buat virtual environment
python3 -m venv venv

# 3. Aktifkan virtual environment
source venv/bin/activate

# 4. Install dependencies
pip install PyQt6

# 5. Jalankan program
python main.py

# 6. Keluar dari venv (setelah selesai)
deactivate
```

### Windows

```cmd
# 1. Masuk ke direktori project
cd praktikum-teori-graf

# 2. Buat virtual environment
python -m venv venv

# 3. Aktifkan virtual environment
venv\Scripts\activate

# 4. Install dependencies
pip install PyQt6

# 5. Jalankan program
python main.py

# 6. Keluar dari venv (setelah selesai)
deactivate
```

## Quick Start

Jika virtual environment sudah dibuat:

**Linux/Mac:**
```bash
source venv/bin/activate && python main.py
```

**Windows:**
```cmd
venv\Scripts\activate && python main.py
```

## Fitur

- UI modern dengan animasi smooth
- Kecepatan animasi dapat diatur saat program berjalan
- Interactive board untuk Knight's Tour
- ASCII tree visualization untuk LIS (ringan dan mudah dibaca)
- Tombol back ke menu utama pada setiap window

## Struktur Project

```
praktikum-teori-graf/
├── main.py              # Menu utama
├── knights_tour.py      # Knight's Tour Problem
├── lis_problem.py       # LIS Problem
├── README.md            # Dokumentasi
├── .gitignore          # Git ignore file
└── venv/               # Virtual environment (dibuat saat install)
```
