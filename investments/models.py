from django.db import models
from clients.models import ClientDetailMaster


class Equity(models.Model):
    """Equity investment details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    broker_code = models.CharField(max_length=20)
    stock_symbol = models.CharField(max_length=20)
    units = models.DecimalField(max_digits=15, decimal_places=4)
    buy_price = models.DecimalField(max_digits=10, decimal_places=2)
    current_price = models.DecimalField(max_digits=10, decimal_places=2)
    buy_date = models.DateField()
    sell_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'equity'
        verbose_name = 'Equity Investment'
        verbose_name_plural = 'Equity Investments'

    def __str__(self):
        return f"{self.stock_symbol} - {self.detail_id.client_code.client_name}"


class Demat(models.Model):
    """Demat account details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    dp_id = models.CharField(max_length=20)
    client_id = models.CharField(max_length=20)
    broker_code = models.CharField(max_length=20)
    linked_bank = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'demat'
        verbose_name = 'Demat Account'
        verbose_name_plural = 'Demat Accounts'

    def __str__(self):
        return f"Demat - {self.detail_id.client_code.client_name}"


class Debt(models.Model):
    """Debt investment details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    company_name = models.CharField(max_length=200)
    security_type = models.CharField(max_length=100)
    face_value = models.DecimalField(max_digits=15, decimal_places=2)
    coupon_rate = models.DecimalField(max_digits=5, decimal_places=2)
    issue_date = models.DateField()
    maturity_date = models.DateField()
    interest_freq = models.CharField(max_length=20)  # Monthly, Quarterly, Annual
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'debt'
        verbose_name = 'Debt Investment'
        verbose_name_plural = 'Debt Investments'

    def __str__(self):
        return f"{self.company_name} - {self.detail_id.client_code.client_name}"


class FixedDeposit(models.Model):
    """Fixed Deposit details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    bank_name = models.CharField(max_length=200)
    principal = models.DecimalField(max_digits=15, decimal_places=2)
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    start_date = models.DateField()
    maturity_date = models.DateField()
    compounding_type = models.CharField(max_length=20)  # Annual, Quarterly, Monthly
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'fixed_deposit'
        verbose_name = 'Fixed Deposit'
        verbose_name_plural = 'Fixed Deposits'

    def __str__(self):
        return f"FD - {self.bank_name} - {self.detail_id.client_code.client_name}"


class MutualFund(models.Model):
    """Mutual Fund investment details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    amc = models.CharField(max_length=200)  # Asset Management Company
    fund_name = models.CharField(max_length=200)
    fund_type = models.CharField(max_length=50)  # Equity, Debt, Hybrid
    folio_no = models.CharField(max_length=50)
    units = models.DecimalField(max_digits=15, decimal_places=4)
    nav = models.DecimalField(max_digits=10, decimal_places=4)
    start_date = models.DateField()
    exit_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'mutual_fund'
        verbose_name = 'Mutual Fund Investment'
        verbose_name_plural = 'Mutual Fund Investments'

    def __str__(self):
        return f"{self.fund_name} - {self.detail_id.client_code.client_name}"


class PPF(models.Model):
    """Public Provident Fund details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    account_no = models.CharField(max_length=50)
    branch = models.CharField(max_length=200)
    deposits = models.DecimalField(max_digits=15, decimal_places=2)
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    start_date = models.DateField()
    maturity_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'ppf'
        verbose_name = 'PPF Account'
        verbose_name_plural = 'PPF Accounts'

    def __str__(self):
        return f"PPF - {self.account_no} - {self.detail_id.client_code.client_name}"


class NSC(models.Model):
    """National Savings Certificate details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    certificate_no = models.CharField(max_length=50)
    purchase_amount = models.DecimalField(max_digits=15, decimal_places=2)
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    issue_date = models.DateField()
    maturity_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'nsc'
        verbose_name = 'NSC Investment'
        verbose_name_plural = 'NSC Investments'

    def __str__(self):
        return f"NSC - {self.certificate_no} - {self.detail_id.client_code.client_name}"


class NPS(models.Model):
    """National Pension System details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    pran = models.CharField(max_length=20)  # Permanent Retirement Account Number
    fund_type = models.CharField(max_length=50)
    contribution = models.DecimalField(max_digits=15, decimal_places=2)
    pension_provider = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'nps'
        verbose_name = 'NPS Account'
        verbose_name_plural = 'NPS Accounts'

    def __str__(self):
        return f"NPS - {self.pran} - {self.detail_id.client_code.client_name}"


class Bullion(models.Model):
    """Bullion investment details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    type = models.CharField(max_length=20)  # Gold, Silver
    form = models.CharField(max_length=50)  # Coin, Bar, Jewelry
    quantity = models.DecimalField(max_digits=10, decimal_places=4)
    purchase_price = models.DecimalField(max_digits=15, decimal_places=2)
    current_value = models.DecimalField(max_digits=15, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'bullion'
        verbose_name = 'Bullion Investment'
        verbose_name_plural = 'Bullion Investments'

    def __str__(self):
        return f"{self.type} - {self.detail_id.client_code.client_name}"


class RealEstate(models.Model):
    """Real Estate investment details"""
    detail_id = models.OneToOneField(
        ClientDetailMaster,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='detail_id'
    )
    property_type = models.CharField(max_length=50)  # Residential, Commercial
    address = models.TextField()
    registration = models.CharField(max_length=100)
    purchase_price = models.DecimalField(max_digits=15, decimal_places=2)
    current_value = models.DecimalField(max_digits=15, decimal_places=2)
    purchase_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'real_estate'
        verbose_name = 'Real Estate Investment'
        verbose_name_plural = 'Real Estate Investments'

    def __str__(self):
        return f"{self.property_type} - {self.detail_id.client_code.client_name}"
