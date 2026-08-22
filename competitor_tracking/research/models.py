from django.db import models


class Competitor(models.Model):
    INDUSTRY_CHOICES = [
        ("technology", "Technology"),
        ("finance", "Finance"),
        ("healthcare", "Healthcare"),
        ("education", "Education"),
        ("ecommerce", "E-Commerce"),
        ("retail", "Retail"),
        ("automotive", "Automotive"),
        ("other", "Other"),
    ]

    name = models.CharField(max_length=200)
    website = models.URLField(blank=True, null=True)
    industry = models.CharField(
        max_length=50,
        choices=INDUSTRY_CHOICES,
        default="other"
    )
    description = models.TextField(blank=True)
    headquarters = models.CharField(max_length=200, blank=True)
    founded_year = models.PositiveIntegerField(blank=True, null=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class ResearchRecord(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
        ("failed", "Failed"),
    ]

    competitor = models.ForeignKey(
        Competitor,
        on_delete=models.CASCADE,
        related_name="research_records"
    )

    title = models.CharField(max_length=255)
    research_query = models.TextField()
    findings = models.TextField(blank=True)

    source_url = models.URLField(blank=True, null=True)
    source_name = models.CharField(max_length=200, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    researched_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class CompetitorPrice(models.Model):
    competitor = models.ForeignKey(
        Competitor,
        on_delete=models.CASCADE,
        related_name="prices"
    )

    product_name = models.CharField(max_length=200)
    plan_name = models.CharField(max_length=200, blank=True)

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    currency = models.CharField(
        max_length=10,
        default="INR"
    )

    billing_period = models.CharField(
        max_length=50,
        default="monthly"
    )

    source_url = models.URLField(blank=True, null=True)

    recorded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-recorded_at"]

    def __str__(self):
        return f"{self.competitor.name} - {self.product_name}"


class TrackingHistory(models.Model):
    CHANGE_TYPES = [
        ("price", "Price Change"),
        ("product", "Product Change"),
        ("feature", "Feature Change"),
        ("website", "Website Change"),
        ("news", "News Update"),
        ("other", "Other"),
    ]

    competitor = models.ForeignKey(
        Competitor,
        on_delete=models.CASCADE,
        related_name="tracking_history"
    )

    change_type = models.CharField(
        max_length=20,
        choices=CHANGE_TYPES
    )

    title = models.CharField(max_length=255)
    description = models.TextField()

    old_value = models.TextField(blank=True)
    new_value = models.TextField(blank=True)

    source_url = models.URLField(blank=True, null=True)

    detected_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-detected_at"]
        verbose_name_plural = "Tracking histories"

    def __str__(self):
        return f"{self.competitor.name} - {self.title}"