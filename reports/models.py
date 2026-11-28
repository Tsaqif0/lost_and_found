from django.db import models


# Create your models here.
class Barang(models.Model):
    # Nama dengan panjang string  maksimal 100 karakter
    nama = models.CharField(max_length=100)

    # Deskripsi dengan text string
    deskripsi = models.TextField()

    # Lokasi dengan panjang string maksimal 200 karakter
    lokasi = models.CharField(max_length=200)

    # Status dengan pilihan "hilang" atau "ditemukan"
    STATUS_CHOICES = [{"hilang", "Hilang"}, {"ditemukan", "Ditemukan"}]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    # Tanggal laporan dengan mengambil waktu sekarang secara otomatis
    tanggal_laporan = models.DateTimeField(auto_now_add=True)
