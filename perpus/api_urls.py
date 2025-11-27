from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AnggotaViewSet, BukuViewSet, PeminjamanViewSet

router = DefaultRouter()
router.register(r'anggota', AnggotaViewSet, basename='anggota-api')
router.register(r'buku', BukuViewSet, basename='buku-api')
router.register(r'peminjaman', PeminjamanViewSet, basename='peminjaman-api')

urlpatterns = [
    path('', include(router.urls)),
]
