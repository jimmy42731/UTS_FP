from django.contrib import admin
from .models import Anggota, Buku, Peminjaman

# Register your models here.
admin.register(Anggota)
class AnggotaAdmin(admin.ModelAdmin):
    list_display = ("id", "nama_lengkap", "no_telepon", "tanggal_daftar")
    search_fields = ("nama_lengkap",)

admin.register(Buku)
class BukuAdmin(admin.ModelAdmin):
    list_display = ("id", "judul", "penulis", "status", "tanggal_input")
    list_filter = ("status", "penulis")
    search_fields = ("judul", "penulis")

admin.register(Peminjaman)
class PeminjamanAdmin(admin.ModelAdmin):
    list_display = ("id", "anggota", "buku", "tanggal_pinjam", "tanggal_kembali")
    list_filter = ("tanggal_kembali",)
