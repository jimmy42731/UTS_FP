# warga/views.py
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Anggota, Buku, Peminjaman
from .forms import AnggotaForm, BukuForm, PeminjamanForm
from rest_framework import viewsets
from .serializers import AnggotaSerializer, BukuSerializer, PeminjamanSerializer

def index(request):
    # ini akan merender file templates/perpus/index.html
    return render(request, "perpus/index.html")

# --- Anggota ---
class AnggotaListView(ListView):
    model = Anggota
    template_name = "perpus/anggota_list.html"

class AnggotaDetailView(DetailView):
    model = Anggota
    template_name = "perpus/anggota_detail.html"

class AnggotaCreateView(CreateView):
    model = Anggota
    form_class = AnggotaForm
    template_name = "perpus/anggota_form.html"
    success_url = reverse_lazy("anggota-list")

class AnggotaUpdateView(UpdateView):
    model = Anggota
    form_class = AnggotaForm
    template_name = "perpus/anggota_form.html"
    success_url = reverse_lazy("anggota-list")

class AnggotaDeleteView(DeleteView):
    model = Anggota
    template_name = "perpus/anggota_confirm_delete.html"
    success_url = reverse_lazy("anggota-list")


# --- Buku ---
class BukuListView(ListView):
    model = Buku
    template_name = "perpus/buku_list.html"

class BukuDetailView(DetailView):
    model = Buku
    template_name = "perpus/buku_detail.html"

class BukuCreateView(CreateView):
    model = Buku
    form_class = BukuForm
    template_name = "perpus/buku_form.html"
    success_url = reverse_lazy("buku-list")

class BukuUpdateView(UpdateView):
    model = Buku
    form_class = BukuForm
    template_name = "perpus/buku_form.html"
    success_url = reverse_lazy("buku-list")

class BukuDeleteView(DeleteView):
    model = Buku
    template_name = "perpus/buku_confirm_delete.html"
    success_url = reverse_lazy("buku-list")


# --- Peminjaman ---
class PeminjamanListView(ListView):
    model = Peminjaman
    template_name = "perpus/peminjaman_list.html"

class PeminjamanDetailView(DetailView):
    model = Peminjaman
    template_name = "perpus/peminjaman_detail.html"

class PeminjamanCreateView(CreateView):
    model = Peminjaman
    form_class = PeminjamanForm
    template_name = "perpus/peminjaman_form.html"
    success_url = reverse_lazy("peminjaman-list")

class PeminjamanUpdateView(UpdateView):
    model = Peminjaman
    form_class = PeminjamanForm
    template_name = "perpus/peminjaman_form.html"
    success_url = reverse_lazy("peminjaman-list")

class PeminjamanDeleteView(DeleteView):
    model = Peminjaman
    template_name = "perpus/peminjaman_confirm_delete.html"
    success_url = reverse_lazy("peminjaman-list")

# --- API ViewSets ---
class AnggotaViewSet(viewsets.ModelViewSet):
    queryset = Anggota.objects.all()
    serializer_class = AnggotaSerializer

class BukuViewSet(viewsets.ModelViewSet):
    queryset = Buku.objects.all()
    serializer_class = BukuSerializer

class PeminjamanViewSet(viewsets.ModelViewSet):
    queryset = Peminjaman.objects.all()
    serializer_class = PeminjamanSerializer

