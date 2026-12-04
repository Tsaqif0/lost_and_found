from django.contrib import admin
from .models import Barang

# Register your models here.
admin.site.register(Barang)

# Menggunakan template dashboard statistikgit branch
admin.site.index_template = "reports/admin_dashboard.html"
