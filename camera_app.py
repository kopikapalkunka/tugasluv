#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Program Kamera Sederhana untuk Pemula
=====================================

Program ini mengajarkan cara menggunakan kamera dengan Python.
Cocok untuk pemula yang baru belajar programming!

Fitur:
- Membuka dan menutup kamera
- Mengganti kamera (jika ada lebih dari satu)
- Menangkap gambar dengan tombol 'c'
- Menampilkan petunjuk di layar
- Menyimpan gambar dengan nama berdasarkan waktu
"""

import cv2  # Library untuk bekerja dengan kamera dan gambar
import datetime  # Library untuk mendapatkan waktu saat ini
import os  # Library untuk bekerja dengan file dan folder

class CameraApp:
    """
    Kelas untuk mengelola aplikasi kamera.
    Bayangkan kelas ini seperti sebuah kotak yang berisi semua alat untuk kamera.
    """
    
    def __init__(self):
        """
        Fungsi yang dijalankan pertama kali saat program dimulai.
        Ini seperti menyiapkan semua alat sebelum mulai bekerja.
        """
        self.camera_index = 0  # Nomor kamera yang sedang digunakan (0 = kamera pertama)
        self.cap = None  # Variabel untuk menyimpan kamera
        self.is_camera_open = False  # Apakah kamera sedang terbuka atau tidak
        
        # Membuat folder untuk menyimpan gambar jika belum ada
        self.save_folder = "captured_images"
        if not os.path.exists(self.save_folder):
            os.makedirs(self.save_folder)
            print(f"📁 Folder '{self.save_folder}' telah dibuat untuk menyimpan gambar!")
    
    def open_camera(self):
        """
        Fungsi untuk membuka kamera.
        Seperti membuka mata untuk melihat dunia!
        """
        try:
            # Mencoba membuka kamera dengan nomor yang tersimpan
            self.cap = cv2.VideoCapture(self.camera_index)
            
            # Mengecek apakah kamera berhasil dibuka
            if self.cap.isOpened():
                self.is_camera_open = True
                print(f"📷 Kamera {self.camera_index} berhasil dibuka!")
                return True
            else:
                print(f"❌ Gagal membuka kamera {self.camera_index}")
                return False
                
        except Exception as e:
            print(f"❌ Error saat membuka kamera: {e}")
            return False
    
    def close_camera(self):
        """
        Fungsi untuk menutup kamera.
        Seperti menutup mata setelah selesai melihat.
        """
        if self.cap is not None:
            self.cap.release()  # Melepaskan kamera
            cv2.destroyAllWindows()  # Menutup semua jendela
            self.is_camera_open = False
            print("📷 Kamera telah ditutup!")
    
    def switch_camera(self):
        """
        Fungsi untuk mengganti kamera.
        Seperti beralih dari mata kiri ke mata kanan!
        """
        # Menutup kamera yang sedang aktif
        self.close_camera()
        
        # Mencoba kamera berikutnya
        self.camera_index = 1 - self.camera_index  # Berganti antara 0 dan 1
        
        print(f"🔄 Mencoba kamera {self.camera_index}...")
        
        # Membuka kamera baru
        if self.open_camera():
            print(f"✅ Berhasil beralih ke kamera {self.camera_index}")
        else:
            # Jika gagal, kembali ke kamera sebelumnya
            self.camera_index = 1 - self.camera_index
            print(f"⚠️ Kembali ke kamera {self.camera_index}")
            self.open_camera()
    
    def capture_image(self):
        """
        Fungsi untuk menangkap gambar.
        Seperti memotret dengan kamera!
        """
        if not self.is_camera_open:
            print("❌ Kamera belum dibuka! Tekan 'O' untuk membuka kamera.")
            return
        
        # Mengambil gambar dari kamera
        ret, frame = self.cap.read()
        
        if ret:  # Jika berhasil mengambil gambar
            # Mendapatkan waktu saat ini untuk nama file
            now = datetime.datetime.now()
            timestamp = now.strftime("%Y%m%d_%H%M%S")  # Format: 20241201_143022
            filename = f"capture_{timestamp}.jpg"
            filepath = os.path.join(self.save_folder, filename)
            
            # Menyimpan gambar
            cv2.imwrite(filepath, frame)
            print(f"📸 Gambar tersimpan: {filepath}")
            
            # Menampilkan gambar di jendela baru
            cv2.imshow("Gambar yang Di-capture", frame)
            
            return True
        else:
            print("❌ Gagal menangkap gambar!")
            return False
    
    def add_text_overlay(self, frame):
        """
        Fungsi untuk menambahkan teks di atas gambar kamera.
        Seperti menulis di atas foto!
        """
        # Menambahkan teks "Camera is running"
        cv2.putText(frame, "Camera is running", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Menambahkan waktu saat ini
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, current_time, (10, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Menambahkan petunjuk tombol
        instructions = [
            "O - Buka kamera",
            "C - Capture gambar", 
            "S - Ganti kamera",
            "Q - Keluar"
        ]
        
        y_position = 90
        for instruction in instructions:
            cv2.putText(frame, instruction, (10, y_position), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
            y_position += 20
        
        return frame
    
    def run(self):
        """
        Fungsi utama yang menjalankan program.
        Ini adalah jantung dari program kita!
        """
        print("🎬 Program Kamera Sederhana dimulai!")
        print("📋 Petunjuk:")
        print("   O - Buka kamera")
        print("   C - Capture gambar")
        print("   S - Ganti kamera")
        print("   Q - Keluar program")
        print("=" * 50)
        
        while True:  # Loop utama - program akan terus berjalan sampai kita tekan 'Q'
            # Membaca input dari keyboard
            key = cv2.waitKey(1) & 0xFF
            
            # Mengecek tombol apa yang ditekan
            if key == ord('q') or key == ord('Q'):
                print("👋 Program dihentikan!")
                break
            elif key == ord('o') or key == ord('O'):
                self.open_camera()
            elif key == ord('c') or key == ord('C'):
                self.capture_image()
            elif key == ord('s') or key == ord('S'):
                self.switch_camera()
            
            # Jika kamera terbuka, tampilkan gambar
            if self.is_camera_open:
                ret, frame = self.cap.read()  # Membaca gambar dari kamera
                
                if ret:  # Jika berhasil membaca gambar
                    # Menambahkan teks di atas gambar
                    frame_with_text = self.add_text_overlay(frame)
                    
                    # Menampilkan gambar di jendela
                    cv2.imshow("Kamera", frame_with_text)
                else:
                    print("❌ Tidak bisa membaca dari kamera!")
                    self.close_camera()
        
        # Membersihkan sebelum program selesai
        self.close_camera()

def main():
    """
    Fungsi utama yang dipanggil saat program dijalankan.
    Ini adalah pintu masuk program kita!
    """
    print("🚀 Selamat datang di Program Kamera Sederhana!")
    print("Program ini akan mengajarkan Anda cara menggunakan kamera dengan Python.")
    print()
    
    # Membuat objek aplikasi kamera
    app = CameraApp()
    
    # Menjalankan aplikasi
    app.run()

# Ini adalah bagian penting! 
# Program hanya akan berjalan jika file ini dijalankan langsung
# (bukan diimport dari file lain)
if __name__ == "__main__":
    main()
