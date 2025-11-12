from django.contrib import admin
from django.urls import path
from reporting import views as r

urlpatterns = [
    path("admin/", admin.site.urls),

    # Frontend
    path("", r.dashboard, name="dashboard"), 

    # Dashboard APIs
    path("api/kpis/", r.api_kpis),
    path("api/executive/funnel/", r.api_exec_funnel),
    path("api/executive/trends/", r.api_exec_trends),
    path("api/executive/distribution/", r.api_exec_distribution),
    path("api/missing-hours/", r.api_missing_hours),
    path("api/roi/before-after/", r.api_roi_before_after),
    path("api/roi/progress/", r.api_roi_progress),
    path("api/time-by-app/", r.api_time_by_app),
    path("api/detailed-analysis/", r.api_detailed_analysis),
    path("api/executive/top-users/", r.api_top_users),
    path("api/roi/kpis/", r.api_roi_kpis),
    path('api/executive/capture-source/', r.api_capture_source, name='api_capture_source'),
    path("api/roi/waterfall/", r.api_roi_waterfall),




]
