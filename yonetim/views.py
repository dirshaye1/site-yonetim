from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import Site, DaireSahibi, Gider, AidatOdeme, DuzeltmeTalebi
from .forms import SiteForm, GiderForm, AidatOdemeForm, DuzeltmeTalebiForm, DaireSahibiKayitForm

def home(request):
    # Eğer kullanıcı giriş yapmamışsa landing page göster / Show landing page if not authenticated
    if not request.user.is_authenticated:
        return render(request, 'yonetim/landing.html')
    context = {
        'site': Site.objects.first(),
        'gider': Gider.objects.all().order_by('-tarih')[:5],
        'aidat_odemeleri': AidatOdeme.objects.all().order_by('-makbuz_tarihi')[:5],
    }
    return render(request, 'yonetim/home.html', context)

def kayit(request):
    """Daire sahibi kayıt görünümü"""
    if request.method == 'POST':
        form = DaireSahibiKayitForm(request.POST)
        if form.is_valid():
            user = form.save()
            DaireSahibi.objects.create(
                user=user,
                site=Site.objects.first(),  # İlk siteye kayıt yapılıyor
                telefon=form.cleaned_data['telefon'],
                yedek_telefon=form.cleaned_data['yedek_telefon']
            )
            messages.success(request, 'Kayıt başarılı! Şimdi giriş yapabilirsiniz.')
            return redirect('login')
    else:
        form = DaireSahibiKayitForm()
    return render(request, 'yonetim/kayit.html', {'form': form})

@login_required
def site_duzenle(request):
    """Site bilgilerini düzenleme görünümü"""
    site = Site.objects.first()
    if request.method == 'POST':
        form = SiteForm(request.POST, instance=site)
        if form.is_valid():
            form.save()
            messages.success(request, 'Site bilgileri güncellendi.')
            return redirect('yonetim:home')
    else:
        form = SiteForm(instance=site)
    return render(request, 'yonetim/site_duzenle.html', {'form': form})

@login_required
def gider_liste(request):
    """Gider listesi görünümü / Expense list view"""
    giderler = Gider.objects.all().order_by('-tarih')
    return render(request, 'yonetim/gider_liste.html', {'giderler': giderler})

@login_required
def gider_ekle(request):
    """Yeni gider ekleme görünümü"""
    if request.method == 'POST':
        form = GiderForm(request.POST)
        if form.is_valid():
            gider = form.save(commit=False)
            gider.site = Site.objects.first()
            gider.save()
            messages.success(request, 'Gider başarıyla eklendi.')
            return redirect('yonetim:gider_liste')
    else:
        form = GiderForm()
    return render(request, 'yonetim/gider_form.html', {'form': form})

@login_required
def gider_duzenle(request, pk):
    """Gider düzenleme görünümü"""
    gider = get_object_or_404(Gider, pk=pk)
    if request.method == 'POST':
        form = GiderForm(request.POST, instance=gider)
        if form.is_valid():
            form.save()
            messages.success(request, 'Gider başarıyla güncellendi.')
            return redirect('yonetim:gider_liste')
    else:
        form = GiderForm(instance=gider)
    return render(request, 'yonetim/gider_form.html', {'form': form})

@login_required
def gider_sil(request, pk):
    """Gider silme görünümü"""
    gider = get_object_or_404(Gider, pk=pk)
    if request.method == 'POST':
        gider.delete()
        messages.success(request, 'Gider başarıyla silindi.')
        return redirect('yonetim:gider_liste')
    return render(request, 'yonetim/gider_sil.html', {'gider': gider})

@login_required
def aidat_odeme(request):
    # Kullanıcının daire sahibi kaydı var mı kontrolü / Check if user has DaireSahibi
    try:
        daire_sahibi = request.user.daire_sahibi
    except DaireSahibi.DoesNotExist:
        # Türkçe: Kullanıcıya bilgilendirici mesaj göster / English: Show informative message to user
        messages.error(request, "Lütfen önce yöneticiye başvurarak daire sahibi kaydınızın oluşturulmasını sağlayın. / Please contact the admin to create your apartment owner record.")
        return redirect('yonetim:home')
    if request.method == 'POST':
        form = AidatOdemeForm(request.POST, request.FILES)
        if form.is_valid():
            aidat = form.save(commit=False)
            aidat.daire_sahibi = daire_sahibi
            aidat.save()
            messages.success(request, 'Aidat ödemesi başarıyla kaydedildi.')
            return redirect('yonetim:aidat_gecmis')
    else:
        form = AidatOdemeForm()
    return render(request, 'yonetim/aidat_odeme.html', {'form': form})

