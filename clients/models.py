from django.db import models
from django.core.validators import RegexValidator


class ClientMaster(models.Model):
    """Core client information"""
    client_code = models.CharField(max_length=20, primary_key=True, unique=True)
    group_name = models.CharField(max_length=100)
    client_name = models.CharField(max_length=200)
    pan = models.CharField(
        max_length=10, 
        validators=[RegexValidator(
            regex=r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$',
            message='Invalid PAN format'
        )],
        unique=True
    )
    aadhaar = models.CharField(
        max_length=12,
        validators=[RegexValidator(
            regex=r'^[0-9]{12}$',
            message='Aadhaar must be 12 digits'
        )],
        unique=True
    )
    mobile = models.CharField(
        max_length=10,
        validators=[RegexValidator(
            regex=r'^[0-9]{10}$',
            message='Mobile must be 10 digits'
        )]
    )
    email = models.EmailField(unique=True)
    dob = models.DateField()
    address = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'client_master'
        verbose_name = 'Client Master'
        verbose_name_plural = 'Client Masters'

    def __str__(self):
        return f"{self.client_code} - {self.client_name}"


class InvestmentAvenueMaster(models.Model):
    """Investment avenue types"""
    INVESTMENT_TYPE_CHOICES = [
        ('equity', 'Equity'),
        ('demat', 'Demat'),
        ('debt', 'Debt'),
        ('fixed_deposit', 'Fixed Deposit'),
        ('mutual_fund', 'Mutual Fund'),
        ('ppf', 'PPF'),
        ('nsc', 'NSC'),
        ('nps', 'NPS'),
        ('bullion', 'Bullion'),
        ('real_estate', 'Real Estate'),
    ]
    
    avenue_id = models.AutoField(primary_key=True)
    avenue_name = models.CharField(max_length=100, unique=True)
    investment_type = models.CharField(max_length=50, choices=INVESTMENT_TYPE_CHOICES, help_text='The specific investment type this avenue represents')
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'investment_avenue_master'
        verbose_name = 'Investment Avenue'
        verbose_name_plural = 'Investment Avenues'

    def __str__(self):
        return self.avenue_name


class ClientDetailMaster(models.Model):
    """Link table connecting clients to investment avenues"""
    detail_id = models.AutoField(primary_key=True)
    client_code = models.ForeignKey(
        ClientMaster, 
        on_delete=models.CASCADE,
        db_column='client_code'
    )
    avenue_id = models.ForeignKey(
        InvestmentAvenueMaster,
        on_delete=models.CASCADE,
        db_column='avenue_id'
    )
    account_no = models.CharField(max_length=50, blank=True, null=True)
    folio_no = models.CharField(max_length=50, blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'client_detail_master'
        verbose_name = 'Client Investment Detail'
        verbose_name_plural = 'Client Investment Details'
        unique_together = ['client_code', 'avenue_id', 'account_no']

    def __str__(self):
        return f"{self.client_code.client_name} - {self.avenue_id.avenue_name}"
