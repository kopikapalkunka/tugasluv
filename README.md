# 📷 Program Kamera Sederhana untuk Pemula
Untuk YTH Annas Tasya Esti Aryus Jannah
Program Python sederhana untuk belajar menggunakan kamera dengan fitur lengkap!

## 🎯 Fitur Program

✅ **Membuka dan menutup kamera** - Kontrol penuh atas kamera  
✅ **Mengganti kamera** - Bisa pakai kamera 0 atau kamera 1  
✅ **Menangkap gambar** - Tekan 'C' untuk memotret  
✅ **Petunjuk di layar** - Instruksi tombol selalu terlihat  
✅ **Penyimpanan otomatis** - Gambar tersimpan dengan nama berdasarkan waktu  
✅ **Tampilan waktu** - Waktu capture ditampilkan di layar  

## 🚀 Cara Menjalankan Program

### Langkah 1: Install Python
Pastikan Python sudah terinstall di komputer Anda:
- Download dari: https://python.org
- Versi yang disarankan: Python 3.7 atau lebih baru

### Langkah 2: Install Library yang Dibutuhkan
Buka Command Prompt atau Terminal, lalu ketik:

```bash
pip install -r requirements.txt
```

Atau install manual:
```bash
pip install opencv-python
```

### Langkah 3: Jalankan Program
Ada beberapa cara menjalankan program:

#### Cara 1: Dari Command Prompt/Terminal
```bash
python camera_app.py
```

#### Cara 2: Dari VS Code
1. Buka VS Code
2. Buka folder yang berisi file `camera_app.py`
3. Tekan `F5` atau klik tombol "Run" di VS Code
4. Pilih "Python File" saat diminta

#### Cara 3: Double-click file
- Klik dua kali pada file `camera_app.py`
- Program akan langsung berjalan

## 🎮 Cara Menggunakan Program

Setelah program berjalan, Anda akan melihat jendela kamera dengan petunjuk di layar:

### Tombol-tombol yang Bisa Digunakan:

| Tombol | Fungsi | Penjelasan |
|--------|--------|------------|
| **O** | Buka Kamera | Membuka kamera untuk mulai melihat |
| **C** | Capture | Mengambil foto dan menyimpannya |
| **S** | Switch Camera | Mengganti ke kamera lain (jika ada) |
| **Q** | Quit | Keluar dari program |

### Langkah-langkah Penggunaan:

1. **Tekan 'O'** untuk membuka kamera
2. **Tekan 'C'** untuk mengambil foto
3. **Tekan 'S'** untuk mencoba kamera lain (jika ada)
4. **Tekan 'Q'** untuk keluar dari program

## 📁 File yang Dibuat

Program akan membuat folder `captured_images` untuk menyimpan foto-foto Anda. Nama file akan seperti:
- `capture_20241201_143022.jpg` (tanggal_waktu.jpg)

## 🔧 Troubleshooting (Mengatasi Masalah)

### Masalah: "ModuleNotFoundError: No module named 'cv2'"
**Solusi:** Install OpenCV dengan perintah:
```bash
pip install opencv-python
```

### Masalah: Kamera tidak terbuka
**Solusi:** 
- Pastikan kamera tidak digunakan program lain
- Coba restart program
- Coba tekan 'S' untuk ganti kamera

### Masalah: Program tidak merespons tombol
**Solusi:**
- Pastikan jendela kamera aktif (klik pada jendela)
- Tekan tombol dengan jelas
- Pastikan tidak ada program lain yang menggunakan keyboard

### Masalah: Gambar tidak tersimpan
**Solusi:**
- Pastikan folder `captured_images` bisa dibuat
- Cek apakah ada ruang kosong di harddisk
- Jalankan program sebagai administrator jika perlu

## 📚 Belajar Lebih Lanjut

Program ini mengajarkan konsep-konsep penting:
- **Object-Oriented Programming** - Menggunakan class dan method
- **Event Handling** - Menangani input keyboard
- **File Management** - Menyimpan dan mengelola file
- **Computer Vision** - Bekerja dengan kamera dan gambar

## 🎓 Untuk Pemula

Jika Anda benar-benar pemula, ikuti langkah-langkah ini:

1. **Baca kode dengan teliti** - Setiap baris ada komentar penjelasan
2. **Jalankan program** - Lihat bagaimana program bekerja
3. **Ubah sedikit-sedikit** - Coba ubah warna teks atau ukuran font
4. **Eksperimen** - Tambahkan fitur baru seperti filter warna

## 📞 Butuh Bantuan?

Jika ada masalah atau pertanyaan:
1. Baca bagian Troubleshooting di atas
2. Pastikan semua library sudah terinstall
3. Coba restart komputer jika masalah terus berlanjut

---

**Selamat belajar programming! 🎉**
