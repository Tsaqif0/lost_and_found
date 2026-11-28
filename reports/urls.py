from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    # URL untuk menambah laporan barang
    path("tambah/", views.tambahlaporan, name="tambah_laporan"),
    # URL untuk mengedit laporan barang
    path("edit/<int:id>/", views.editlaporan, name="edit_laporan"),
]
