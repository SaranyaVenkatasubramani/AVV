from django.db import models

class Worker(models.Model):
    WORKER_TYPE_CHOICES = [
        ('masheri', 'Masheri'),
        ('mason', 'Mason'),
        ('male_collis', 'Male Collis'),
        ('female_collis', 'Female Collis'),
        ('stone_breaker', 'Stone Breaker'),
        ('painter', 'Painter'),
    ('electrician', 'Electrician'),
    ('plumber', 'Plumber'),
    ]

    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Full Day', 'Full Day'),
        ('Half Day', 'Half Day'),
        ('Absent', 'Absent'),
    ]

    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    worker_type = models.CharField(max_length=20, choices=WORKER_TYPE_CHOICES)
    date = models.DateField(null=True, blank=True)

    attendance_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Present')
    base_payment = models.DecimalField(max_digits=7, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.name} ({self.worker_type})"

class Payment(models.Model):
    PAYMENT_MODE_CHOICES = [
        ('Cash', 'Cash'),
        ('Bank Transfer', 'Bank Transfer'),
        ('UPI', 'UPI'),
        ('Cheque', 'Cheque'),
    ]

    worker = models.ForeignKey(Worker, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=Worker.STATUS_CHOICES)
    date = models.DateField(auto_now_add=True)
    amount = models.DecimalField(max_digits=7, decimal_places=2)
    payment_mode = models.CharField(max_length=20, choices=PAYMENT_MODE_CHOICES, default='Cash')

    def __str__(self):
        return f"{self.worker.name} - ₹{self.amount} on {self.date}"

class Material(models.Model):
    MATERIAL_CHOICES = [
        ('cement', 'Cement'),
        ('sand', 'Sand'),
        ('steel', 'Steel'),
        ('bricks', 'Bricks'),
        ('other', 'Other'),
    ]

    supplier_name = models.CharField(max_length=100)
    material_type = models.CharField(max_length=20, choices=MATERIAL_CHOICES)
    contact_no = models.CharField(max_length=15)
    issued_date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.supplier_name} - {self.material_type}"

