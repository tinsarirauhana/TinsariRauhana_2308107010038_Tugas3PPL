# NovaTech Store — Website Katalog Produk Django

## Informasi Mahasiswa
- **Nama**: Tinsari Rauhana
- **NIM**: 2308107010038
- **Mata Kuliah**: Backend & API Development
- **Tugas**: Praktikum Week 8 — Hello Django

---

## Deskripsi

Website katalog produk sederhana berbasis Django dengan tampilan dark theme dan campuran pink. Website ini menampilkan daftar produk beserta halaman detail masing-masing produk, halaman utama, dan halaman kontak.

---

## Halaman yang Tersedia

- `/` — Homepage: halaman selamat datang beserta 3 produk unggulan.
- `/produk/` — Daftar Produk: menampilkan seluruh 5 produk dengan informasi lengkap.
- `/produk/<id>/` — Detail Produk: menampilkan detail satu produk berdasarkan ID (1–5).
- `/kontak/` — Kontak: informasi kontak dan jam operasional.

---

### Fitur
- Routing dengan Django URL patterns
- Template HTML dengan inheritance (`base.html`)
- Data produk hardcoded (tanpa database)
- Desain: dark theme + glassmorphism + warna pink

---

## Cara Menjalankan

### 1. Install Python & pip
Pastikan Python 3.10+ sudah terinstall:
```bash
python3 --version
```

### 2. Install Django
```bash
pip install django
```

### 3. Jalankan Server
```bash
cd katalog_produk
python3 manage.py runserver
```

### 4. Buka Browser
Akses di: **http://127.0.0.1:8000/**

---

## Struktur Proyek
```
katalog_produk/
├── manage.py
├── README.md
├── katalog_produk/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── katalog/
    ├── views.py       ← logika & data produk
    ├── urls.py        ← routing URL
    └── templates/
        └── katalog/
            ├── base.html          ← template induk
            ├── homepage.html      ← halaman /
            ├── daftar_produk.html ← halaman /produk/
            ├── detail_produk.html ← halaman /produk/<id>/
            └── kontak.html        ← halaman /kontak/
```
