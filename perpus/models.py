from django.db import models
from django import forms

# Create your models here.
class Anggota(models.Model):
    nama_lengkap = models.CharField(max_length=100, verbose_name="Nama Lengkap")
    alamat = models.TextField(blank=True, verbose_name="Alamat")
    no_telepon = models.CharField(max_length=20, blank=True, verbose_name="Nomor Telepon")
    tanggal_daftar = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama_lengkap} (ID: {self.id})"


class Buku(models.Model):
    STATUS_CHOICES = [
        ("TERSEDIA", "Tersedia"),
        ("DIPINJAM", "Dipinjam"),
    ]
    judul = models.CharField(max_length=200)
    penulis = models.CharField(max_length=120)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="TERSEDIA")
    tanggal_input = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.judul} - {self.penulis}"


class Peminjaman(models.Model):
    anggota = models.ForeignKey(Anggota, on_delete=models.CASCADE, related_name="peminjaman")
    buku = models.ForeignKey(Buku, on_delete=models.PROTECT, related_name="peminjaman")
    tanggal_pinjam = models.DateTimeField(auto_now_add=True)
    tanggal_kembali = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.anggota.nama_lengkap} meminjam {self.buku.judul}"