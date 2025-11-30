from django.contrib import admin
from .models import (
    Equity, Demat, Debt, FixedDeposit, MutualFund, 
    PPF, NSC, NPS, Bullion, RealEstate
)


@admin.register(Equity)
class EquityAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'stock_symbol', 'broker_code', 'units', 'buy_price', 'current_price', 'buy_date']
    list_filter = ['buy_date', 'created_at']
    search_fields = ['stock_symbol', 'broker_code', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Demat)
class DematAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'dp_id', 'broker_code', 'linked_bank']
    search_fields = ['dp_id', 'broker_code', 'linked_bank', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Debt)
class DebtAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'company_name', 'security_type', 'face_value', 'coupon_rate', 'maturity_date']
    list_filter = ['security_type', 'maturity_date']
    search_fields = ['company_name', 'security_type', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(FixedDeposit)
class FixedDepositAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'bank_name', 'principal', 'interest_rate', 'start_date', 'maturity_date']
    list_filter = ['bank_name', 'start_date', 'maturity_date']
    search_fields = ['bank_name', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(MutualFund)
class MutualFundAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'fund_name', 'amc', 'fund_type', 'units', 'nav', 'start_date']
    list_filter = ['fund_type', 'amc', 'start_date']
    search_fields = ['fund_name', 'amc', 'folio_no', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(PPF)
class PPFAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'account_no', 'branch', 'deposits', 'interest_rate', 'maturity_date']
    list_filter = ['branch', 'start_date', 'maturity_date']
    search_fields = ['account_no', 'branch', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(NSC)
class NSCAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'certificate_no', 'purchase_amount', 'interest_rate', 'maturity_date']
    list_filter = ['issue_date', 'maturity_date']
    search_fields = ['certificate_no', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(NPS)
class NPSAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'pran', 'fund_type', 'contribution', 'pension_provider']
    list_filter = ['fund_type', 'pension_provider']
    search_fields = ['pran', 'pension_provider', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Bullion)
class BullionAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'type', 'form', 'quantity', 'purchase_price', 'current_value']
    list_filter = ['type', 'form']
    search_fields = ['type', 'form', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(RealEstate)
class RealEstateAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'property_type', 'address', 'purchase_price', 'current_value', 'purchase_date']
    list_filter = ['property_type', 'purchase_date']
    search_fields = ['property_type', 'address', 'registration', 'detail_id__client_code__client_name']
    readonly_fields = ['created_at', 'updated_at']