@login_required
def aidat_gecmis(request):
    """Aidat ödeme geçmişi görünümü"""
    aidatlar = AidatOdeme.objects.filter(daire_sahibi=request.user.daire_sahibi).order_by('-makbuz_tarihi')
    return render(request, 'yonetim/aidat_gecmis.html', {'aidatlar': aidatlar})

@login_required
def aidat_duzelt(request, pk):
    """Aidat düzeltme görünümü"""
    aidat = get_object_or_404(AidatOdeme, pk=pk)
    
    # 30 gün kontrolü
    if timezone.now() - aidat.olusturma_tarihi > timedelta(days=30):
        if request.method == 'POST':
            form = DuzeltmeTalebiForm(request.POST)
            if form.is_valid():
                talep = form.save(commit=False)
                talep.aidat_odeme = aidat
                talep.talep_eden = request.user.daire_sahibi
                talep.save()
                messages.success(request, 'Düzeltme talebi başarıyla gönderildi.')
                return redirect('aidat_gecmis')
        else:
            form = DuzeltmeTalebiForm()
        return render(request, 'yonetim/duzeltme_talebi.html', {'form': form, 'aidat': aidat})
    else:
        if request.method == 'POST':
            form = AidatOdemeForm(request.POST, request.FILES, instance=aidat)
            if form.is_valid():
                form.save()
                messages.success(request, 'Aidat ödemesi başarıyla güncellendi.')
                return redirect('aidat_gecmis')
        else:
            form = AidatOdemeForm(instance=aidat)
        return render(request, 'yonetim/aidat_duzelt.html', {'form': form})

@login_required
def duzeltme_talepleri(request):
    """Düzeltme talepleri listesi görünümü"""
    talepler = DuzeltmeTalebi.objects.filter(durum='beklemede').order_by('-talep_tarihi')
    return render(request, 'yonetim/duzeltme_talepleri.html', {'talepler': talepler})

@login_required
def duzeltme_talebi_detay(request, pk):
    """Düzeltme talebi detay görünümü"""
    talep = get_object_or_404(DuzeltmeTalebi, pk=pk)
    if request.method == 'POST':
        form = AidatOdemeForm(request.POST, request.FILES, instance=talep.aidat_odeme)
        if form.is_valid():
            form.save()
            talep.durum = 'onaylandi'
            talep.save()
            messages.success(request, 'Aidat ödemesi başarıyla güncellendi.')
            return redirect('duzeltme_talepleri')
    else:
        form = AidatOdemeForm(instance=talep.aidat_odeme)
    return render(request, 'yonetim/duzeltme_talebi_detay.html', {'form': form, 'talep': talep})

@login_required
def kasa_durumu(request):
    """Kasa durumu görünümü"""
    site = Site.objects.first()
    giderler = Gider.objects.all()
    aidatlar = AidatOdeme.objects.all()
    
    toplam_gider = sum(gider.tutar for gider in giderler)
    toplam_gelir = sum(aidat.makbuz_tutari for aidat in aidatlar)
    bakiye = toplam_gelir - toplam_gider
    
    # Gider türlerine göre borçlar
    gider_turleri = {}
    for gider in giderler:
        if gider.tur not in gider_turleri:
            gider_turleri[gider.tur] = 0
        gider_turleri[gider.tur] += gider.tutar
    
    context = {
        'toplam_gider': toplam_gider,
        'toplam_gelir': toplam_gelir,
        'bakiye': bakiye,
        'gider_turleri': gider_turleri,
    }
    return render(request, 'yonetim/kasa_durumu.html', context)
