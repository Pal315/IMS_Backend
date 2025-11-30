from django.contrib import admin
from .models import ClientMaster, InvestmentAvenueMaster, ClientDetailMaster


@admin.register(ClientMaster)
class ClientMasterAdmin(admin.ModelAdmin):
    list_display = ['client_code', 'client_name', 'group_name', 'email', 'mobile', 'is_active']
    list_filter = ['is_active', 'group_name', 'created_at']
    search_fields = ['client_code', 'client_name', 'email', 'pan', 'aadhaar']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['client_code']


@admin.register(InvestmentAvenueMaster)
class InvestmentAvenueMasterAdmin(admin.ModelAdmin):
    list_display = ['avenue_name', 'investment_type', 'description', 'is_active', 'created_at']
    list_filter = ['is_active', 'investment_type', 'created_at']
    search_fields = ['avenue_name', 'description', 'investment_type']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['avenue_name']


@admin.register(ClientDetailMaster)
class ClientDetailMasterAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'client_code', 'avenue_id', 'account_no', 'start_date', 'is_active']
    list_filter = ['is_active', 'avenue_id', 'start_date', 'created_at']
    search_fields = ['client_code__client_name', 'avenue_id__avenue_name', 'account_no', 'folio_no']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
