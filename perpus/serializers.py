# warga/serializers.py
from rest_framework import serializers
from .models import Anggota, Buku, Peminjaman

class AnggotaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Anggota
        fields = "__all__"

class BukuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Buku
        fields = "__all__"

class PeminjamanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Peminjaman
        fields = "__all__"
