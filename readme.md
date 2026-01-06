Oke, aku bantu rapihin ya 👍
Dari kalimatmu **“haous ## sama gambar ikonnya”**, aku tangkap maksudnya:
👉 **ingin README-nya ditambahkan gambar ikon aplikasi**, dan sekalian **lebih rapi / siap dipakai**.

Berikut versi **README yang sudah ditambahkan ikon gambar** dan tetap simpel.

---

# OCR Text Extractor

![App Icon](icon.png)

Aplikasi desktop sederhana untuk mengekstrak teks dari gambar menggunakan **Tesseract OCR**.

---

##  Instalasi

### 1. Install Tesseract OCR

Download dari:
 [https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)

Pastikan setelah install, Tesseract bisa diakses dari sistem.

---

### 2. Install Library Python

Jalankan perintah berikut di terminal (disarankan sudah aktif `venv`):

```bash
pip install pytesseract pillow opencv-python
```

---

### 3. Atur Path Tesseract

Edit file **`ocr_app.py`** (baris path Tesseract):

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

> Sesuaikan dengan lokasi instalasi Tesseract di laptop kamu.

---

##  Cara Menggunakan Aplikasi

1. Jalankan aplikasi:

```bash
python ocr_app.py
```

2. Klik **Buka Citra** → pilih file gambar
3. Klik **Proses OCR**
4. Teks hasil OCR akan muncul di panel sebelah kanan

---

##  Format Gambar yang Didukung

* JPG
* PNG
* BMP

---

##  Fitur Aplikasi

* Preview gambar
* Ekstraksi teks otomatis
* Antarmuka sederhana dan ringan
* Cocok untuk tugas OCR dasar

---

##  Icon Aplikasi

* Simpan ikon dengan nama: **`icon.png`**
* Letakkan di folder yang sama dengan `ocr_app.py`
* Digunakan untuk dokumentasi dan (opsional) icon window aplikasi



**Catatan:**
Pastikan Tesseract OCR sudah terinstall dan path-nya benar sebelum menjalankan aplikasi.

---

Kalau kamu mau:

* aku bikinin **ikon PNG-nya**
* atau mau README versi **laporan kampus / jurnal**
* atau mau **judul + deskripsi buat presentasi**

tinggal bilang aja 