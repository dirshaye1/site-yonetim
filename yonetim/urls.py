from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'yonetim'

urlpatterns = [
    # Ana sayfa
    path('', views.home, name='home'),

    # Kimlik doğrulama
    path('giris/', auth_views.LoginView.as_view(template_name='yonetim/giris.html'), name='login'),
    path('cikis/', auth_views.LogoutView.as_view(), name='logout'),
    path('kayit/', views.kayit, name='kayit'),

    # Site yönetimi
    path('site/duzenle/', views.site_duzenle, name='site_duzenle'),

    # Gider yönetimi
    path('giderler/', views.gider_liste, name='gider_liste'),
    path('gider/ekle/', views.gider_ekle, name='gider_ekle'),
    path('gider/<int:pk>/duzenle/', views.gider_duzenle, name='gider_duzenle'),
    path('gider/<int:pk>/sil/', views.gider_sil, name='gider_sil'),

    # Aidat ödemeleri
    path('aidat/odeme/', views.aidat_odeme, name='aidat_odeme'),
    path('aidat/gecmis/', views.aidat_gecmis, name='aidat_gecmis'),
    path('aidat/<int:pk>/duzelt/', views.aidat_duzelt, name='aidat_duzelt'),

    # Düzeltme talepleri
    path('duzeltme-talepleri/', views.duzeltme_talepleri, name='duzeltme_talepleri'),
    path('duzeltme-talebi/<int:pk>/', views.duzeltme_talebi_detay, name='duzeltme_talebi_detay'),

    # Kasa durumu
    path('kasa/', views.kasa_durumu, name='kasa_durumu'),
] 