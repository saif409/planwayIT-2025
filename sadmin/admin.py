from django.contrib import admin

# Register your models here.
from . models import CampaignReport, ResultProof, EmailCaseStudy, EmailCaseMetric,Contact,OfficialContactInformation,TeamMambarProfile,Clients,PortfolioImage,CaseStudy

admin.site.register(Contact)
admin.site.register(OfficialContactInformation)
admin.site.register(TeamMambarProfile)
admin.site.register(Clients)
admin.site.register(PortfolioImage)
admin.site.register(CaseStudy)




@admin.register(CampaignReport)
class CampaignReportAdmin(admin.ModelAdmin):
    list_display = ("label", "period_date", "emails_sent", "opened", "replied", "meetings_booked", "open_rate", "reply_rate", "is_active")
    list_filter = ("is_active",)
    ordering = ("-period_date",)


@admin.register(ResultProof)
class ResultProofAdmin(admin.ModelAdmin):
    list_display = ("__str__", "order", "is_active")
    list_editable = ("order", "is_active")


class EmailCaseMetricInline(admin.TabularInline):
    model = EmailCaseMetric
    extra = 3


@admin.register(EmailCaseStudy)
class EmailCaseStudyAdmin(admin.ModelAdmin):
    list_display = ("client_name", "created", "is_active")
    inlines = [EmailCaseMetricInline]