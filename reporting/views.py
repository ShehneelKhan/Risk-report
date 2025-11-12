from django.http import JsonResponse
from django.db.models import Sum, Count, Avg
from .models import *
from django.utils.timezone import now
from django.shortcuts import render

def dashboard(request):
    return render(request, "report.html")


def _field_exists(model_cls, name: str) -> bool:
    return any(f.name.lower() == name.lower() for f in model_cls._meta.get_fields())

def api_kpis(request):
    """
    KPIs with robust field detection against your actual SQL Server schema.
    - Total captured & converted: DetailedConversionSummary (latest row)
    - Revenue recovered: ROI_Report (prefers totalrevenue, else convertedrevenueusd, else revenue)
    - Avg time per event (hours): Timeentries (prefers durationseconds else duration)
    """
    # ---- 1) Totals & Conversion Rate from DetailedConversionSummary
    dcs = (Detailedconversionsummary.objects
           .using('intapp')
           .order_by('-createdon')  # latest snapshot
           .first())

    total_captured = int(getattr(dcs, 'capturedevents', 0) or 0) if dcs else 0
    converted = int(getattr(dcs, 'convertedevents', 0) or 0) if dcs else 0
    conv_rate = round((converted / total_captured * 100), 1) if total_captured else 0.0

    # ---- 2) Revenue Recovered from ROI_Report
    # Try common field names in priority order
    revenue_field_candidates = ['totalrevenue', 'convertedrevenueusd', 'revenue']
    chosen_revenue_field = next((f for f in revenue_field_candidates if _field_exists(RoiReport, f)), None)

    if chosen_revenue_field:
        revenue_val = (RoiReport.objects.using('intapp')
                       .aggregate(total=Sum(chosen_revenue_field))['total'])
        revenue_recovered = float(revenue_val or 0)
    else:
        # As a fallback, try TimeCaptureKPI (if present) for a single KPI value
        # Fields in that table include strings like AvgRevenuePerEvent, etc. (we won’t sum those)
        revenue_recovered = 0.0

    # ---- 3) Average Time per Event (hours) from Timeentries
    # Prefer durationseconds; otherwise try duration (minutes) if that exists in CSV-style tables
    avg_hours = 0.0
    if _field_exists(Timeentries, 'durationseconds'):
        avg_secs = (Timeentries.objects.using('intapp')
                    .aggregate(a=Avg('durationseconds'))['a'])
        avg_hours = round(float(avg_secs or 0)/3600, 2)
    elif _field_exists(Timeentries, 'duration'):
        # if duration is minutes
        avg_mins = (Timeentries.objects.using('intapp')
                    .aggregate(a=Avg('duration'))['a'])
        avg_hours = round(float(avg_mins or 0)/60, 2)

    return JsonResponse({
        "total_captured": total_captured,
        "conversion_rate": conv_rate,
        "revenue_recovered": revenue_recovered,
        "avg_time_per_event": avg_hours,
    })

# ---------- Funnel Chart ----------
def api_exec_funnel(request):
    """
    From DetailedConversionSummary table.
    """
    qs = Detailedconversionsummary.objects.using('intapp').all()[:1]
    print("##################")
    print(qs)
    if qs:
        d = qs[0]
        return JsonResponse({
            "labels": ["Captured", "Converted", "Approved/Billed"],
            "values": [d.capturedevents, d.convertedevents, d.billedevents],
        })
    return JsonResponse({"labels": [], "values": []})


# ---------- Trend Chart ----------
def api_exec_trends(request):
    qs = Monthlyconversiontrends.objects.using('intapp').values('month', 'capturedevents', 'conversions')
    labels = [q['month'] for q in qs]
    captured = [q['capturedevents'] for q in qs]
    converted = [q['conversions'] for q in qs]
    return JsonResponse({
        "labels": labels,
        "captured": captured,
        "converted": converted
    })



# ---------- Duration Buckets ----------
def api_exec_distribution(request):
    """
    Duration buckets from DurationBuckets table.
    """
    qs = Durationbuckets.objects.using('intapp').values('durationhourbucket', 'captured', 'converted')
    labels = [q['durationhourbucket'] for q in qs]
    captured = [q['captured'] for q in qs]
    converted = [q['converted'] for q in qs]
    return JsonResponse({"labels": labels, "captured": captured, "converted": converted})


# ---------- Missing Hours ----------
def api_missing_hours(request):
    qs = Missinghourstable.objects.using('intapp').values('office', 'totalhours', 'billablehours')
    offices = [q['office'] for q in qs]
    total = [q['totalhours'] for q in qs]
    billable = [q['billablehours'] for q in qs]
    return JsonResponse({"labels": offices, "total": total, "billable": billable})


