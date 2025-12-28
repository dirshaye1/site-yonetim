from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Site, DaireSahibi, Gider, AidatOdeme, DuzeltmeTalebi

class DaireSahibiInline(admin.StackedInline):
    model = DaireSahibi
    can_delete = False
    verbose_name_plural = 'Daire Sahibi'

class CustomUserAdmin(UserAdmin):
    inlines = (DaireSahibiInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'get_site')
    
    def get_site(self, obj):
        try:
            return obj.daire_sahibi.site
        except:
            return None
    get_site.short_description = 'Site'

@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ('ad', 'adres', 'daire_sayisi', 'aylik_aidat')
    search_fields = ('ad', 'adres')

@admin.register(Gider)
class GiderAdmin(admin.ModelAdmin):
    list_display = ('site', 'tur', 'tutar', 'tarih')
    list_filter = ('site', 'tur', 'tarih')
    search_fields = ('site__ad', 'aciklama')

@admin.register(AidatOdeme)
class AidatOdemeAdmin(admin.ModelAdmin):
    list_display = ('daire_sahibi', 'odeme_aylari', 'makbuz_tutari', 'makbuz_tarihi')
    list_filter = ('daire_sahibi__site', 'makbuz_tarihi')
    search_fields = ('daire_sahibi__user__first_name', 'daire_sahibi__user__last_name')

@admin.register(DuzeltmeTalebi)
class DuzeltmeTalebiAdmin(admin.ModelAdmin):
    list_display = ('aidat_odeme', 'talep_eden', 'talep_tarihi', 'durum')
    list_filter = ('durum', 'talep_tarihi')
    search_fields = ('talep_eden__user__first_name', 'talep_eden__user__last_name')

# Unregister the default User admin and register our custom one
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
