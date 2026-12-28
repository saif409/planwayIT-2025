from django.db import models


class Contact(models.Model):
    name = models.CharField(max_length=60)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()

    def __str__(self):
        return self.email


class OfficialContactInformation(models.Model):
    name = models.CharField(max_length=500, default="Planway IT")
    Location = models.CharField(max_length=500)
    email = models.CharField(max_length=500)
    phone = models.CharField(max_length=500)

    def __str__(self):
        return self.name


class TeamMambarProfile(models.Model):
    name = models.CharField(max_length=500)
    profile_picture = models.ImageField()
    designation = models.CharField(max_length=500)


    def __str__(self):
        return self.name


class Clients(models.Model):
    profile_picture = models.ImageField()
    name = models.CharField(max_length=500)
    company_name = models.CharField(max_length=500)
    designation = models.CharField(max_length=500)
    description = models.TextField()


    def __str__(self):
        return self.name


class PortfolioImage(models.Model):
    profile_picture = models.ImageField()
    name = models.CharField(max_length=500)


    def __str__(self):
        return self.name


class CaseStudy(models.Model):
    image = models.ImageField()
    title = models.CharField(max_length=500)
    details=models.TextField()
    date = models.DateField()


    def __str__(self):
        return self.title





class CampaignReport(models.Model):
    """Ekta period / campaign er result. Notun data hole notun row add koro."""
    label = models.CharField(max_length=50, help_text="Chart e jeta dekhabe, jemon: Dec 2026 ba Campaign 1")
    period_date = models.DateField(help_text="Chart er order thik rakhar jonno (mashe 1 tarikh dilei hobe)")
    emails_sent = models.PositiveIntegerField(default=0)
    opened = models.PositiveIntegerField(default=0, help_text="Koyta email open hoyeche")
    replied = models.PositiveIntegerField(default=0, help_text="Koyta reply esheche")
    meetings_booked = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True, help_text="Untick korle page theke lukiye jabe")

    class Meta:
        ordering = ["period_date"]

    def __str__(self):
        return self.label

    @property
    def open_rate(self):
        return round(self.opened * 100 / self.emails_sent, 1) if self.emails_sent else 0

    @property
    def reply_rate(self):
        return round(self.replied * 100 / self.emails_sent, 1) if self.emails_sent else 0


class ResultProof(models.Model):
    """Real screenshot upload (gallery)."""
    image = models.ImageField(upload_to="results/")
    caption = models.CharField(max_length=120, blank=True)
    description = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self):
        return self.caption or f"Proof #{self.pk}"


class EmailCaseStudy(models.Model):
    client_name = models.CharField(max_length=120)
    challenge = models.TextField()
    approach = models.TextField(help_text="Ki ki korechi")
    result = models.TextField()
    quote = models.TextField(blank=True, help_text="Client er feedback (optional)")
    quote_author = models.CharField(max_length=120, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True, help_text="Sobar notun active case study ta page e dekhabe")

    class Meta:
        ordering = ["-created"]
        verbose_name = "email case study"
        verbose_name_plural = "email case studies"

    def __str__(self):
        return self.client_name


class EmailCaseMetric(models.Model):
    case_study = models.ForeignKey(EmailCaseStudy, related_name="metrics", on_delete=models.CASCADE)
    metric = models.CharField(max_length=80, help_text="jemon: Reply rate")
    before = models.CharField(max_length=40)
    after = models.CharField(max_length=40)
    change = models.CharField(max_length=40, blank=True, help_text="jemon: +8.5%")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.metric