from django.contrib import admin
from django.utils.html import format_html

from .models import Barang
from .admin_filters import DuplikatFilter, tandai_duplikat


@admin.register(Barang)
class BarangAdmin(admin.ModelAdmin):

    # Kolom yang ditampilkan pada daftar laporan
    list_display = (
        "id",
        "nama",
        "jenis_laporan",
        "kategori",
        "lokasi",
        "tanggal_laporan",
        "status_duplikat",
    )

    # Kolom yang dapat ditekan untuk membuka detail
    list_display_links = ("id", "nama")

    # Pencarian laporan berdasarkan kata kunci
    search_fields = (
        "nama",
        "deskripsi",
        "lokasi",
    )

    # Filter laporan
    list_filter = (
        "jenis_laporan",
        "kategori",
        "tanggal_laporan",
        DuplikatFilter,
    )

    # Mengurutkan laporan terbaru
    ordering = ("-tanggal_laporan", "-id")

    # Jumlah laporan dalam satu halaman
    list_per_page = 20

    # Field yang tidak dapat diubah secara manual
    readonly_fields = (
        "id",
        "tanggal_laporan",
        "preview_gambar",
    )

    # Susunan informasi pada halaman detail
    fields = (
        "id",
        "nama",
        "jenis_laporan",
        "kategori",
        "lokasi",
        "deskripsi",
        "gambar",
        "preview_gambar",
        "tanggal_laporan",
    )

    # Menambahkan informasi duplikat ke queryset
    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return tandai_duplikat(queryset)

    # Menampilkan indikator duplikat
    @admin.display(
        description="Kandidat duplikat",
        boolean=True,
    )
    def status_duplikat(self, obj):
        return obj.kandidat_duplikat

    # Menampilkan foto barang pada halaman detail
    @admin.display(description="Preview gambar")
    def preview_gambar(self, obj):

        if obj and obj.gambar:
            return format_html(
                '<img src="{}" style="max-width:300px; '
                'max-height:250px; border-radius:8px;" '
                'alt="Foto barang">',
                obj.gambar.url,
            )

        return "Tidak ada gambar"


# Mempertahankan dashboard dari fitur admin pertama
admin.site.index_template = "reports/admin_dashboard.html"
