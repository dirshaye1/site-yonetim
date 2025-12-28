from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Site, Gider, AidatOdeme, DuzeltmeTalebi

class SiteForm(forms.ModelForm):
    class Meta:
        model = Site
        fields = ['ad', 'adres', 'daire_sayisi', 'iban', 'aylik_aidat']
        widgets = {
            'adres': forms.Textarea(attrs={'rows': 3}),
            'daire_sayisi': forms.NumberInput(attrs={
                'min': 1,
                'inputmode': 'numeric',
                'pattern': '[0-9]*',
                'autocomplete': 'off',
            }),
            'aylik_aidat': forms.NumberInput(attrs={'step': '0.01'}),
        }
        labels = {
            'ad': 'Site Adı',
            'adres': 'Site Adresi',
            'daire_sayisi': 'Daire Sayısı',
            'iban': 'IBAN Numarası',
            'aylik_aidat': 'Aylık Aidat Tutarı (TL)',
        }
        help_texts = {
            'iban': 'TR ile başlayan 26 haneli IBAN numarası',
            'aylik_aidat': 'Her daire için aylık aidat tutarı',
        }

class GiderForm(forms.ModelForm):
    class Meta:
        model = Gider
        fields = ['tur', 'tutar', 'tarih', 'aciklama']
        widgets = {
            'tarih': forms.DateInput(attrs={'type': 'date'}),
            'aciklama': forms.Textarea(attrs={'rows': 3}),
        }

class AidatOdemeForm(forms.ModelForm):
    class Meta:
        model = AidatOdeme
        fields = ['odeme_aylari', 'makbuz_tutari', 'makbuz_tarihi', 'makbuz_dosyasi']
        widgets = {
            'makbuz_tarihi': forms.DateInput(attrs={'type': 'date'}),
            'odeme_aylari': forms.TextInput(attrs={'placeholder': 'Örn: Ocak, Şubat, Mart'}),
        }

class DuzeltmeTalebiForm(forms.ModelForm):
    class Meta:
        model = DuzeltmeTalebi
        fields = ['aciklama']
        widgets = {
            'aciklama': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Hata açıklamasını ve düzeltme talebinizi yazınız...'}),
        }

class DaireSahibiKayitForm(UserCreationForm):
    email = forms.EmailField(required=True)
    telefon = forms.CharField(max_length=15, required=True)
    yedek_telefon = forms.CharField(max_length=15, required=False)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2', 'telefon', 'yedek_telefon')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user 