# ---------- ROI Summary ----------
def api_roi_before_after(request):
    """
    ROI comparison summary based on ROI_Report table.
    Uses average or latest values for each metric.
    """
    # Get latest record
    latest = RoiReport.objects.using('intapp').order_by('-reportdate').first()
    if not latest:
        return JsonResponse({"labels": [], "before": [], "after": []})

    # You can compute 'before' vs 'after' as baseline vs current.
    # For simplicity, here 'before' is estimated (e.g., 80% of current values)
    # or you could store two rows with different reportdates.

    # labels = [
    #     "Total Hours", "Billable Hours", "Non-Billable Hours",
    #     "Billable %", "Non-Billable %", "Total Revenue", "Total Cost", "ROI %"
    # ]

    labels = [
        "Billable Hours", "Total Revenue", "Total Cost"
    ]
    after = [
        # float(latest.totalhours or 0),
        float(latest.billablehours or 0),
        # float(latest.nonbillablehours or 0),
        # float(latest.billablepercent or 0),
        # float(latest.nonbillablepercent or 0),
        float(latest.totalrevenue or 0),
        float(latest.totalcost or 0),
        # float(latest.roi_percent or 0),
    ]

    # Placeholder “before” values — you can adjust if you have old data
    before = [round(x * 0.7, 2) for x in after]  # 30% improvement baseline

    return JsonResponse({
        "labels": labels,
        "before": before,
        "after": after
    })




from django.db.models import Sum, Count, Avg, F, FloatField

def api_roi_kpis(request):
    """
    Returns ROI KPIs including:
    - total revenue (from ROI_Report)
    - total hours (from ROI_Report)
    - ROI percent (latest from ROI_Report)
    - avg revenue per event (from TimeByApplicationSummary)
    """
    roi_latest = RoiReport.objects.using('intapp').order_by('-reportdate').first()

    total_revenue = float(getattr(roi_latest, 'totalrevenue', 0) or 0)
    total_hours = float(getattr(roi_latest, 'totalhours', 0) or 0)
    roi_percent = float(getattr(roi_latest, 'roi_percent', 0) or 0)

    # Compute Avg Revenue per Event from TimeByApplicationSummary
    # formula: SUM(totalrevenue) / SUM(totalcalls)
    time_data = Timebyapplicationsummary.objects.using('intapp').aggregate(
        total_rev=Sum('totalrevenue'),
        total_calls=Sum('totalcalls'),
    )
    avg_revenue_event = 0.0
    if time_data['total_calls']:
        avg_revenue_event = round(float(time_data['total_rev'] or 0) / float(time_data['total_calls']), 2)

    return JsonResponse({
        "revenue_recovered": total_revenue,
        "hours_saved": total_hours,
        "roi_percent": roi_percent,
        "avg_revenue_event": avg_revenue_event
    })




# ---------- ROI Progress (cumulative) ----------
from datetime import datetime
from dateutil.relativedelta import relativedelta

def api_roi_progress(request):
    """
    ROI progress over the last 6 calendar months (including current month).
    """
    today = datetime.now()
    six_months_ago = today - relativedelta(months=5)  # includes current month

    qs = (RoiReportMonthly.objects.using('intapp')
          .filter(reportdate__gte=six_months_ago.replace(day=1))  # from start of month
          .values('reportdate', 'roi_percent', 'totalrevenue', 'totalcost')
          .order_by('reportdate'))

    labels = [q['reportdate'].strftime("%b %Y") if q['reportdate'] else "" for q in qs]
    roi_values = [float(q['roi_percent'] or 0) for q in qs]
    revenue_values = [float(q['totalrevenue'] or 0) for q in qs]
    cost_values = [float(q['totalcost'] or 0) for q in qs]

    return JsonResponse({
        "labels": labels,
        "roi_values": roi_values,
        "revenue_values": revenue_values,
        "cost_values": cost_values
    })




# ---------- Time by Application ----------
def api_time_by_app(request):
    """
    Returns time & revenue distribution by application from TimeByApplicationSummary table.
    """
    qs = Timebyapplicationsummary.objects.using('intapp').values(
        'application', 'totalcalls', 'totalhours', 'totalrevenue'
    )

    labels = [q['application'] for q in qs]
    total_calls = [q['totalcalls'] for q in qs]
    total_hours = [float(q['totalhours'] or 0) for q in qs]
    total_revenue = [float(q['totalrevenue'] or 0) for q in qs]

    return JsonResponse({
        "labels": labels,
        "total_calls": total_calls,
        "total_hours": total_hours,
        "total_revenue": total_revenue,
    })


