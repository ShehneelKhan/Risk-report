from django.db import models

class Capturedactivitiescsvfinal(models.Model):
    activityid = models.SmallIntegerField(db_column='ActivityId')  # Field name made lowercase.
    activitytypeid = models.SmallIntegerField(db_column='ActivityTypeId')  # Field name made lowercase.
    sourceid = models.CharField(db_column='SourceId', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    sourcesystemkey = models.CharField(db_column='SourceSystemKey', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    username = models.CharField(db_column='Username', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    duration = models.SmallIntegerField(db_column='Duration')  # Field name made lowercase.
    narrative = models.CharField(db_column='Narrative', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    activitygroup = models.CharField(db_column='ActivityGroup', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    statusid = models.SmallIntegerField(db_column='StatusId')  # Field name made lowercase.
    activitytime = models.DateTimeField(db_column='ActivityTime')  # Field name made lowercase.
    capturetime = models.DateTimeField(db_column='CaptureTime')  # Field name made lowercase.
    modifiedtime = models.DateTimeField(db_column='ModifiedTime')  # Field name made lowercase.
    deleted = models.SmallIntegerField(db_column='Deleted')  # Field name made lowercase.
    postprocessed = models.SmallIntegerField(db_column='PostProcessed')  # Field name made lowercase.
    private = models.SmallIntegerField(db_column='Private')  # Field name made lowercase.
    autocaptured = models.SmallIntegerField(db_column='AutoCaptured')  # Field name made lowercase.
    timeentryreference = models.CharField(db_column='TimeEntryReference', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    clientid = models.CharField(db_column='ClientId', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactid = models.CharField(db_column='ContactId', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hidden = models.SmallIntegerField(db_column='Hidden')  # Field name made lowercase.
    matterid = models.CharField(db_column='MatterId', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentactivityid = models.CharField(db_column='ParentActivityId', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    softclient = models.CharField(db_column='SoftClient', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CapturedActivitiescsvfinal'


class Timeentries(models.Model):
    timeentryid = models.IntegerField(db_column='TimeEntryId', blank=True, null=True)  # Field name made lowercase.
    timeentryreference = models.TextField(db_column='TimeEntryReference', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    timekeeperid = models.TextField(db_column='TimekeeperId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.
    modifydate = models.DateTimeField(db_column='ModifyDate', blank=True, null=True)  # Field name made lowercase.
    releasedate = models.DateTimeField(db_column='ReleaseDate', blank=True, null=True)  # Field name made lowercase.
    createdate = models.DateTimeField(db_column='CreateDate', blank=True, null=True)  # Field name made lowercase.
    lastmodifiedby = models.TextField(db_column='LastModifiedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdbyuser = models.TextField(db_column='CreatedByUser', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    workdate = models.DateTimeField(db_column='WorkDate', blank=True, null=True)  # Field name made lowercase.
    durationseconds = models.IntegerField(db_column='DurationSeconds', blank=True, null=True)  # Field name made lowercase.
    clientid = models.TextField(db_column='ClientId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterid = models.TextField(db_column='MatterId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    narrative = models.TextField(db_column='Narrative', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    releasable = models.BooleanField(db_column='Releasable', blank=True, null=True)  # Field name made lowercase.
    released = models.BooleanField(db_column='Released', blank=True, null=True)  # Field name made lowercase.
    locked = models.BooleanField(db_column='Locked', blank=True, null=True)  # Field name made lowercase.
    statusmessage = models.TextField(db_column='StatusMessage', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    billed = models.BooleanField(db_column='Billed', blank=True, null=True)  # Field name made lowercase.
    billing = models.BooleanField(db_column='Billing', blank=True, null=True)  # Field name made lowercase.
    createdby = models.TextField(db_column='CreatedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.TextField(db_column='UpdatedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    synced = models.BooleanField(db_column='Synced', blank=True, null=True)  # Field name made lowercase.
    modifiedaftersync = models.BooleanField(db_column='ModifiedAfterSync', blank=True, null=True)  # Field name made lowercase.
    utcoffset = models.IntegerField(db_column='Utcoffset', blank=True, null=True)  # Field name made lowercase.
    externalid = models.TextField(db_column='ExternalId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    comment = models.TextField(db_column='Comment', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    manualtime = models.IntegerField(db_column='Manualtime', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeEntries'

class Missinghourstable(models.Model):
    summaryid = models.AutoField(db_column='SummaryId', primary_key=True)  # Field name made lowercase.
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    practicearea = models.CharField(db_column='PracticeArea', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.CharField(db_column='Office', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    username = models.CharField(db_column='UserName', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    workdate = models.DateField(db_column='WorkDate', blank=True, null=True)  # Field name made lowercase.
    totalhours = models.DecimalField(db_column='TotalHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    billablehours = models.DecimalField(db_column='BillableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    nonbillablehours = models.DecimalField(db_column='NonBillableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    remaininghours = models.DecimalField(db_column='RemainingHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MissingHoursTable'


class Detailedconversionsummary(models.Model):
    summaryid = models.AutoField(db_column='SummaryId', primary_key=True)  # Field name made lowercase.
    capturedevents = models.IntegerField(db_column='CapturedEvents', blank=True, null=True)  # Field name made lowercase.
    convertedevents = models.IntegerField(db_column='ConvertedEvents', blank=True, null=True)  # Field name made lowercase.
    conversionratevalue = models.DecimalField(db_column='ConversionRateValue', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    conversionratepercent = models.CharField(db_column='ConversionRatePercent', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    billedevents = models.IntegerField(db_column='BilledEvents', blank=True, null=True)  # Field name made lowercase.
    
    class Meta:
        managed = False
        db_table = 'DetailedConversionSummary'


class Durationbuckets(models.Model):
    durationhourbucket = models.CharField(db_column='DurationHourBucket', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    captured = models.IntegerField(db_column='Captured')  # Field name made lowercase.
    converted = models.IntegerField(db_column='Converted')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DurationBuckets'


class Monthlyconversiontrends(models.Model):
    month = models.CharField(db_column='Month', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    capturedevents = models.IntegerField(db_column='CapturedEvents')  # Field name made lowercase.
    conversions = models.IntegerField(db_column='Conversions')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MonthlyConversionTrends'


class Detailedanalysis(models.Model):
    practicearea = models.CharField(db_column='PracticeArea', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    username = models.CharField(db_column='Username', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    capturedevent = models.IntegerField(db_column='CapturedEvent', blank=True, null=True)  # Field name made lowercase.
    convertedevent = models.IntegerField(db_column='ConvertedEvent', blank=True, null=True)  # Field name made lowercase.
    conversionrate = models.DecimalField(db_column='ConversionRate', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    activityid = models.IntegerField(db_column='ActivityId', blank=True, null=True)  # Field name made lowercase.
    activitytypeid = models.IntegerField(db_column='ActivityTypeId', blank=True, null=True)  # Field name made lowercase.
    duration = models.IntegerField(db_column='Duration', blank=True, null=True)  # Field name made lowercase.
    statusid = models.IntegerField(db_column='StatusId', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DetailedAnalysis'


class Detailedanalysiswithhours(models.Model):
    practicearea = models.CharField(db_column='PracticeArea', max_length=100, blank=True, null=True)
    username = models.CharField(db_column='Username', max_length=250, blank=True, null=True)
    capturedevent = models.IntegerField(db_column='CapturedEvent', blank=True, null=True)
    convertedevent = models.IntegerField(db_column='ConvertedEvent', blank=True, null=True)
    conversionrate = models.DecimalField(db_column='ConversionRate', max_digits=10, decimal_places=2, blank=True, null=True)
    avgdurationhours = models.DecimalField(db_column='AvgDurationHours', max_digits=10, decimal_places=2, blank=True, null=True)
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'DetailedAnalysis_WithHours'

        


class RoiReport(models.Model):
    reportdate = models.DateTimeField(db_column='ReportDate', primary_key=True)  # add this!
    # reportdate = models.DateTimeField(db_column='ReportDate', blank=True, null=True)  # Field name made lowercase.
    totalhours = models.DecimalField(db_column='TotalHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    billablehours = models.DecimalField(db_column='BillableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    nonbillablehours = models.DecimalField(db_column='NonBillableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    billablepercent = models.DecimalField(db_column='BillablePercent', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    nonbillablepercent = models.DecimalField(db_column='NonBillablePercent', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalrevenue = models.DecimalField(db_column='TotalRevenue', max_digits=12, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalcost = models.DecimalField(db_column='TotalCost', max_digits=12, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    roi_percent = models.DecimalField(db_column='ROI_Percent', max_digits=6, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ROI_Report'



class RoiReportMonthly(models.Model):
    reportdate = models.DateField(db_column='ReportDate', blank=True, null=True)
    totalhours = models.DecimalField(db_column='TotalHours', max_digits=10, decimal_places=2, blank=True, null=True)
    billablehours = models.DecimalField(db_column='BillableHours', max_digits=10, decimal_places=2, blank=True, null=True)
    nonbillablehours = models.DecimalField(db_column='NonBillableHours', max_digits=10, decimal_places=2, blank=True, null=True)
    billablepercent = models.DecimalField(db_column='BillablePercent', max_digits=5, decimal_places=2, blank=True, null=True)
    nonbillablepercent = models.DecimalField(db_column='NonBillablePercent', max_digits=5, decimal_places=2, blank=True, null=True)
    totalrevenue = models.DecimalField(db_column='TotalRevenue', max_digits=12, decimal_places=2, blank=True, null=True)
    totalcost = models.DecimalField(db_column='TotalCost', max_digits=12, decimal_places=2, blank=True, null=True)
    roi_percent = models.DecimalField(db_column='ROI_Percent', max_digits=6, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ROI_Report_Monthly'


class Timebyapplicationsummary(models.Model):
    summaryid = models.AutoField(db_column='SummaryId', primary_key=True)  # Field name made lowercase.
    eventtypeid = models.IntegerField(db_column='EventTypeId', blank=True, null=True)  # Field name made lowercase.
    application = models.CharField(db_column='Application', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalcalls = models.IntegerField(db_column='TotalCalls', blank=True, null=True)  # Field name made lowercase.
    totalhours = models.DecimalField(db_column='TotalHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    rateperhour = models.DecimalField(db_column='RatePerHour', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalcost = models.DecimalField(db_column='TotalCost', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalrevenue = models.DecimalField(db_column='TotalRevenue', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    avgcostpercall = models.DecimalField(db_column='AvgCostPerCall', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    costfor1000calls = models.DecimalField(db_column='CostFor1000Calls', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='CreatedDate', blank=True, null=True)  # Field name made lowercase.
    usernameshort = models.CharField(db_column='UsernameShort', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitytypeid = models.IntegerField(db_column='ActivityTypeId', blank=True, null=True)  # Field name made lowercase.
    capturetime = models.DateTimeField(db_column='CaptureTime', blank=True, null=True)  # Field name made lowercase.
    rateperuser = models.DecimalField(db_column='RatePerUser', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeByApplicationSummary'


class Topusers(models.Model):
    username = models.CharField(db_column='Username', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalcount = models.IntegerField(blank=True, null=True)
    getdatee = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Topusers'


class Timebyapplicationsummary(models.Model):
    summaryid = models.AutoField(db_column='SummaryId', primary_key=True)  # Field name made lowercase.
    eventtypeid = models.IntegerField(db_column='EventTypeId', blank=True, null=True)  # Field name made lowercase.
    application = models.CharField(db_column='Application', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalcalls = models.IntegerField(db_column='TotalCalls', blank=True, null=True)  # Field name made lowercase.
    totalhours = models.DecimalField(db_column='TotalHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    rateperhour = models.DecimalField(db_column='RatePerHour', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalcost = models.DecimalField(db_column='TotalCost', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalrevenue = models.DecimalField(db_column='TotalRevenue', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    avgcostpercall = models.DecimalField(db_column='AvgCostPerCall', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    costfor1000calls = models.DecimalField(db_column='CostFor1000Calls', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='CreatedDate', blank=True, null=True)  # Field name made lowercase.
    usernameshort = models.CharField(db_column='UsernameShort', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitytypeid = models.IntegerField(db_column='ActivityTypeId', blank=True, null=True)  # Field name made lowercase.
    capturetime = models.DateTimeField(db_column='CaptureTime', blank=True, null=True)  # Field name made lowercase.
    rateperuser = models.DecimalField(db_column='RatePerUser', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeByApplicationSummary'