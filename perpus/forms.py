# warga/forms.py
from django import forms
from .models import Anggota, Buku, Peminjaman

class AnggotaForm(forms.ModelForm):
    class Meta:
        model = Anggota
        fields = ["nama_lengkap", "alamat", "no_telepon"]

class BukuForm(forms.ModelForm):
    class Meta:
        model = Buku
        fields = ["judul", "penulis", "status"]

class PeminjamanForm(forms.ModelForm):
    class Meta:
        model = Peminjaman
        fields = ["anggota", "buku", "tanggal_kembali"]