"""
URL configuration for utsfp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from .views import (
    AnggotaListView, AnggotaDetailView, AnggotaCreateView, AnggotaUpdateView, AnggotaDeleteView,
    BukuListView, BukuDetailView, BukuCreateView, BukuUpdateView, BukuDeleteView,
    PeminjamanListView, PeminjamanDetailView, PeminjamanCreateView, PeminjamanUpdateView, PeminjamanDeleteView
)
from django.urls import path
from .views import index


urlpatterns = [
    path("", index, name="index"),   # root URL langsung ke index.html
    path("index/", index, name="index"),  
    
    # Anggota
    path("anggota/", AnggotaListView.as_view(), name="anggota-list"),
    path("anggota/<int:pk>/", AnggotaDetailView.as_view(), name="anggota-detail"),
    path("anggota/tambah/", AnggotaCreateView.as_view(), name="anggota-tambah"),
    path("anggota/<int:pk>/edit/", AnggotaUpdateView.as_view(), name="anggota-edit"),
    path("anggota/<int:pk>/hapus/", AnggotaDeleteView.as_view(), name="anggota-hapus"),

    # Buku
    path("buku/", BukuListView.as_view(), name="buku-list"),
    path("buku/<int:pk>/", BukuDetailView.as_view(), name="buku-detail"),
    path("buku/tambah/", BukuCreateView.as_view(), name="buku-tambah"),
    path("buku/<int:pk>/edit/", BukuUpdateView.as_view(), name="buku-edit"),
    path("buku/<int:pk>/hapus/", BukuDeleteView.as_view(), name="buku-hapus"),

    # Peminjaman
    path("peminjaman/", PeminjamanListView.as_view(), name="peminjaman-list"),
    path("peminjaman/<int:pk>/", PeminjamanDetailView.as_view(), name="peminjaman-detail"),
    path("peminjaman/tambah/", PeminjamanCreateView.as_view(), name="peminjaman-tambah"),
    path("peminjaman/<int:pk>/edit/", PeminjamanUpdateView.as_view(), name="peminjaman-edit"),
    path("peminjaman/<int:pk>/hapus/", PeminjamanDeleteView.as_view(), name="peminjaman-hapus"),
]