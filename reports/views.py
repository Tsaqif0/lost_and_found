from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def home(request):
    context = {
        "nama_website": "Lost and Found",
        "nama_kampus": "Kampus Saya",
        "barang": [
            {"nama": "Dompet", "status": "Hilang"},
            {"nama": "Laptop", "status": "Ditemukan"},
            {"nama": "Handphone", "status": "Hilang"},
        ],
    }

    return render(request, "reports/home.html", context)
