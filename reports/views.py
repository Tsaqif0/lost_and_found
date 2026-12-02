from django.shortcuts import render, redirect, get_object_or_404
from .models import Barang

# Create your views here.


# View untuk menampilkan halaman utama
def home(request):
    # Mengambil jenis laporan dari query parameter
    jenis_laporan = request.GET.get("jenis_laporan")

    if jenis_laporan:
        # Mengambil data barang berdasarkan status
        barang = Barang.objects.filter(jenis_laporan=jenis_laporan)
    else:
        # Mengambil semua data barang
        barang = Barang.objects.all()

    # Mengirim data barang ke template
    context = {"barang": barang}

    # Render template dengan data
    return render(request, "reports/home.html", context)


# View untuk menambah laporan barang
def tambahlaporan(request):
    if request.method == "POST":
        # Kode untuk menambah barang

        # Mengambil nama barang
        nama = request.POST.get("nama")
        # Mengambil deskripsi barang
        deskripsi = request.POST.get("deskripsi")
        # Mengambil lokasi barang
        lokasi = request.POST.get("lokasi")
        # Mengambil jenis laporan barang
        jenis_laporan = request.POST.get("jenis_laporan")
        # Mengambil kategori barang
        kategori = request.POST.get("kategori")
        # Mengambil gambar barang
        gambar = request.FILES.get("gambar")

        # Membuat data barang baru lalu menyimpannya
        Barang.objects.create(
            nama=nama, 
            deskripsi=deskripsi,
            lokasi=lokasi, 
            jenis_laporan=jenis_laporan,
            kategori=kategori,
            gambar=gambar
        )

        # Mengarahkan ke halaman utama
        return redirect("home")
        pass

    # Render template
    return render(request, "reports/tambah_laporan.html")


# View untuk mengedit laporan
def editlaporan(request, id):
    barang = get_object_or_404(Barang, id=id)

    if request.method == "POST":
        # Kode untuk mengedit barang

        # Mengambil nama barang
        nama = request.POST.get("nama")
        # Mengambil deskripsi barang
        deskripsi = request.POST.get("deskripsi")
        # Mengambil lokasi barang
        lokasi = request.POST.get("lokasi")
        # Mengambil jenis laporan barang
        jenis_laporan = request.POST.get("jenis_laporan")
        # Mengambil kategori barang
        kategori = request.POST.get("kategori")
        # Mengambil gambar barang
        gambar = request.FILES.get("gambar")

        # Memperbarui data barang
        barang.nama = nama
        barang.deskripsi = deskripsi
        barang.lokasi = lokasi
        barang.jenis_laporan = jenis_laporan
        barang.kategori = kategori

        # Jika user memakai gambar baru ganti gambar lama, jika tidak maka tetap pakai gambar lama
        if gambar:
            barang.gambar = gambar
            
        barang.save()

        # Mengarahkan ke halaman utama
        return redirect("home")
        pass

    # Render template
    return render(
        request,
        "reports/edit_laporan.html",
        # Menampilkan data barang lama
        {"barang": barang},
    )
