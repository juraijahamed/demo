from django.db import models
from django.utils import timezone


class Expense(models.Model):
    EXPENSE_TYPES = [
        ('general', 'General Expense'),
        ('salary', 'Salary Payment'),
    ]
    
    CATEGORIES = [
        ('Office Supplies', 'Office Supplies'),
        ('Utilities', 'Utilities'),
        ('Travel', 'Travel'),
        ('Marketing', 'Marketing'),
        ('Software', 'Software'),
        ('Equipment', 'Equipment'),
        ('Rent', 'Rent'),
        ('Salaries', 'Salaries'),
    ]
    
    category = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    description = models.TextField()
    receipt = models.CharField(max_length=255, blank=True, null=True)
    expense_type = models.CharField(max_length=20, choices=EXPENSE_TYPES, default='general')
    salary_id = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.category} - AED {self.amount} ({self.date})"


class Sale(models.Model):
    NATIONALITIES = [
        ('UAE', 'UAE'),
        ('India', 'India'),
        ('Pakistan', 'Pakistan'),
        ('Bangladesh', 'Bangladesh'),
        ('Philippines', 'Philippines'),
        ('Egypt', 'Egypt'),
        ('Jordan', 'Jordan'),
        ('Lebanon', 'Lebanon'),
    ]
    
    SERVICES = [
        ('Visa Processing', 'Visa Processing'),
        ('Travel Package', 'Travel Package'),
        ('Hotel Booking', 'Hotel Booking'),
        ('Flight Booking', 'Flight Booking'),
        ('Tour Guide', 'Tour Guide'),
        ('Transportation', 'Transportation'),
    ]
    
    agency = models.CharField(max_length=200)
    supplier = models.CharField(max_length=200)
    national = models.CharField(max_length=100)
    passport_number = models.CharField(max_length=50)
    service = models.CharField(max_length=100)
    net_rate = models.DecimalField(max_digits=10, decimal_places=2)
    sales_rate = models.DecimalField(max_digits=10, decimal_places=2)
    profit = models.DecimalField(max_digits=10, decimal_places=2)
    comment = models.TextField(blank=True, null=True)
    date = models.DateField()
    documents = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.agency} - {self.service} - AED {self.sales_rate}"


class SupplierPayment(models.Model):
    supplier_name = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    receipt = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.supplier_name} - AED {self.amount} ({self.date})"


class Staff(models.Model):
    ROLES = [
        ('Manager', 'Manager'),
        ('Sales Executive', 'Sales Executive'),
        ('Travel Consultant', 'Travel Consultant'),
        ('Accountant', 'Accountant'),
        ('Administrative Assistant', 'Administrative Assistant'),
        ('IT Support', 'IT Support'),
    ]
    
    name = models.CharField(max_length=200)
    staff_id = models.CharField(max_length=50, unique=True)
    role = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    join_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Staff Members'
    
    def __str__(self):
        return f"{self.name} ({self.staff_id})"


class SalaryPayment(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name='salary_payments')
    staff_name = models.CharField(max_length=200)
    staff_salary = models.DecimalField(max_digits=10, decimal_places=2)
    advance_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    salary_amount = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    salary_for_month = models.CharField(max_length=7)  # Format: YYYY-MM
    description = models.TextField(blank=True, null=True)
    receipt = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.staff_name} - {self.salary_for_month} - AED {self.total_amount}"


class Remark(models.Model):
    REMARK_TYPES = [
        ('expense', 'Expense'),
        ('sale', 'Sale'),
        ('supplier', 'Supplier Payment'),
        ('salary', 'Salary Payment'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending Payment'),
        ('credited', 'Amount Credited'),
        ('transferred', 'Transferred to Bank'),
        ('canceled', 'Canceled'),
        ('cleared', 'Cleared'),
        ('on-hold', 'On Hold'),
    ]
    
    item_type = models.CharField(max_length=20, choices=REMARK_TYPES)
    item_id = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('item_type', 'item_id')
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"{self.item_type}_{self.item_id} - {self.status}"