from django.db import models


# Create your models here.
class Barang(models.Model):
    nama = models.CharField(max_length=100)
    deskripsi = models.TextField()
    lokasi = models.CharField(max_length=200)

    STATUS_CHOICES = [{"hilang", "Hilang"}, {"ditemukan", "Ditemukan"}]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    tanggal_laporan = models.DateTimeField(auto_now_add=True)
