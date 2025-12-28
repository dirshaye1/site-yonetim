from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import MinValueValidator

class Site(models.Model):
    """Site bilgilerini tutan model"""
    ad = models.CharField(max_length=100, verbose_name="Site Adı")
    adres = models.TextField(verbose_name="Site Adresi")
    daire_sayisi = models.PositiveIntegerField(verbose_name="Daire Sayısı")
    iban = models.CharField(max_length=34, verbose_name="IBAN Numarası")
    aylik_aidat = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Aylık Aidat Tutarı")
    
    class Meta:
        verbose_name = "Site"
        verbose_name_plural = "Siteler"
    
    def __str__(self):
        return self.ad

class DaireSahibi(models.Model):
    """Daire sahiplerinin bilgilerini tutan model"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='daire_sahibi')
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='daire_sahipleri')
    telefon = models.CharField(max_length=15, verbose_name="Telefon Numarası")
    yedek_telefon = models.CharField(max_length=15, blank=True, verbose_name="Yedek Telefon Numarası")
    
    class Meta:
        verbose_name = "Daire Sahibi"
        verbose_name_plural = "Daire Sahipleri"
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.site.ad}"

class Gider(models.Model):
    """Site giderlerini tutan model"""
    GIDER_TURLERI = [
        ('temizlik', 'Temizlik'),
        ('elektrik', 'Elektrik'),
        ('bahcivan', 'Bahçıvan'),
        ('diger', 'Diğer'),
    ]
    
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='giderler')
    tur = models.CharField(max_length=20, choices=GIDER_TURLERI, verbose_name="Gider Türü")
    tutar = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], verbose_name="Gider Tutarı")
    tarih = models.DateField(verbose_name="Gider Tarihi")
    aciklama = models.TextField(blank=True, verbose_name="Açıklama")
    
    class Meta:
        verbose_name = "Gider"
        verbose_name_plural = "Giderler"
    
    def __str__(self):
        return f"{self.get_tur_display()} - {self.tutar} TL - {self.tarih}"

class AidatOdeme(models.Model):
    """Aidat ödemelerini tutan model"""
    daire_sahibi = models.ForeignKey(DaireSahibi, on_delete=models.CASCADE, related_name='aidat_odemeleri')
    odeme_aylari = models.CharField(max_length=100, verbose_name="Ödeme Ayları")
    makbuz_tutari = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], verbose_name="Makbuz Tutarı")
    makbuz_tarihi = models.DateField(verbose_name="Makbuz Tarihi")
    makbuz_dosyasi = models.FileField(upload_to='makbuzlar/', verbose_name="Makbuz Dosyası")
    olusturma_tarihi = models.DateTimeField(auto_now_add=True, verbose_name="Oluşturma Tarihi")
    
    class Meta:
        verbose_name = "Aidat Ödemesi"
        verbose_name_plural = "Aidat Ödemeleri"
    
    def __str__(self):
        return f"{self.daire_sahibi} - {self.odeme_aylari} - {self.makbuz_tutari} TL"

class DuzeltmeTalebi(models.Model):
    """30 gün sonrası düzeltme taleplerini tutan model"""
    aidat_odeme = models.ForeignKey(AidatOdeme, on_delete=models.CASCADE, related_name='duzeltme_talepleri')
    talep_eden = models.ForeignKey(DaireSahibi, on_delete=models.CASCADE, related_name='duzeltme_talepleri')
    aciklama = models.TextField(verbose_name="Hata Açıklaması")
    talep_tarihi = models.DateTimeField(auto_now_add=True, verbose_name="Talep Tarihi")
    durum = models.CharField(max_length=20, choices=[
        ('beklemede', 'Beklemede'),
        ('onaylandi', 'Onaylandı'),
        ('reddedildi', 'Reddedildi')
    ], default='beklemede', verbose_name="Durum")
    
    class Meta:
        verbose_name = "Düzeltme Talebi"
        verbose_name_plural = "Düzeltme Talepleri"
    
    def __str__(self):
        return f"{self.talep_eden} - {self.aidat_odeme} - {self.durum}"
