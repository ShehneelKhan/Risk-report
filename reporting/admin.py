from django.contrib import admin
from .models import (
    Capturedactivitiescsvfinal, Timeentries, Missinghourstable,
    Detailedconversionsummary, Durationbuckets, Monthlyconversiontrends,
    Detailedanalysis, RoiReport, Timebyapplicationsummary
)

class IntappReadOnlyAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.using('intapp')       # force SQL Server connection
    def has_add_permission(self, request): return False
    def has_change_permission(self, request, obj=None): return False
    def has_delete_permission(self, request, obj=None): return False

for model in [
    Capturedactivitiescsvfinal, Timeentries, Missinghourstable,
    Detailedconversionsummary, Durationbuckets, Monthlyconversiontrends,
    Detailedanalysis, RoiReport, Timebyapplicationsummary,
]:
    admin.site.register(model, IntappReadOnlyAdmin)