# ---------- Detailed Analysis ----------
# def api_detailed_analysis(request):
#     qs = Detailedanalysis.objects.using('intapp').all()

#     # Optional practice area filter
#     practice_area = request.GET.get('practice_area')
#     if practice_area and practice_area.lower() != "all practice areas":
#         qs = qs.filter(practicearea__iexact=practice_area)

#     # Pull fields we need
#     qs = qs.values('practicearea', 'username', 'capturedevent', 'convertedevent', 'conversionrate')

#     agg = {}
#     for row in qs:
#         pa = row['practicearea'] or 'Unknown'
#         if pa not in agg:
#             agg[pa] = {'captured': 0, 'converted': 0, 'users': {}, 'sum_rate': 0.0, 'count': 0}
#         captured = row['capturedevent'] or 0
#         converted = row['convertedevent'] or 0
#         rate = float(row['conversionrate'] or 0)
#         agg[pa]['captured'] += captured
#         agg[pa]['converted'] += converted
#         agg[pa]['sum_rate'] += rate
#         agg[pa]['count'] += 1
#         agg[pa]['users'][row['username'] or '—'] = {
#             'captured': captured,
#             'converted': converted,
#             'rate': rate,
#         }

#     if not agg:
#         return JsonResponse({
#             "labels": [],
#             "captured": [],
#             "converted": [],
#             "avg_rate": [],
#             "details": {}
#         })

#     # Sort descending by captured count
#     sorted_items = sorted(agg.items(), key=lambda x: x[1]['captured'], reverse=True)

#     labels = [k for k, _ in sorted_items]
#     captured = [v['captured'] for _, v in sorted_items]
#     converted = [v['converted'] for _, v in sorted_items]
#     avg_rate = [round((v['sum_rate'] / v['count']), 1) if v['count'] else 0 for _, v in sorted_items]

#     # Preserve the sorted order in details too
#     sorted_details = {k: v for k, v in sorted_items}

#     return JsonResponse({
#         "labels": labels,
#         "captured": captured,
#         "converted": converted,
#         "avg_rate": avg_rate,
#         "details": sorted_details
#     })



from django.http import JsonResponse
from .models import Detailedanalysiswithhours


from datetime import datetime, timedelta
from django.utils.timezone import now

def api_detailed_analysis(request):
    """
    Uses the new DetailedAnalysis_WithHours table (populated by SP_DetailedAnalysis_WithHours).
    Returns aggregated data for the scatter chart and table.
    Supports date range filtering via 'date_range' (30d, 3m, 6m, ytd).
    """

    # Get filters
    practice_area = request.GET.get('practice_area')
    date_range = request.GET.get('date_range', '30d')  # default last 30 days

    qs = Detailedanalysiswithhours.objects.using('intapp')

    # --- 🗓️ Date Range Filter ---
    end_date = now()
    if date_range == '30d':
        start_date = end_date - timedelta(days=30)
    elif date_range == '3m':
        start_date = end_date - timedelta(days=90)
    elif date_range == '6m':
        start_date = end_date - timedelta(days=180)
    elif date_range == 'ytd':
        start_date = datetime(end_date.year, 1, 1, tzinfo=end_date.tzinfo)
    else:
        start_date = None

    if start_date:
        qs = qs.filter(createdon__range=[start_date, end_date])

    # --- Practice Area Filter ---
    if practice_area and practice_area.lower() != "all practice areas":
        qs = qs.filter(practicearea__iexact=practice_area)

    # --- Values ---
    qs = qs.values(
        'practicearea',
        'username',
        'capturedevent',
        'convertedevent',
        'conversionrate',
        'avgdurationhours'
    )

    agg = {}
    for row in qs:
        pa = row['practicearea'] or 'Unknown'
        if pa not in agg:
            agg[pa] = {
                'captured': 0,
                'converted': 0,
                'sum_rate': 0.0,
                'sum_hours': 0.0,
                'count': 0,
                'users': {}
            }

        captured = int(row['capturedevent'] or 0)
        converted = int(row['convertedevent'] or 0)
        rate = float(row['conversionrate'] or 0)
        hours = float(row['avgdurationhours'] or 0)
        username = row['username'] or 'Unknown'

        agg[pa]['captured'] += captured
        agg[pa]['converted'] += converted
        agg[pa]['sum_rate'] += rate
        agg[pa]['sum_hours'] += hours
        agg[pa]['count'] += 1

        users = agg[pa]['users']
        if username not in users:
            users[username] = {'captured': 0, 'converted': 0, 'rate': 0.0}
        users[username]['captured'] += captured
        users[username]['converted'] += converted
        users[username]['rate'] = rate

    # --- Sort descending by captured events ---
    sorted_items = sorted(agg.items(), key=lambda x: x[1]['captured'], reverse=True)

    labels, avg_rate, captured_list, converted_list, hours_per_event, revenue_percent = [], [], [], [], [], []
    for pa, v in sorted_items:
        cnt = v['count'] or 1
        avg_rate_pa = v['sum_rate'] / cnt
        avg_hours_pa = v['sum_hours'] / cnt
        labels.append(pa)
        avg_rate.append(round(avg_rate_pa, 2))
        captured_list.append(v['captured'])
        converted_list.append(v['converted'])
        hours_per_event.append(round(avg_hours_pa, 2))
        revenue_percent.append(round(avg_rate_pa, 2))

    sorted_details = {k: v for k, v in sorted_items}

    return JsonResponse({
        'labels': labels,
        'avg_rate': avg_rate,
        'captured': captured_list,
        'converted': converted_list,
        'hours_per_event': hours_per_event,
        'revenue_percent': revenue_percent,
        'details': sorted_details
    })




# ---------- Top Users by Captured Events ----------

from datetime import date, timedelta

def api_top_users(request):
    """
    Returns top users by captured events from the Topusers table.
    Optional query param: ?days=30 for last 30 days filter.
    """
    qs = Topusers.objects.using('intapp').all()

    # Optional filter by recent date range
    days = request.GET.get('days')
    if days:
        try:
            cutoff = date.today() - timedelta(days=int(days))
            qs = qs.filter(getdatee__gte=cutoff)
        except Exception:
            pass

    qs = qs.values('username').annotate(total=Sum('totalcount')).order_by('-total')[:10]

    labels = [q['username'] or 'Unknown' for q in qs]
    values = [q['total'] for q in qs]

    return JsonResponse({
        "labels": labels,
        "values": values
    })



from django.db.models import Count
from django.http import JsonResponse
from .models import Capturedactivitiescsvfinal   # your CapturedActivities table
from django.db import connections

def api_capture_source(request):
    """
    Returns counts of captured activities grouped by EventType name
    (joined via ActivityTypeId → EventTypeId)
    """

    # Using raw SQL join (faster for read-only analytics)
    with connections['intapp'].cursor() as cursor:
        cursor.execute("""
            SELECT et.EventType, COUNT(*) AS TotalCount
            FROM EventType et
            JOIN CapturedActivities ca
              ON et.EventTypeId = ca.ActivityTypeId
            WHERE et.Deleted = 0
            GROUP BY et.EventType
            ORDER BY COUNT(*) DESC
        """)
        rows = cursor.fetchall()

    labels = [r[0] for r in rows]
    values = [r[1] for r in rows]

    return JsonResponse({
        "labels": labels,
        "values": values
    })


from django.db.models import Sum
from django.http import JsonResponse
from .models import RoiReportMonthly

def api_roi_waterfall(request):
    """
    Returns month-wise financial impact for the Cost-Benefit Waterfall chart.
    It compares total revenue vs total cost across months and computes cumulative ROI.
    """
    qs = RoiReportMonthly.objects.using('intapp').order_by('reportdate')

    if not qs.exists():
        return JsonResponse({"labels": [], "values": []})

    labels = []
    values = []
    colors = []

    # System cost as starting point (negative)
    first_month = qs.first()
    system_cost = float(getattr(first_month, 'totalcost', 0) or 0)
    labels.append("System Cost")
    values.append(-round(system_cost / 1000, 2))   # shown in $K
    colors.append("#e74c3c")

    cumulative = -system_cost

    for row in qs:
        lbl = row.reportdate.strftime("%b %y") if row.reportdate else "N/A"
        revenue = float(row.totalrevenue or 0)
        cost = float(row.totalcost or 0)
        impact = revenue - cost
        cumulative += impact
        labels.append(lbl)
        values.append(round(impact / 1000, 2))  # convert to $K
        colors.append("#27ae60")

    # Add final cumulative “Net ROI”
    labels.append("Net ROI")
    values.append(round(cumulative / 1000, 2))
    colors.append("#2ecc71")

    return JsonResponse({
        "labels": labels,
        "values": values,
        "colors": colors
    })



