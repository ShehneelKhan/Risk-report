# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Activities(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    activity_id = models.IntegerField(db_column='Activity_Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    user_id = models.CharField(db_column='User_Id', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stateid = models.CharField(db_column='StateId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitytype = models.CharField(db_column='ActivityType', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    message = models.TextField(db_column='Message', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    stateactivityinstanceid = models.CharField(db_column='StateActivityInstanceId', max_length=36, blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Activities'


class Activityintervals(models.Model):
    activityid = models.IntegerField(db_column='ActivityId', blank=True, null=True)  # Field name made lowercase.
    intervalid = models.IntegerField(db_column='IntervalId', blank=True, null=True)  # Field name made lowercase.
    starttime = models.DateTimeField(db_column='startTime', blank=True, null=True)  # Field name made lowercase.
    endtime = models.DateTimeField(db_column='endTime', blank=True, null=True)  # Field name made lowercase.
    hidden = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ActivityIntervals'


class AuditLogs(models.Model):
    auditid = models.AutoField(db_column='AuditId')  # Field name made lowercase.
    sp_name = models.CharField(db_column='SP_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    tablename = models.CharField(db_column='TableName', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    total_record = models.IntegerField(db_column='Total_Record')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    detail = models.TextField(db_column='Detail', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    user_name = models.CharField(db_column='User_Name', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    auditdate = models.DateTimeField(db_column='AuditDate')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Audit_Logs'


class Averagetimetocompleterequets(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    laststateexitedon = models.DateTimeField(db_column='LastStateExitedOn', blank=True, null=True)  # Field name made lowercase.
    parent_request_id = models.IntegerField(db_column='Parent_Request_Id', blank=True, null=True)  # Field name made lowercase.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    averagetimetocomplete = models.DecimalField(db_column='AverageTimeToComplete', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    search_counts = models.IntegerField(db_column='Search_Counts', blank=True, null=True)  # Field name made lowercase.
    teamname = models.CharField(db_column='TeamName', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custome_requestid = models.CharField(db_column='Custome_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'AverageTimeToCompleteRequets'


class Capturecomparisonkpi(models.Model):
    kpiid = models.AutoField(db_column='KPIId', primary_key=True)  # Field name made lowercase.
    capturestage = models.CharField(db_column='CaptureStage', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hours = models.DecimalField(db_column='Hours', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    revenue = models.DecimalField(db_column='Revenue', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CaptureComparisonKPI'


class Capturefunnelsummary(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    stagename = models.CharField(db_column='StageName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalcount = models.IntegerField(db_column='TotalCount', blank=True, null=True)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CaptureFunnelSummary'


class Capturekpis(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    totalcapturedevents = models.CharField(db_column='TotalCapturedEvents', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    conversionrate = models.CharField(db_column='ConversionRate', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    revenuerecovered = models.CharField(db_column='RevenueRecovered', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    avgtimeperevent = models.CharField(db_column='AvgTimePerEvent', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CaptureKPIs'


class Capturerevenuekpiresults(models.Model):
    kpiid = models.AutoField(db_column='KPIId', primary_key=True)  # Field name made lowercase.
    rundate = models.DateTimeField(db_column='RunDate', blank=True, null=True)  # Field name made lowercase.
    manualhours = models.DecimalField(db_column='ManualHours', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    recoveredhours = models.DecimalField(db_column='RecoveredHours', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    beforecapturerevenue = models.DecimalField(db_column='BeforeCaptureRevenue', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    aftercapturerevenue = models.DecimalField(db_column='AfterCaptureRevenue', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    revenuerecovered = models.DecimalField(db_column='RevenueRecovered', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    roi_percent = models.DecimalField(db_column='ROI_Percent', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CaptureRevenueKPIResults'


class Capturedactivities(models.Model):
    activityid = models.IntegerField(db_column='ActivityId', blank=True, null=True)  # Field name made lowercase.
    activitytypeid = models.IntegerField(db_column='ActivityTypeId', blank=True, null=True)  # Field name made lowercase.
    sourceid = models.TextField(db_column='SourceId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    sourcesystemkey = models.TextField(db_column='SourceSystemKey', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    username = models.TextField(db_column='Username', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    duration = models.IntegerField(db_column='Duration', blank=True, null=True)  # Field name made lowercase.
    narrative = models.TextField(db_column='Narrative', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitygroup = models.TextField(db_column='ActivityGroup', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statusid = models.IntegerField(db_column='StatusId', blank=True, null=True)  # Field name made lowercase.
    activitytime = models.DateTimeField(db_column='ActivityTime', blank=True, null=True)  # Field name made lowercase.
    capturetime = models.DateTimeField(db_column='CaptureTime', blank=True, null=True)  # Field name made lowercase.
    modifiedtime = models.DateTimeField(db_column='ModifiedTime', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.
    postprocessed = models.BooleanField(db_column='PostProcessed', blank=True, null=True)  # Field name made lowercase.
    private = models.BooleanField(db_column='Private', blank=True, null=True)  # Field name made lowercase.
    autocaptured = models.BooleanField(db_column='AutoCaptured', blank=True, null=True)  # Field name made lowercase.
    timeentryreference = models.TextField(db_column='timeEntryReference', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientid = models.TextField(db_column='clientId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactid = models.TextField(db_column='contactId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hidden = models.BooleanField(blank=True, null=True)
    matterid = models.TextField(db_column='matterId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentactivityid = models.TextField(db_column='parentActivityId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    softclient = models.TextField(db_column='softClient', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CapturedActivities'


class Capturedactivitiescsv(models.Model):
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
    practicearea = models.CharField(db_column='PracticeArea', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CapturedActivitiesCSV'


class Capturedactivitiesreport(models.Model):
    reportid = models.AutoField(db_column='ReportId', primary_key=True)  # Field name made lowercase.
    reportdate = models.DateTimeField(db_column='ReportDate', blank=True, null=True)  # Field name made lowercase.
    capturedcount = models.IntegerField(db_column='CapturedCount', blank=True, null=True)  # Field name made lowercase.
    convertedcount = models.IntegerField(db_column='ConvertedCount', blank=True, null=True)  # Field name made lowercase.
    manualcount = models.IntegerField(db_column='ManualCount', blank=True, null=True)  # Field name made lowercase.
    totaltimeentries = models.IntegerField(db_column='TotalTimeEntries', blank=True, null=True)  # Field name made lowercase.
    avgdurationhours = models.DecimalField(db_column='AvgDurationHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    convertedrevenueusd = models.DecimalField(db_column='ConvertedRevenueUSD', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    username = models.CharField(db_column='Username', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalcount = models.IntegerField(blank=True, null=True)
    getdatee = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'CapturedActivitiesReport'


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


class Clientapproveddeclined(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalduration = models.CharField(db_column='TotalDuration', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_description = models.TextField(db_column='Matter_Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitytype = models.CharField(db_column='ActivityType', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approved_decline_by = models.CharField(db_column='Approved/Decline By', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    approval_decline_reason = models.TextField(db_column='Approval/Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_approved_decline_on = models.DateTimeField(db_column='Client Approved/Decline on', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    conflicts_review_decline_reason = models.TextField(db_column='Conflicts Review Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    compliance_review_decline_reason = models.TextField(db_column='Compliance Review Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    cra_decline_reason = models.TextField(db_column='CRA Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    chra_decline_reason = models.TextField(db_column='CHRA Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    clientopenedon = models.DateTimeField(db_column='ClientOpenedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ClientApprovedDeclined'


class Clientdetails(models.Model):
    clientsystemid = models.IntegerField(db_column='ClientSystemId', blank=True, null=True)  # Field name made lowercase.
    clientid = models.TextField(db_column='ClientId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.TextField(db_column='ClientName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientdescription = models.TextField(db_column='ClientDescription', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientclosedate = models.TextField(db_column='ClientCloseDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientcreatedate = models.TextField(db_column='ClientCreateDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientlastamlcheckdate = models.TextField(db_column='ClientLastAMLCheckDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientlastbilldate = models.TextField(db_column='ClientLastBillDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientlastduediligencedate = models.TextField(db_column='ClientLastDueDiligenceDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientlastwipdate = models.TextField(db_column='ClientLastWIPDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientopendate = models.TextField(db_column='ClientOpenDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientindustry = models.TextField(db_column='ClientIndustry', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientoffice = models.TextField(db_column='ClientOffice', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienttotalar = models.DecimalField(db_column='ClientTotalAR', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    clienttotalwip = models.DecimalField(db_column='ClientTotalWIP', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    clientstatusid = models.TextField(db_column='ClientStatusId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientstatusname = models.TextField(db_column='ClientStatusName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienthighcommitteeresponse = models.TextField(db_column='ClientHighCommitteeResponse', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienthighcompliancecommittee = models.TextField(db_column='ClientHighComplianceCommittee', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienthighconclusion = models.TextField(db_column='ClientHighConclusion', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienthighdeclinereasondetail = models.TextField(db_column='ClientHighDeclineReasonDetail', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienthighriskjurcomments = models.TextField(db_column='ClientHighRiskJurComments', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientlastamldate = models.TextField(db_column='ClientLastAMLDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientlinkedtohighriskjurisdiction = models.TextField(db_column='ClientLinkedToHighRiskJurisdiction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientnextamldate = models.TextField(db_column='ClientNextAMLDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientongoingmonitoringdate = models.TextField(db_column='ClientOngoingMonitoringDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientopentkpr = models.TextField(db_column='ClientOpenTkpr', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientoverviewclientriskratingorrisk = models.TextField(db_column='ClientOverviewClientRiskRatingOrRisk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientoverviewclientriskrevision = models.TextField(db_column='ClientOverviewClientRiskRevision', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientoverviewhighriskreview = models.TextField(db_column='ClientOverviewHighRiskReview', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientoverviewincreasedrisk = models.TextField(db_column='ClientOverviewIncreasedRisk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientoverviewincreasedriskcomments = models.TextField(db_column='ClientOverviewIncreasedRiskComments', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientpubliclycriticisedforpooresg = models.TextField(db_column='ClientPubliclyCriticisedForPoorESG', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientprovidedproofsourceofwealth = models.TextField(db_column='ClientProvidedProofSourceOfWealth', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientrisklevel = models.TextField(db_column='ClientRiskLevel', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientcrp1 = models.TextField(db_column='ClientCRP1', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientcrp2 = models.TextField(db_column='ClientCRP2', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientcrp3 = models.TextField(db_column='ClientCRP3', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienttotalbilled = models.DecimalField(db_column='ClientTotalBilled', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    clientassociatedpeps = models.TextField(db_column='ClientAssociatedPEPs', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientbusinessstructure = models.TextField(db_column='ClientBusinessStructure', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientcountry = models.TextField(db_column='ClientCountry', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienthighriskjurisdictions = models.TextField(db_column='ClientHighRiskJurisdictions', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientdocumentrenewalexpirydate = models.TextField(db_column='ClientDocumentRenewalExpiryDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientriskassessmentsummary = models.TextField(db_column='ClientRiskAssessmentSummary', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienthighriskreviewconclusion = models.TextField(db_column='ClientHighRiskReviewConclusion', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custome_requestid = models.CharField(db_column='Custome_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dateoflastriskassessment = models.DateField(db_column='DateOfLastRiskAssessment', blank=True, null=True)  # Field name made lowercase.
    ongoingdate = models.TextField(db_column='OngoingDate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ClientDetails'


class Clientmatter(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby_name = models.CharField(db_column='LastActionBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_office = models.CharField(db_column='Request Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    request_department = models.CharField(db_column='Request Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_description = models.TextField(db_column='Matter_Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_status = models.CharField(db_column='Matter Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    total_wip = models.DecimalField(db_column='Total WIP', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    last_wip_date = models.DateTimeField(db_column='Last WIP Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_office = models.CharField(db_column='Matter Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_department = models.CharField(db_column='Matter Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_practice_area = models.CharField(db_column='Matter Practice Area', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_opening_date = models.DateTimeField(db_column='Matter Opening Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_opened_date = models.DateTimeField(db_column='Client Opened Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hidden_client_risk_rating = models.TextField(db_column='Hidden Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating = models.TextField(db_column='Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_client_risk_rating = models.TextField(db_column='Overview Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_client_risk_rating = models.TextField(db_column='High Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating_details = models.TextField(db_column='Client Risk Rating Details', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_matter_risk_rating = models.TextField(db_column='Overview Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_matter_risk_rating = models.TextField(db_column='High Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_risk_rating = models.TextField(db_column='Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_structure = models.TextField(db_column='Client Structure', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_country = models.TextField(db_column='Client Country', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    date_of_last_risk_assessment = models.DateField(db_column='Date of last risk assessment', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    document_renewal_expiry_date = models.TextField(db_column='Document renewal/expiry date', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    has_the_client_embedded_esg_field = models.TextField(db_column='Has the client embedded ESG?', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    has_the_client_been_publicly_criticised_for_its_esg_practices_field = models.TextField(db_column='Has the client been publicly criticised for its ESG practices?', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    total_billed = models.IntegerField(db_column='Total Billed', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ongoing_monitoring_date = models.TextField(db_column='Ongoing Monitoring Date', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    total_ar = models.DecimalField(db_column='Total AR', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'ClientMatter'


class Clientmatterpepdetails(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    full_name = models.TextField(db_column='Full Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    nationality_of_the_directors_stakeholders = models.TextField(db_column='Nationality of the Directors, Stakeholders', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    authorised_signatories_individuals_field = models.TextField(db_column='Authorised Signatories (Individuals)', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    association = models.TextField(db_column='Association', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    type = models.TextField(db_column='Type', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ubo = models.TextField(db_column='UBO', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pep = models.TextField(db_column='PEP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ClientMatterPEPDetails'


class Clientpepdetails(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    full_name = models.TextField(db_column='Full Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    pepnationality = models.TextField(db_column='PEPNationality', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pep_association = models.TextField(db_column='PEP_Association', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pep_role = models.TextField(db_column='PEP_Role', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    detailsofroleofpep = models.TextField(db_column='DetailsOfRoleOfPEP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pep_jurisdiction = models.TextField(db_column='PEP_Jurisdiction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custom_requestid = models.CharField(db_column='Custom_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ClientPEPdetails'


class Clientstatuses(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    includeinterms = models.BooleanField(db_column='IncludeInTerms', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ClientStatuses'


class Clientstructure(models.Model):
    clientid = models.CharField(db_column='ClientId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    openedon = models.DateTimeField(db_column='OpenedOn', blank=True, null=True)  # Field name made lowercase.
    client_structure = models.TextField(db_column='Client Structure', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating = models.TextField(db_column='Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matterid = models.CharField(db_column='MatterId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_office = models.CharField(db_column='Client Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_country = models.TextField(db_column='Client Country', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_status = models.CharField(db_column='Matter Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_office = models.CharField(db_column='Matter Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_practice_area = models.CharField(db_column='Matter Practice Area', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_opening_date = models.DateTimeField(db_column='Matter Opening Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_opened_date = models.DateTimeField(db_column='Client Opened Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    document_renewal_expiry_date = models.TextField(db_column='Document renewal/Expiry Date', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_risk_rating = models.TextField(db_column='Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientongoingmonitoringdate = models.DateTimeField(db_column='ClientOngoingMonitoringDate', blank=True, null=True)  # Field name made lowercase.
    custome_requestid = models.CharField(db_column='Custome_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ClientStructure'


class ClientAddresses(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    clientid = models.CharField(db_column='ClientId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    addressid = models.CharField(db_column='AddressId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    addresstype = models.TextField(db_column='AddressType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    city = models.TextField(db_column='City', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactname = models.CharField(db_column='ContactName', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    fax = models.CharField(db_column='Fax', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    remoteid = models.CharField(db_column='RemoteId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    state = models.CharField(db_column='State', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    streetaddress = models.TextField(db_column='StreetAddress', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.TextField(db_column='WebSite', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    zipcode = models.TextField(db_column='ZipCode', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Client_Addresses'


class ClientKpiTable(models.Model):
    clientid = models.TextField(db_column='ClientId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField(db_column='Status', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalwip = models.DecimalField(db_column='TotalWIP', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    office_name = models.TextField(db_column='Office_Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    industry = models.TextField(db_column='Industry', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    openedon = models.DateField(db_column='OpenedOn', blank=True, null=True)  # Field name made lowercase.
    field_name = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    risk = models.TextField(db_column='Risk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitytype = models.TextField(db_column='ActivityType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_id = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    associatedpeps = models.TextField(db_column='AssociatedPEPs', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    associatedpepsanswer = models.TextField(db_column='AssociatedPEPsAnswer', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    businessstructure = models.TextField(db_column='BusinessStructure', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Client_KPI_Table'


class ClientMatterRequestPep(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby_name = models.CharField(db_column='LastActionBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_office = models.CharField(db_column='Request Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    request_department = models.CharField(db_column='Request Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_description = models.TextField(db_column='Matter_Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_status = models.CharField(db_column='Matter Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    total_wip = models.DecimalField(db_column='Total WIP', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    last_wip_date = models.DateTimeField(db_column='Last WIP Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_office = models.CharField(db_column='Matter Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_department = models.CharField(db_column='Matter Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_practice_area = models.CharField(db_column='Matter Practice Area', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_opening_date = models.DateTimeField(db_column='Matter Opening Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_opened_date = models.DateTimeField(db_column='Client Opened Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hidden_client_risk_rating = models.TextField(db_column='Hidden Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating = models.TextField(db_column='Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_client_risk_rating = models.TextField(db_column='Overview Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_client_risk_rating = models.TextField(db_column='High Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating_details = models.TextField(db_column='Client Risk Rating Details', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_matter_risk_rating = models.TextField(db_column='Overview Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_matter_risk_rating = models.TextField(db_column='High Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_risk_rating = models.TextField(db_column='Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_structure = models.TextField(db_column='Client Structure', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_country = models.TextField(db_column='Client Country', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    date_of_last_risk_assessment = models.DateTimeField(db_column='Date of last risk assessment', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    document_renewal_expiry_date = models.TextField(db_column='Document renewal/expiry date', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    is_the_client_or_any_party_associated_to_the_client_a_pep_field = models.TextField(db_column='Is the client or any party associated to the client a PEP?', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    is_the_client_or_any_party_connected_to_the_matter_a_pep_field = models.TextField(db_column='Is the client or any party connected to the matter a PEP?', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    total_billed = models.IntegerField(db_column='Total Billed', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ongoing_monitoring_date = models.TextField(db_column='Ongoing Monitoring Date', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    total_ar = models.DecimalField(db_column='Total AR', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'Client_Matter_Request_PEP'


class ClientRelationships(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    clientsrelationship_id = models.CharField(db_column='ClientsRelationship_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    client_id = models.CharField(db_column='Client_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    relationship_id = models.IntegerField(db_column='Relationship_Id', blank=True, null=True)  # Field name made lowercase.
    affiliationtype = models.TextField(db_column='AffiliationType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    comment = models.TextField(db_column='Comment', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.TextField(db_column='CreatedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedby = models.TextField(db_column='ModifiedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    relatedentityid = models.TextField(db_column='RelatedEntityId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relatedentitytype = models.TextField(db_column='RelatedEntityType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relatedparententityid = models.TextField(db_column='RelatedParentEntityId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relationshipstatus = models.TextField(db_column='RelationshipStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relationshiptype = models.TextField(db_column='RelationshipType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relationshiptypes = models.CharField(db_column='RelationshipTypes', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    partyid = models.TextField(db_column='PartyId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    partytype = models.TextField(db_column='PartyType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.TextField(db_column='Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Client_Relationships'


class Clients(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    clientid = models.CharField(db_column='ClientId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.CharField(db_column='WebSite', max_length=512, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalwip = models.DecimalField(db_column='TotalWIP', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    totalar = models.DecimalField(db_column='TotalAR', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    lastbilldate = models.DateTimeField(db_column='LastBillDate', blank=True, null=True)  # Field name made lowercase.
    lastwipdate = models.DateTimeField(db_column='LastWIPDate', blank=True, null=True)  # Field name made lowercase.
    closedon = models.DateTimeField(db_column='ClosedOn', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    openedon = models.DateTimeField(db_column='OpenedOn', blank=True, null=True)  # Field name made lowercase.
    customfieldsxml = models.IntegerField(db_column='CustomFieldsXml', blank=True, null=True)  # Field name made lowercase.
    status_id = models.CharField(db_column='Status_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contact_id = models.IntegerField(db_column='Contact_Id', blank=True, null=True)  # Field name made lowercase.
    currencyisocode_id = models.CharField(db_column='CurrencyISOCode_Id', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    industrycode_id = models.CharField(db_column='IndustryCode_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office_id = models.CharField(db_column='Office_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    party_id = models.CharField(db_column='Party_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    indexstatus = models.IntegerField(db_column='IndexStatus', blank=True, null=True)  # Field name made lowercase.
    defaultsecurity = models.TextField(db_column='DefaultSecurity', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    indexeddata = models.TextField(db_column='IndexedData', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clearancesummary = models.TextField(db_column='ClearanceSummary', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    selfclearancesummary = models.BooleanField(db_column='SelfClearanceSummary', blank=True, null=True)  # Field name made lowercase.
    tobmemo = models.TextField(db_column='ToBMemo', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastduediligencedate = models.DateTimeField(db_column='LastDueDiligenceDate', blank=True, null=True)  # Field name made lowercase.
    lastamlcheckdate = models.DateTimeField(db_column='LastAMLCheckDate', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    office_name = models.TextField(db_column='Office_Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    industry_name = models.TextField(db_column='Industry_Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Clients'


class Comments(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    component_id = models.IntegerField(db_column='Component_Id', blank=True, null=True)  # Field name made lowercase.
    author_id = models.IntegerField(db_column='Author_Id', blank=True, null=True)  # Field name made lowercase.
    section = models.CharField(db_column='Section', max_length=512, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    message = models.TextField(db_column='Message', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    confidential = models.BooleanField(db_column='Confidential', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    rootcomponent_id = models.IntegerField(db_column='RootComponent_Id', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    modifiedby_id = models.IntegerField(db_column='ModifiedBy_Id', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Comments'


class ConflictDashboard(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    request_type = models.CharField(db_column='Request Type', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    request_name = models.CharField(db_column='Request Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    created_on = models.DateTimeField(db_column='Created On', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    request_created_by = models.CharField(db_column='Request Created By', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    requested_by = models.CharField(db_column='Requested By', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    current_status = models.CharField(db_column='Current Status', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    progressstatus = models.CharField(db_column='ProgressStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    monthname = models.CharField(db_column='MONTHNAME', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.CharField(db_column='Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    department = models.CharField(db_column='Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_recieved_by_conflict_team = models.IntegerField(db_column='Request Recieved By Conflict Team', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    request_processed_by_conflict_team = models.IntegerField(db_column='Request Processed By Conflict Team', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    team_name = models.CharField(db_column='Team Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'Conflict_Dashboard'


class ConflictSearchRequestMapping(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    searches_id = models.IntegerField(db_column='Searches_Id')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Conflict_Search_Request_Mapping'


class Conflictsaffiliationtypes(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ConflictsAffiliationTypes'


class Conflictsrelationshiptypes(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ConflictsRelationshipTypes'


class Conflictssearchstatuses(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    indexed = models.BooleanField(db_column='Indexed', blank=True, null=True)  # Field name made lowercase.
    completed = models.BooleanField(db_column='Completed', blank=True, null=True)  # Field name made lowercase.
    partiescreated = models.BooleanField(db_column='PartiesCreated', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ConflictsSearchStatuses'


class Conflictssearchtypes(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active')  # Field name made lowercase.
    informal = models.BooleanField(db_column='Informal')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ConflictsSearchTypes'


class Conflictssearches(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    search_id = models.IntegerField(db_column='Search_Id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    confidential = models.BooleanField(db_column='Confidential', blank=True, null=True)  # Field name made lowercase.
    lastsearchedon = models.DateTimeField(db_column='LastSearchedOn', blank=True, null=True)  # Field name made lowercase.
    runningsearchstartedon = models.DateTimeField(db_column='RunningSearchStartedOn', blank=True, null=True)  # Field name made lowercase.
    searchtype_id = models.IntegerField(db_column='SearchType_Id', blank=True, null=True)  # Field name made lowercase.
    practicearea_id = models.IntegerField(db_column='PracticeArea_Id', blank=True, null=True)  # Field name made lowercase.
    department_id = models.IntegerField(db_column='Department_Id', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby_id = models.IntegerField(db_column='CreatedBy_Id', blank=True, null=True)  # Field name made lowercase.
    createdfor_id = models.IntegerField(db_column='CreatedFor_Id', blank=True, null=True)  # Field name made lowercase.
    delegate_id = models.IntegerField(db_column='Delegate_Id', blank=True, null=True)  # Field name made lowercase.
    owner_id = models.TextField(db_column='Owner_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    environment = models.CharField(db_column='Environment', max_length=32, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status_id = models.IntegerField(db_column='Status_Id', blank=True, null=True)  # Field name made lowercase.
    indexeddata = models.TextField(db_column='IndexedData', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    indexstatus = models.IntegerField(db_column='IndexStatus', blank=True, null=True)  # Field name made lowercase.
    modifiedby = models.IntegerField(db_column='ModifiedBy', blank=True, null=True)  # Field name made lowercase.
    searchedby = models.IntegerField(db_column='SearchedBy', blank=True, null=True)  # Field name made lowercase.
    office_id = models.IntegerField(db_column='Office_Id', blank=True, null=True)  # Field name made lowercase.
    warninglevel_id = models.IntegerField(db_column='WarningLevel_Id', blank=True, null=True)  # Field name made lowercase.
    informal = models.BooleanField(db_column='Informal', blank=True, null=True)  # Field name made lowercase.
    clearancesummary = models.TextField(db_column='ClearanceSummary', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentsearchid = models.IntegerField(db_column='ParentSearchId', blank=True, null=True)  # Field name made lowercase.
    divided = models.BooleanField(db_column='Divided', blank=True, null=True)  # Field name made lowercase.
    statusmodifiedactivity_id = models.IntegerField(db_column='StatusModifiedActivity_Id', blank=True, null=True)  # Field name made lowercase.
    userpreferences = models.TextField(db_column='UserPreferences', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isarchived = models.BooleanField(db_column='IsArchived', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ConflictsSearches'


class Conflictsturnaround(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    fast_track_yes_no_field = models.TextField(db_column='Fast track(Yes/No)', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    client_country = models.TextField(db_column='Client Country', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    entereddate = models.DateTimeField(db_column='EnteredDate', blank=True, null=True)  # Field name made lowercase.
    exiteddate = models.DateTimeField(db_column='ExitedDate', blank=True, null=True)  # Field name made lowercase.
    totalduration = models.CharField(db_column='TotalDuration', max_length=72, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ncnm = models.CharField(db_column='NCNM', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ecnm = models.CharField(db_column='ECNM', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    adhoc = models.CharField(db_column='Adhoc', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_maintenance = models.CharField(db_column='Matter Maintenance', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    laststateexitedon = models.DateTimeField(db_column='LastStateExitedOn', blank=True, null=True)  # Field name made lowercase.
    finishedtime = models.IntegerField(db_column='FinishedTime', blank=True, null=True)  # Field name made lowercase.
    totaldurationhours = models.DecimalField(db_column='TotalDurationHours', max_digits=25, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    custom_requestid = models.CharField(db_column='Custom_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ConflictsTurnAround'


class ConflictsAffiliationRelationshipMapping(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    affiliationkey = models.CharField(db_column='AffiliationKey', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    relationshipkey = models.CharField(db_column='RelationshipKey', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Conflicts_Affiliation_Relationship_Mapping'


class Countries(models.Model):
    code = models.CharField(db_column='Code', max_length=2, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    iso3code = models.CharField(db_column='ISO3Code', max_length=3, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    numericcode = models.IntegerField(db_column='NumericCode', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dnbcode = models.IntegerField(db_column='DNBCode', blank=True, null=True)  # Field name made lowercase.
    currencycode = models.CharField(db_column='CurrencyCode', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    aventioncode = models.IntegerField(db_column='AventionCode', blank=True, null=True)  # Field name made lowercase.
    aventioncountryidv1 = models.CharField(db_column='AventionCountryIdV1', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Countries'


class Currencyisocodes(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    symbol = models.CharField(db_column='Symbol', max_length=8, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CurrencyISOCodes'


class CustomfieldsCapactivities(models.Model):
    activityid = models.IntegerField(db_column='ActivityId', blank=True, null=True)  # Field name made lowercase.
    cf1 = models.TextField(db_column='CF1', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf2 = models.TextField(db_column='CF2', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf3 = models.TextField(db_column='CF3', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf4 = models.TextField(db_column='CF4', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf5 = models.TextField(db_column='CF5', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf6 = models.TextField(db_column='CF6', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf7 = models.TextField(db_column='CF7', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf8 = models.TextField(db_column='CF8', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf9 = models.TextField(db_column='CF9', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cf10 = models.TextField(db_column='CF10', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CustomFields_CapActivities'


class CustomClients(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    client_id = models.CharField(db_column='Client_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    field_name = models.CharField(db_column='Field_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    keys = models.TextField(db_column='Keys', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    value = models.TextField(db_column='Value', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Custom_Clients'


class CustomMatter(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    matter_id = models.CharField(db_column='Matter_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    field_name = models.CharField(db_column='Field_Name', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    keys = models.TextField(db_column='Keys', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    value = models.TextField(db_column='Value', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    client_id = models.CharField(db_column='Client_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Custom_Matter'


class CustomParties(models.Model):
    pk = models.CompositePrimaryKey('Party_Id', 'Field_Name')
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    party_id = models.CharField(db_column='Party_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    field_name = models.CharField(db_column='Field_Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    keys = models.TextField(db_column='Keys', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    value = models.TextField(db_column='Value', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Custom_Parties'


class CustomRequests(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    field_name = models.CharField(db_column='Field_Name', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    keys = models.TextField(db_column='Keys', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    value = models.TextField(db_column='Value', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Custom_Requests'


class Customers(models.Model):
    customerid = models.IntegerField(db_column='CustomerID', primary_key=True)  # Field name made lowercase.
    customername = models.CharField(db_column='CustomerName', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    city = models.CharField(db_column='City', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Customers'


class DashboardAllkpis(models.Model):
    kpiid = models.AutoField(db_column='KPIId', primary_key=True)  # Field name made lowercase.
    totalcaptured = models.IntegerField(db_column='TotalCaptured', blank=True, null=True)  # Field name made lowercase.
    withtimecards = models.IntegerField(db_column='WithTimeCards', blank=True, null=True)  # Field name made lowercase.
    approvedbilled = models.IntegerField(db_column='ApprovedBilled', blank=True, null=True)  # Field name made lowercase.
    month = models.CharField(db_column='Month', max_length=7, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    capturedevents = models.IntegerField(db_column='CapturedEvents', blank=True, null=True)  # Field name made lowercase.
    conversions = models.IntegerField(db_column='Conversions', blank=True, null=True)  # Field name made lowercase.
    username = models.CharField(db_column='Username', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    usercapturedevents = models.IntegerField(db_column='UserCapturedEvents', blank=True, null=True)  # Field name made lowercase.
    durationbucket = models.CharField(db_column='DurationBucket', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    captured = models.IntegerField(db_column='Captured', blank=True, null=True)  # Field name made lowercase.
    converted = models.IntegerField(db_column='Converted', blank=True, null=True)  # Field name made lowercase.
    category = models.CharField(db_column='Category', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Dashboard_AllKPIs'


class DashboardDurationbuckets(models.Model):
    durationbucket = models.CharField(db_column='DurationBucket', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    captured = models.IntegerField(db_column='Captured')  # Field name made lowercase.
    converted = models.IntegerField(db_column='Converted')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Dashboard_DurationBuckets'


class DatabaseNames(models.Model):
    id = models.IntegerField(db_column='ID')  # Field name made lowercase.
    database_name = models.TextField(db_column='Database_Name', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Database_Names'


class Departments(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    cdskey = models.CharField(db_column='CdsKey', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Departments'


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


class Detailedconversionsummary(models.Model):
    summaryid = models.AutoField(db_column='SummaryId', primary_key=True)  # Field name made lowercase.
    capturedevents = models.IntegerField(db_column='CapturedEvents', blank=True, null=True)  # Field name made lowercase.
    convertedevents = models.IntegerField(db_column='ConvertedEvents', blank=True, null=True)  # Field name made lowercase.
    conversionratevalue = models.DecimalField(db_column='ConversionRateValue', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    conversionratepercent = models.CharField(db_column='ConversionRatePercent', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DetailedConversionSummary'


class DirecotrsShareholdersEquivalentofclient(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    full_name = models.TextField(db_column='Full Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    nationality_of_the_directors_stakeholders = models.TextField(db_column='Nationality of the Directors, Stakeholders', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    authorised_signatories_individuals_field = models.TextField(db_column='Authorised Signatories (Individuals)', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    association = models.TextField(db_column='Association', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    type = models.TextField(db_column='Type', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ubo = models.TextField(db_column='UBO', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pep = models.TextField(db_column='PEP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    shareholdingpercentage = models.TextField(db_column='ShareholdingPercentage', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address = models.TextField(db_column='Address', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dob = models.TextField(db_column='DOB', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    identification = models.TextField(db_column='Identification', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    identificationreason = models.TextField(db_column='IdentificationReason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    md_partiesgridaffiliation = models.TextField(db_column='MD_PartiesGridAffiliation', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    md_partiesgridexistingname = models.TextField(db_column='MD_PartiesGridExistingName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    md_partiesgridisexisting = models.TextField(db_column='MD_PartiesGridIsExisting', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    md_partiesgridnewname = models.TextField(db_column='MD_PartiesGridNewName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    md_partiesgridrelationship = models.TextField(db_column='MD_PartiesGridRelationship', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    md_partiesgridtype = models.TextField(db_column='MD_PartiesGridType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    notes = models.TextField(db_column='Notes', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Direcotrs_Shareholders_EquivalentOfClient'


class DummytableSheet1(models.Model):
    originalname = models.CharField(db_column='OriginalName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dummyname = models.CharField(db_column='Dummyname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DummyTable - Sheet1'


class DummytableUsers(models.Model):
    originalname = models.TextField(db_column='OriginalName', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dummyname = models.TextField(db_column='Dummyname', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DummyTable - Users'


class Dummyoffice(models.Model):
    uaename = models.CharField(db_column='UAEname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ukname = models.CharField(db_column='UKname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Dummyoffice'


class DummyofficeSheet1(models.Model):
    uaename = models.CharField(db_column='UAEname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ukname = models.CharField(db_column='UKname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office_name = models.CharField(db_column='Office Name', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'Dummyoffice - Sheet1'


class DummyofficeFinal(models.Model):
    uaename = models.CharField(db_column='UAEname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ukname = models.CharField(db_column='UKname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office_name = models.CharField(db_column='Office Name', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    country = models.CharField(db_column='Country', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Dummyoffice_final'


class Durationbuckets(models.Model):
    durationhourbucket = models.CharField(db_column='DurationHourBucket', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    captured = models.IntegerField(db_column='Captured')  # Field name made lowercase.
    converted = models.IntegerField(db_column='Converted')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DurationBuckets'


class Entriesintervals(models.Model):
    timeentryid = models.IntegerField(db_column='TimeEntryId', blank=True, null=True)  # Field name made lowercase.
    start = models.DateTimeField(blank=True, null=True)
    stop = models.DateTimeField(blank=True, null=True)
    manualtime = models.IntegerField(db_column='Manualtime', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'EntriesIntervals'


class Entriesusercodereferences(models.Model):
    timeentryid = models.IntegerField(db_column='TimeEntryId', blank=True, null=True)  # Field name made lowercase.
    index = models.IntegerField(blank=True, null=True)
    id = models.TextField(db_column='Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'EntriesUserCodeReferences'


class Eventtype(models.Model):
    eventtypeid = models.IntegerField(db_column='EventTypeId', blank=True, null=True)  # Field name made lowercase.
    eventtype = models.TextField(db_column='EventType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    defaultthreshold = models.IntegerField(db_column='DefaultThreshold', blank=True, null=True)  # Field name made lowercase.
    eventtypeproperty1defaultvalue = models.BooleanField(db_column='EventTypeProperty1DefaultValue', blank=True, null=True)  # Field name made lowercase.
    eventtypeproperty2defaultvalue = models.BooleanField(db_column='EventTypeProperty2DefaultValue', blank=True, null=True)  # Field name made lowercase.
    deapplication = models.BooleanField(db_column='DeApplication', blank=True, null=True)  # Field name made lowercase.
    deeptrackerapplication = models.BooleanField(db_column='DeeptrackerApplication', blank=True, null=True)  # Field name made lowercase.
    enabled = models.BooleanField(db_column='Enabled', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.
    activedescription = models.TextField(db_column='ActiveDescription', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    applicationprocess = models.TextField(db_column='ApplicationProcess', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eventtypeproperty1name = models.TextField(db_column='EventTypeProperty1Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eventtypeproperty2name = models.TextField(db_column='EventTypeProperty2Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'EventType'


class ExecutionKpiTable(models.Model):
    request_id = models.TextField(db_column='Request_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterid = models.TextField(db_column='MatterId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    openedon = models.DateField(db_column='OpenedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField(db_column='Status', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    executionstatus = models.TextField(db_column='ExecutionStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Execution_KPI_Table'


class Formanswers(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    form_id = models.IntegerField(db_column='Form_Id')  # Field name made lowercase.
    questionid = models.CharField(db_column='QuestionId', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    answertype = models.CharField(db_column='AnswerType', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    answervalue = models.TextField(db_column='AnswerValue', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    answerdisplayvalue = models.TextField(db_column='AnswerDisplayValue', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    required = models.BooleanField(db_column='Required', blank=True, null=True)  # Field name made lowercase.
    questionname = models.CharField(db_column='QuestionName', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    answersearchvalue = models.TextField(db_column='AnswerSearchValue', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'FormAnswers'


class Forms(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    requestdefinition_id = models.IntegerField(db_column='RequestDefinition_Id', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Forms'


class Getfunnelsummary(models.Model):
    totalcaptured = models.IntegerField(db_column='TotalCaptured', blank=True, null=True)  # Field name made lowercase.
    withtimecards = models.IntegerField(db_column='WithTimeCards', blank=True, null=True)  # Field name made lowercase.
    approvedbilled = models.IntegerField(db_column='ApprovedBilled', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'GetFunnelSummary'


class Gridanswercounts(models.Model):
    request_id = models.IntegerField(db_column='Request_Id', blank=True, null=True)  # Field name made lowercase.
    no_of_matter_parties = models.IntegerField(db_column='No. of Matter parties', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'GridAnswerCounts'


class Gridanswers(models.Model):
    id = models.IntegerField(db_column='ID')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_ID')  # Field name made lowercase.
    form_id = models.IntegerField(db_column='Form_ID', blank=True, null=True)  # Field name made lowercase.
    gridname = models.CharField(db_column='GridName', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    rowid = models.IntegerField(db_column='RowID')  # Field name made lowercase.
    questionname = models.CharField(db_column='QuestionName', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    keys = models.TextField(db_column='Keys', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    value = models.TextField(db_column='Value', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'GridAnswers'


class Groupmembers(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    group_id = models.CharField(db_column='Group_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    user_id = models.CharField(db_column='User_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'GroupMembers'


class Groups(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    groupid = models.CharField(db_column='GroupId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    team = models.BooleanField(db_column='Team', blank=True, null=True)  # Field name made lowercase.
    teamname = models.CharField(db_column='TeamName', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Groups'


class HighRiskJurisdiction(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_name = models.CharField(db_column='Request Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    request_status = models.CharField(db_column='Request Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattername = models.CharField(db_column='MatterName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_office = models.CharField(db_column='Request Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    request_department = models.CharField(db_column='Request Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby_name = models.CharField(db_column='LastActionBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalduration = models.DecimalField(db_column='TotalDuration', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    hidden_client_risk_rating = models.TextField(db_column='Hidden: Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating = models.TextField(db_column='Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_client_risk_rating = models.TextField(db_column='Overview: Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_client_risk_rating = models.TextField(db_column='High: Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating_details = models.TextField(db_column='Client Risk Rating Details', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_matter_risk_rating = models.TextField(db_column='Overview Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_matter_risk_rating = models.TextField(db_column='High Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_risk_rating = models.TextField(db_column='Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    jurisdiction_risk = models.TextField(db_column='Jurisdiction Risk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_office = models.CharField(db_column='Client Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    clientid = models.CharField(db_column='ClientId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    industry_name = models.CharField(db_column='Industry Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    openedon = models.DateTimeField(db_column='OpenedOn', blank=True, null=True)  # Field name made lowercase.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    closedon = models.DateTimeField(db_column='ClosedOn', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_country = models.CharField(db_column='Client Country', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    businessstructure = models.TextField(db_column='BusinessStructure', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_status = models.TextField(db_column='Matter Status', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'High_Risk_Jurisdiction'


class Industrycodes(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    sector = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'IndustryCodes'


class Industrysector(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    code = models.CharField(db_column='Code', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'IndustrySector'


class KpiSummary(models.Model):
    kpi_id = models.AutoField(db_column='KPI_Id', primary_key=True)  # Field name made lowercase.
    totalhours = models.DecimalField(db_column='TotalHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    releasablehours = models.DecimalField(db_column='ReleasableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    nonreleasablehours = models.DecimalField(db_column='NonReleasableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    releasedhours = models.DecimalField(db_column='ReleasedHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    billablehours = models.DecimalField(db_column='BillableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    nonbillablehours = models.DecimalField(db_column='NonBillableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalevents = models.IntegerField(db_column='TotalEvents', blank=True, null=True)  # Field name made lowercase.
    capturedevents = models.IntegerField(db_column='CapturedEvents', blank=True, null=True)  # Field name made lowercase.
    convertedevents = models.IntegerField(db_column='ConvertedEvents', blank=True, null=True)  # Field name made lowercase.
    conversionratepercent = models.DecimalField(db_column='ConversionRatePercent', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    insertedon = models.DateTimeField(db_column='InsertedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'KPI_Summary'


class MasterSpLogs(models.Model):
    logid = models.AutoField(db_column='LogID', primary_key=True)  # Field name made lowercase.
    messagetype = models.CharField(db_column='MessageType', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    messagetext = models.TextField(db_column='MessageText', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    logdate = models.DateTimeField(db_column='LogDate', blank=True, null=True)  # Field name made lowercase.
    sp_name = models.TextField(db_column='SP_Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Master_SP_Logs'


class Matterapproveddeclined(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalduration = models.CharField(db_column='TotalDuration', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_description = models.TextField(db_column='Matter_Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_status = models.CharField(db_column='Matter Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitytype = models.CharField(db_column='ActivityType', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approved_decline_by = models.CharField(db_column='Approved/Decline By', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    approval_decline_reason = models.TextField(db_column='Approval/Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_approved_decline_on = models.DateTimeField(db_column='Matter Approved/Decline on', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    conflicts_review_decline_reason = models.TextField(db_column='Conflicts Review Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    compliance_review_decline_reason = models.TextField(db_column='Compliance Review Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    cra_matter_decline_reason = models.TextField(db_column='CRA Matter Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    chra_matter_decline_reason = models.TextField(db_column='CHRA Matter Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matteropenedon = models.DateTimeField(db_column='MatterOpenedOn', blank=True, null=True)  # Field name made lowercase.
    clientopenedon = models.DateTimeField(db_column='ClientOpenedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MatterApprovedDeclined'


class MattercapPepdata(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    fee_cap_type = models.TextField(db_column='Fee cap type', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    fee_cap_value = models.IntegerField(db_column='Fee Cap Value', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    value_range = models.TextField(db_column='Value_Range', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custam_requestid = models.CharField(db_column='Custam_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MatterCap_PEPData'


class Matterdetails(models.Model):
    mattersystemid = models.TextField(db_column='MatterSystemId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterid = models.TextField(db_column='MatterId', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mattername = models.TextField(db_column='MatterName', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    matterdescription = models.TextField(db_column='MatterDescription', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterbillable = models.TextField(db_column='MatterBillable', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattertotalwip = models.DecimalField(db_column='MatterTotalWIP', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    mattertotalar = models.DecimalField(db_column='MatterTotalAR', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    matterlastbilldate = models.DateField(db_column='MatterLastBillDate', blank=True, null=True)  # Field name made lowercase.
    matterlastwipdate = models.DateField(db_column='MatterLastWIPDate', blank=True, null=True)  # Field name made lowercase.
    matterclosedate = models.DateField(db_column='MatterCloseDate', blank=True, null=True)  # Field name made lowercase.
    matteropendate = models.DateField(db_column='MatterOpenDate', blank=True, null=True)  # Field name made lowercase.
    mattermodifiedon = models.DateField(db_column='MatterModifiedOn', blank=True, null=True)  # Field name made lowercase.
    mattercreatedate = models.DateField(db_column='MatterCreateDate', blank=True, null=True)  # Field name made lowercase.
    matterstatusid = models.TextField(db_column='MatterStatusId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientid = models.TextField(db_column='ClientId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.TextField(db_column='ClientName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattercontactid = models.TextField(db_column='MatterContactId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattercurrencyisocodeid = models.TextField(db_column='MatterCurrencyISOCodeId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterdepartmentid = models.TextField(db_column='MatterDepartmentId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterofficeid = models.TextField(db_column='MatterOfficeId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterpracticeareaid = models.TextField(db_column='MatterPracticeAreaId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterindexstatus = models.TextField(db_column='MatterIndexStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterdefaultsecurity = models.TextField(db_column='MatterDefaultSecurity', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterindexeddata = models.TextField(db_column='MatterIndexedData', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterclearancesummary = models.TextField(db_column='MatterClearanceSummary', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterselfclearancesummary = models.TextField(db_column='MatterSelfClearanceSummary', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattertobmemo = models.TextField(db_column='MatterToBMemo', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattereoddate = models.DateField(db_column='MatterEODDate', blank=True, null=True)  # Field name made lowercase.
    matteranythingunusualidentifieddetails = models.TextField(db_column='matterAnythingUnusualIdentifiedDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterarabicmattername = models.TextField(db_column='matterArabicMatterName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterarabicsiteindex = models.TextField(db_column='matterArabicSiteIndex', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterareaoflaw = models.TextField(db_column='matterAreaofLaw', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterareaoflawdepartment = models.TextField(db_column='matterAreaofLawDepartment', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterarrangement = models.TextField(db_column='matterArrangement', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterassociatedpeps = models.TextField(db_column='matterAssociatedPEPs', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterattention = models.TextField(db_column='matterAttention', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterbillingfrequency = models.TextField(db_column='matterBillingFrequency', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterbillinggroup = models.TextField(db_column='matterBillingGroup', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterbillsiteindex = models.TextField(db_column='matterBillSiteIndex', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterbtk = models.TextField(db_column='matterBTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterstk = models.TextField(db_column='matterSTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterclientmeetingoption = models.TextField(db_column='matterClientMeetingOption', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterclientmoniesotherthanfees = models.TextField(db_column='matterClientMoniesOtherThanFees', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattercontentiousdetails = models.TextField(db_column='matterContentiousDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattercountrydesk = models.TextField(db_column='matterCountryDesk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterdateoflastriskassessment = models.DateField(db_column='matterDateofLastRiskAssessment', blank=True, null=True)  # Field name made lowercase.
    matterdeclinereasons = models.TextField(db_column='matterDeclineReasons', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterdeclinereasonsdetails = models.TextField(db_column='matterDeclineReasonsDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterebilling = models.TextField(db_column='matterEBilling', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterelecbillingtype = models.TextField(db_column='matterElecBillingType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterfileretention = models.TextField(db_column='matterFileRetention', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterfurtherdocumentsrequested = models.TextField(db_column='matterFurtherDocumentsRequested', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterhighcompliancecomments = models.TextField(db_column='matterHighComplianceComments', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterhighcompliancecommittee = models.TextField(db_column='matterHighComplianceCommittee', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterhighconclusion = models.TextField(db_column='matterHighConclusion', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterhighdeclinereason = models.TextField(db_column='matterHighDeclineReason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterhighdeclinereasondetail = models.TextField(db_column='matterHighDeclineReasonDetail', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterhighmatterriskrating = models.TextField(db_column='matterHighMatterRiskRating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterhighongoingmonitoringdate = models.DateField(db_column='matterHighOngoingMonitoringDate', blank=True, null=True)  # Field name made lowercase.
    matterhighriskjurisdictioncomments = models.TextField(db_column='matterHighRiskJurisdictionComments', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterhighriskjurisdictions = models.TextField(db_column='matterHighRiskJurisdictions', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterindependentevidencedetails = models.TextField(db_column='matterIndependentEvidenceDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterindustry = models.TextField(db_column='matterIndustry', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterinsidersdetails = models.TextField(db_column='matterInsidersDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterintappmattcntdesk = models.TextField(db_column='matterIntappMattCntDesk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterinternalreferral = models.TextField(db_column='matterInternalReferral', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterinvoicedeliverytype = models.TextField(db_column='matterInvoiceDeliveryType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matteriscontentious = models.TextField(db_column='matterIsContentious', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterisinsidersrequired = models.TextField(db_column='matterIsInsidersRequired', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterlinkedtohighriskjurisdictions = models.TextField(db_column='matterLinkedToHighRiskJurisdictions', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattermatterjurisdiction = models.TextField(db_column='matterMatterJurisdiction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattermoneytransferlegalservice = models.TextField(db_column='matterMoneyTransferLegalService', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterongoingmonitoringdate = models.DateField(db_column='matterOngoingMonitoringDate', blank=True, null=True)  # Field name made lowercase.
    matteropentkpr = models.TextField(db_column='matterOpenTkpr', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterotherclientmoniesdetails = models.TextField(db_column='matterOtherClientMoniesDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterotherentities = models.TextField(db_column='matterOtherEntities', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterotherriskfactors = models.TextField(db_column='matterOtherRiskFactors', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matteroverviewhighriskreview = models.TextField(db_column='matterOverviewHighRiskReview', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matteroverviewincreasedrisk = models.TextField(db_column='matterOverviewIncreasedRisk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matteroverviewincreasedriskcomments = models.TextField(db_column='matterOverviewIncreasedRiskComments', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matteroverviewobservations = models.TextField(db_column='matterOverviewObservations', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterpayorduediligencesatisfied = models.TextField(db_column='matterPayorDueDiligenceSatisfied', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterptagroupcharge = models.TextField(db_column='matterPtaGroupCharge', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterptagroupcost = models.TextField(db_column='matterPtaGroupCost', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterrelatedmatterdetails = models.TextField(db_column='matterRelatedMatterDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterrelatedmatters = models.TextField(db_column='matterRelatedMatters', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterthirdparties = models.TextField(db_column='matterThirdParties', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattertrustaccountdetails = models.TextField(db_column='matterTrustAccountDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matteruseofescrowaccount = models.TextField(db_column='matterUseOfEscrowAccount', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matteruseoftrustaccount = models.TextField(db_column='matterUseOfTrustAccount', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterusingforeigncurrency = models.TextField(db_column='matterUsingForeignCurrency', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterwithholdingtax = models.TextField(db_column='matterWithholdingTax', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterwithholdingtaxdetails = models.TextField(db_column='matterWithholdingTaxDetails', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custom_requestid = models.CharField(db_column='Custom_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MatterDetails'


class Matterlistalongwithfeecapvaluesfeecaptypes(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby_name = models.CharField(db_column='LastActionBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_office = models.CharField(db_column='Request Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    request_department = models.CharField(db_column='Request Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    totalduration = models.CharField(db_column='TotalDuration', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_description = models.TextField(db_column='Matter_Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_status = models.CharField(db_column='Matter Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_office = models.CharField(db_column='Matter Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_department = models.CharField(db_column='Matter Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_practice_area = models.CharField(db_column='Matter Practice Area', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_opening_date = models.DateTimeField(db_column='Matter Opening Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_closing_date = models.DateTimeField(db_column='Matter Closing Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    cutome_requestid = models.CharField(db_column='Cutome_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MatterListAlongWithFeeCapValuesFeeCapTypes'


class Matterlistonmattercountrydesk(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalduration = models.CharField(db_column='TotalDuration', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    overview_matter_risk_rating = models.TextField(db_column='Overview Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_matter_risk_rating = models.TextField(db_column='High Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_risk_rating = models.TextField(db_column='Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    any_connection_between_cmp = models.CharField(db_column='Any_Connection_Between_CMP', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    intapp_country_desk = models.TextField(db_column='Intapp Country Desk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'MatterListOnMatterCountryDesk'


class Matterpepdetails(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    full_name = models.TextField(db_column='Full Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    pepnationality = models.TextField(db_column='PEPNationality', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pep_association = models.TextField(db_column='PEP_Association', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pep_role = models.TextField(db_column='PEP_Role', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    detailsofroleofpep = models.TextField(db_column='DetailsOfRoleOfPEP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pep_jurisdiction = models.TextField(db_column='PEP_Jurisdiction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MatterPEPdetails'


class Matterstatuses(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', primary_key=True, max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    includeinterms = models.BooleanField(db_column='IncludeInTerms', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MatterStatuses'


class MatterAddresses(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    matterid = models.CharField(db_column='MatterId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    addressid = models.CharField(db_column='AddressId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    addresstype = models.TextField(db_column='AddressType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    city = models.TextField(db_column='City', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactname = models.CharField(db_column='ContactName', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    fax = models.CharField(db_column='Fax', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    remoteid = models.CharField(db_column='RemoteId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    state = models.CharField(db_column='State', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    streetaddress = models.TextField(db_column='StreetAddress', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.TextField(db_column='WebSite', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    zipcode = models.TextField(db_column='ZipCode', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    clientid = models.CharField(db_column='ClientId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Matter_Addresses'


class MatterKpiTable(models.Model):
    matterid = models.TextField(db_column='MatterId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    openedon = models.DateField(db_column='OpenedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField(db_column='Status', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalwip = models.DecimalField(db_column='TotalWIP', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    risk = models.TextField(db_column='Risk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_id = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    activitytype = models.TextField(db_column='ActivityType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    associatedpep = models.TextField(db_column='AssociatedPEP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientid = models.TextField(db_column='ClientId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientopenedon = models.DateTimeField(db_column='ClientOpenedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Matter_KPI_Table'


class MatterRelationships(models.Model):
    mattersrelationship_id = models.CharField(db_column='MattersRelationship_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    matter_id = models.CharField(db_column='Matter_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    relationship_id = models.IntegerField(db_column='Relationship_Id', blank=True, null=True)  # Field name made lowercase.
    affiliationtype = models.TextField(db_column='AffiliationType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    comment = models.TextField(db_column='Comment', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.TextField(db_column='CreatedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedby = models.TextField(db_column='ModifiedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    relatedentityid = models.TextField(db_column='RelatedEntityId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relatedentitytype = models.TextField(db_column='RelatedEntityType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relatedparententityid = models.TextField(db_column='RelatedParentEntityId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relationshipstatus = models.TextField(db_column='RelationshipStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relationshiptype = models.TextField(db_column='RelationshipType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relationshiptypes = models.CharField(db_column='RelationshipTypes', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    partyid = models.TextField(db_column='PartyId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    partytype = models.TextField(db_column='PartyType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.TextField(db_column='Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    client_id = models.CharField(db_column='Client_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Matter_Relationships'


class Matters(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    mattertype = models.CharField(db_column='MatterType', max_length=32, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterid = models.CharField(db_column='MatterId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    billable = models.BooleanField(db_column='Billable', blank=True, null=True)  # Field name made lowercase.
    totalwip = models.DecimalField(db_column='TotalWIP', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    totalar = models.DecimalField(db_column='TotalAR', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    lastbilldate = models.DateTimeField(db_column='LastBillDate', blank=True, null=True)  # Field name made lowercase.
    lastwipdate = models.DateTimeField(db_column='LastWIPDate', blank=True, null=True)  # Field name made lowercase.
    closedon = models.DateTimeField(db_column='ClosedOn', blank=True, null=True)  # Field name made lowercase.
    openedon = models.DateTimeField(db_column='OpenedOn', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    customfieldsxml = models.IntegerField(db_column='CustomFieldsXml', blank=True, null=True)  # Field name made lowercase.
    status_id = models.CharField(db_column='Status_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.CharField(db_column='Client_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    contact_id = models.IntegerField(db_column='Contact_Id', blank=True, null=True)  # Field name made lowercase.
    currencyisocode_id = models.CharField(db_column='CurrencyISOCode_Id', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    department_id = models.CharField(db_column='Department_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office_id = models.CharField(db_column='Office_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    practicearea_id = models.CharField(db_column='PracticeArea_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    indexstatus = models.IntegerField(db_column='IndexStatus', blank=True, null=True)  # Field name made lowercase.
    defaultsecurity = models.TextField(db_column='DefaultSecurity', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    indexeddata = models.TextField(db_column='IndexedData', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clearancesummary = models.TextField(db_column='ClearanceSummary', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    selfclearancesummary = models.BooleanField(db_column='SelfClearanceSummary', blank=True, null=True)  # Field name made lowercase.
    tobmemo = models.TextField(db_column='ToBMemo', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Matters'


class Missingdays(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    missingdays = models.IntegerField(db_column='MissingDays', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='CreatedDate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MissingDays'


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


class Missinginvaliddatareport(models.Model):
    reportid = models.AutoField(db_column='ReportId', primary_key=True)  # Field name made lowercase.
    eventtypeid = models.IntegerField(db_column='EventTypeId', blank=True, null=True)  # Field name made lowercase.
    eventtype = models.CharField(db_column='EventType', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitytypeid = models.IntegerField(db_column='ActivityTypeId', blank=True, null=True)  # Field name made lowercase.
    durationinminutes = models.DecimalField(db_column='DurationInMinutes', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    costperminute = models.DecimalField(db_column='CostPerMinute', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    revenue = models.DecimalField(db_column='Revenue', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    usernameshort = models.CharField(db_column='UsernameShort', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    narrative = models.TextField(db_column='Narrative', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitygroup = models.CharField(db_column='ActivityGroup', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statusid = models.IntegerField(db_column='StatusId', blank=True, null=True)  # Field name made lowercase.
    activitytime = models.DateTimeField(db_column='ActivityTime', blank=True, null=True)  # Field name made lowercase.
    capturetime = models.DateTimeField(db_column='CaptureTime', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.
    timeentryreference = models.CharField(db_column='TimeEntryReference', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientid = models.CharField(db_column='ClientId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterid = models.CharField(db_column='MatterId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    timeentryclientid = models.CharField(db_column='TimeEntryClientId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    timeentrymatterid = models.CharField(db_column='TimeEntryMatterId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    timeentrynarrative = models.TextField(db_column='TimeEntryNarrative', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statusmessage = models.CharField(db_column='StatusMessage', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    billed = models.BooleanField(db_column='Billed', blank=True, null=True)  # Field name made lowercase.
    billing = models.BooleanField(db_column='Billing', blank=True, null=True)  # Field name made lowercase.
    externalid = models.CharField(db_column='ExternalId', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='CreatedDate', blank=True, null=True)  # Field name made lowercase.
    durationinhours = models.DecimalField(db_column='DurationInHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MissingInvalidDataReport'


class Monthlyconversiontrends(models.Model):
    month = models.CharField(db_column='Month', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    capturedevents = models.IntegerField(db_column='CapturedEvents')  # Field name made lowercase.
    conversions = models.IntegerField(db_column='Conversions')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MonthlyConversionTrends'


class Numberofclientandrequestpepinvolved(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby_name = models.CharField(db_column='LastActionBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalduration = models.CharField(db_column='TotalDuration', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_status = models.CharField(db_column='Matter Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_description = models.TextField(db_column='Matter_Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    is_the_client_matter_or_any_party_connected_to_the_matter_a_pep = models.TextField(db_column='Is the client/matter or any party connected to the matter a PEP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    hidden_client_risk_rating = models.TextField(db_column='Hidden Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating = models.TextField(db_column='Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_client_risk_rating = models.TextField(db_column='Overview Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_client_risk_rating = models.TextField(db_column='High Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating_details = models.TextField(db_column='Client Risk Rating Details', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_matter_risk_rating = models.TextField(db_column='Overview Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_matter_risk_rating = models.TextField(db_column='High Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_risk_rating = models.TextField(db_column='Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_country = models.TextField(db_column='Client Country', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'NumberOfClientAndRequestPEPInvolved'


class Officecsvfile(models.Model):
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    practicearea = models.CharField(db_column='PracticeArea', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.CharField(db_column='Office', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    username = models.CharField(db_column='UserName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Officecsvfile'


class Offices(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    cdskey = models.CharField(db_column='CdsKey', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Offices'


class Orderdetails(models.Model):
    orderdetailid = models.IntegerField(db_column='OrderDetailID', primary_key=True)  # Field name made lowercase.
    orderid = models.ForeignKey('Orders', models.DO_NOTHING, db_column='OrderID', blank=True, null=True)  # Field name made lowercase.
    productid = models.ForeignKey('Products', models.DO_NOTHING, db_column='ProductID', blank=True, null=True)  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'OrderDetails'


class Orders(models.Model):
    orderid = models.IntegerField(db_column='OrderID', primary_key=True)  # Field name made lowercase.
    customerid = models.ForeignKey(Customers, models.DO_NOTHING, db_column='CustomerID', blank=True, null=True)  # Field name made lowercase.
    orderdate = models.DateField(db_column='OrderDate', blank=True, null=True)  # Field name made lowercase.
    totalamount = models.DecimalField(db_column='TotalAmount', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Orders'


class Pepdetails(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    rowid = models.IntegerField(db_column='RowID', blank=True, null=True)  # Field name made lowercase.
    pep_name = models.TextField(db_column='PEP Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    nationality = models.TextField(db_column='Nationality', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    association = models.TextField(db_column='Association', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    role = models.TextField(db_column='Role', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    details_of_role_of_pep = models.TextField(db_column='Details of role of PEP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    pep_jurisdiction = models.TextField(db_column='PEP Jurisdiction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'PEPDetails'


class Parties(models.Model):
    partyid = models.CharField(db_column='PartyId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    indexstatus = models.IntegerField(db_column='IndexStatus', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=2, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dunsnumber = models.CharField(db_column='DunsNumber', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    indexeddata = models.TextField(db_column='IndexedData', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    customfieldsxml = models.IntegerField(db_column='CustomFieldsXml', blank=True, null=True)  # Field name made lowercase.
    searchterms = models.TextField(db_column='SearchTerms', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    includecorporatetree = models.BooleanField(db_column='IncludeCorporateTree', blank=True, null=True)  # Field name made lowercase.
    primaryexternaldataprovider = models.CharField(db_column='PrimaryExternalDataProvider', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bvdid = models.CharField(db_column='BvDId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    aventionid = models.CharField(db_column='AventionId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    partytype_id = models.IntegerField(db_column='PartyType_Id', blank=True, null=True)  # Field name made lowercase.
    includeinsearchstrategyvalidation = models.BooleanField(db_column='IncludeInSearchStrategyValidation', blank=True, null=True)  # Field name made lowercase.
    ascendantids = models.TextField(db_column='AscendantIds', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    corptreelevel = models.IntegerField(db_column='CorpTreeLevel', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.
    capitaliqid = models.CharField(db_column='CapitalIqId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spglobalid = models.CharField(db_column='SPGlobalId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Parties'


class Partytypes(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=32, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    canincludecorporatetree = models.BooleanField(db_column='CanIncludeCorporateTree', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PartyTypes'


class PartyAddresses(models.Model):
    partyid = models.CharField(db_column='PartyId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    addressid = models.CharField(db_column='AddressId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    addresstype = models.TextField(db_column='AddressType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    city = models.TextField(db_column='City', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactname = models.CharField(db_column='ContactName', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    fax = models.CharField(db_column='Fax', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    remoteid = models.CharField(db_column='RemoteId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    state = models.CharField(db_column='State', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    streetaddress = models.TextField(db_column='StreetAddress', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.TextField(db_column='WebSite', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    zipcode = models.TextField(db_column='ZipCode', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Party_Addresses'


class Performancematrix(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    practicearea = models.CharField(db_column='PracticeArea', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    user = models.CharField(db_column='User', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    capturedevents = models.IntegerField(db_column='CapturedEvents', blank=True, null=True)  # Field name made lowercase.
    convertedevents = models.IntegerField(db_column='ConvertedEvents', blank=True, null=True)  # Field name made lowercase.
    conversionrate = models.DecimalField(db_column='ConversionRate', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    revenueimpact = models.DecimalField(db_column='RevenueImpact', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PerformanceMatrix'


class Persons(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Persons'


class Practiceareas(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    cdskey = models.CharField(db_column='CdsKey', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PracticeAreas'


class Products(models.Model):
    productid = models.IntegerField(db_column='ProductID', primary_key=True)  # Field name made lowercase.
    productname = models.CharField(db_column='ProductName', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    category = models.CharField(db_column='Category', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    price = models.DecimalField(db_column='Price', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Products'


class RoiReport(models.Model):
    reportdate = models.DateTimeField(db_column='ReportDate', blank=True, null=True)  # Field name made lowercase.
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


class Ratecard(models.Model):
    rateid = models.AutoField(db_column='RateId', primary_key=True)  # Field name made lowercase.
    eventtypeid = models.IntegerField(db_column='EventTypeId')  # Field name made lowercase.
    rateperhour = models.DecimalField(db_column='RatePerHour', max_digits=10, decimal_places=2)  # Field name made lowercase.
    effectivefrom = models.DateField(db_column='EffectiveFrom', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='CreatedDate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RateCard'


class Regulatorytable(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    created_by = models.CharField(db_column='Created_By', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_country = models.TextField(db_column='Client Country', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_office = models.CharField(db_column='Matter Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_department = models.CharField(db_column='Matter Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    billing_timekeeper = models.TextField(db_column='Billing Timekeeper', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_open_date = models.DateTimeField(db_column='Matter Open Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_open_date = models.DateTimeField(db_column='Client Open Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_structure = models.TextField(db_column='Client Structure', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating = models.TextField(db_column='Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    document_renewal_expiry_date = models.DateTimeField(db_column='Document renewal/Expiry Date', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    totalwip = models.IntegerField(db_column='TotalWIP', blank=True, null=True)  # Field name made lowercase.
    last_time_recorded = models.DateTimeField(db_column='Last Time Recorded', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    total_billed = models.TextField(db_column='Total Billed', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_status = models.CharField(db_column='Matter Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'RegulatoryTable'


class Requestactions(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id', blank=True, null=True)  # Field name made lowercase.
    user_id = models.IntegerField(db_column='User_Id', blank=True, null=True)  # Field name made lowercase.
    stateid = models.CharField(db_column='StateId', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    action = models.CharField(db_column='Action', max_length=32, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RequestActions'


class Requestapproveddeclined(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalduration = models.DecimalField(db_column='TotalDuration', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    matter_description = models.TextField(db_column='Matter_Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_status = models.CharField(db_column='Matter Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activitytype = models.CharField(db_column='ActivityType', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approved_decline_by = models.CharField(db_column='Approved/Decline By', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    approval_decline_reason = models.TextField(db_column='Approval/Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    request_approved_decline_on = models.DateTimeField(db_column='Request Approved/Decline on', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    chra_decline_reason = models.TextField(db_column='CHRA Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    cra_decline_reason = models.TextField(db_column='CRA Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    compliance_riview_decline_reason = models.TextField(db_column='Compliance Riview Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    conflict_riview_decline_reason = models.TextField(db_column='Conflict Riview Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    group_id = models.TextField(db_column='Group_id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custom_request_id = models.CharField(db_column='Custom_Request_Id', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_id2 = models.IntegerField(db_column='Request_Id2', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RequestApprovedDeclined'


class Requestdefinitions(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    environment = models.CharField(db_column='Environment', max_length=32, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RequestDefinitions'


class Requeststates(models.Model):
    request_id = models.IntegerField(db_column='Request_Id', blank=True, null=True)  # Field name made lowercase.
    stateid = models.CharField(db_column='StateId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentstateid = models.CharField(db_column='ParentStateId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    substatus = models.CharField(db_column='SubStatus', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    busy = models.BooleanField(db_column='Busy', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RequestStates'


class Requestusers(models.Model):
    request_id = models.IntegerField(db_column='Request_Id', blank=True, null=True)  # Field name made lowercase.
    user_id = models.IntegerField(db_column='User_Id', blank=True, null=True)  # Field name made lowercase.
    assistant = models.BooleanField(db_column='Assistant', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RequestUsers'


class RequestApprovers(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    approvers = models.CharField(db_column='Approvers', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby = models.CharField(db_column='LastActionBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby = models.CharField(db_column='RequestedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Approvers'


class RequestAssignees(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    assignees = models.CharField(db_column='Assignees', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby = models.CharField(db_column='LastActionBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby = models.CharField(db_column='RequestedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Assignees'


class RequestAssistants(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    assistants = models.CharField(db_column='Assistants', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby = models.CharField(db_column='LastActionBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby = models.CharField(db_column='RequestedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Assistants'


class RequestComments(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    author_id = models.CharField(db_column='Author_Id', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    confidential = models.CharField(db_column='Confidential', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    message = models.CharField(db_column='Message', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    section = models.TextField(db_column='Section', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=60, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    workflowstate = models.TextField(db_column='WorkflowState', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Comments'


class RequestComplianceTeams(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    currentstate = models.CharField(db_column='CurrentState', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    laststateexitedon = models.DateTimeField(db_column='LastStateExitedOn', blank=True, null=True)  # Field name made lowercase.
    averagetimetocomplete = models.DecimalField(db_column='AverageTimeToComplete', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approved_with_conditions = models.TextField(db_column='Approved with conditions', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    decline_reason = models.TextField(db_column='Decline reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    activitytype = models.CharField(db_column='ActivityType', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approval_decline_reason = models.TextField(db_column='Approval/Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    approved_declined_on = models.DateTimeField(db_column='Approved/Declined on', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    teammember = models.CharField(db_column='TeamMember', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    teamname = models.CharField(db_column='TeamName', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custome_requestid = models.CharField(db_column='Custome_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Compliance_Teams'


class RequestConflictTeams(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    laststateexitedon = models.DateTimeField(db_column='LastStateExitedOn', blank=True, null=True)  # Field name made lowercase.
    averagetimetocomplete = models.DecimalField(db_column='AverageTimeToComplete', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approved_with_conditions = models.TextField(db_column='Approved with conditions', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    currentstate = models.CharField(db_column='CurrentState', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    no_of_matter_parties = models.IntegerField(db_column='No. of Matter parties', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    decline_reason = models.TextField(db_column='Decline reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    activitytype = models.CharField(db_column='ActivityType', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    teammember = models.CharField(db_column='TeamMember', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approval_decline_reason = models.TextField(db_column='Approval/Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    approved_declined_on = models.DateTimeField(db_column='Approved/Declined on', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    teamname = models.TextField(db_column='TeamName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custome_requestid = models.CharField(db_column='Custome_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Conflict_Teams'


class RequestConflictTeamsNoactivitytype(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_name = models.CharField(db_column='CreatedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby_name = models.CharField(db_column='RequestedBy_Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    laststateexitedon = models.DateTimeField(db_column='LastStateExitedOn', blank=True, null=True)  # Field name made lowercase.
    averagetimetocomplete = models.DecimalField(db_column='AverageTimeToComplete', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_name = models.CharField(db_column='Matter Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approved_with_conditions = models.TextField(db_column='Approved with conditions', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    currentstate = models.CharField(db_column='CurrentState', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_status = models.CharField(db_column='Client Status', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    no_of_matter_parties = models.IntegerField(db_column='No. of Matter parties', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    decline_reason = models.TextField(db_column='Decline reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    teammember = models.CharField(db_column='TeamMember', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approval_decline_reason = models.TextField(db_column='Approval/Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    approved_declined_on = models.DateTimeField(db_column='Approved/Declined on', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    teamname = models.TextField(db_column='TeamName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Conflict_Teams_NoActivityType'


class RequestConflicts(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    conflicts = models.CharField(db_column='Conflicts', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby = models.CharField(db_column='LastActionBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby = models.CharField(db_column='RequestedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Conflicts'


class RequestDecliners(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    decliners = models.CharField(db_column='Decliners', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby = models.CharField(db_column='LastActionBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby = models.CharField(db_column='RequestedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Decliners'


class RequestOthers(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby = models.CharField(db_column='LastActionBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    others = models.CharField(db_column='Others', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    requestedby = models.CharField(db_column='RequestedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Others'


class RequestPeople(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    approvers = models.TextField(db_column='Approvers', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    assignees = models.TextField(db_column='Assignees', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    assistants = models.TextField(db_column='Assistants', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    conflicts = models.TextField(db_column='Conflicts', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    decliners = models.CharField(db_column='Decliners', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby = models.CharField(db_column='LastActionBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    others = models.TextField(db_column='Others', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby = models.CharField(db_column='RequestedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    reviewers = models.TextField(db_column='Reviewers', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_People'


class RequestReviewers(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby = models.CharField(db_column='LastActionBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestedby = models.CharField(db_column='RequestedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    reviewers = models.CharField(db_column='Reviewers', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Request_Reviewers'


class Requestperadvisor(models.Model):
    parentrequestid = models.IntegerField(db_column='ParentRequestID', blank=True, null=True)  # Field name made lowercase.
    parentrequesttype = models.CharField(db_column='ParentRequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentrequestcreatedon = models.DateTimeField(db_column='ParentRequestCreatedOn', blank=True, null=True)  # Field name made lowercase.
    parentrequestcurrentstate = models.TextField(db_column='ParentRequestCurrentState', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentrequeststatus = models.TextField(db_column='ParentRequestStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentrequestclientid = models.TextField(db_column='ParentRequestClientID', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentrequestclientname = models.TextField(db_column='ParentRequestClientName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentrequestmatterid = models.TextField(db_column='ParentRequestMatterID', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    parentrequestmattername = models.TextField(db_column='ParentRequestMatterName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    compliancereviewstateaction = models.TextField(db_column='ComplianceReviewStateAction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    compliancereviewstateapproveddeclinedby = models.TextField(db_column='ComplianceReviewStateApprovedDeclinedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    groupofcompliancereviewer = models.TextField(db_column='GroupOfComplianceReviewer', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crstateid = models.TextField(db_column='CRStateID', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    childrequestid = models.IntegerField(db_column='ChildRequestID', blank=True, null=True)  # Field name made lowercase.
    childrequesttype = models.TextField(db_column='ChildRequestType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    childrequestcreatedon = models.DateTimeField(db_column='ChildRequestCreatedOn', blank=True, null=True)  # Field name made lowercase.
    childrequestcurrentstate = models.TextField(db_column='ChildRequestCurrentState', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    childrequeststatus = models.TextField(db_column='ChildRequestStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    childrequestclientid = models.TextField(db_column='ChildRequestClientID', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    childrequestclientname = models.TextField(db_column='ChildRequestClientName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    childrequestmatterid = models.TextField(db_column='ChildRequestMatterID', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    childrequestmattername = models.TextField(db_column='ChildRequestMatterName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crastateaction = models.TextField(db_column='CRAStateAction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crastateapproveddeclinedby = models.TextField(db_column='CRAStateApprovedDeclinedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    groupofcrareviewer = models.TextField(db_column='GroupOfCRAReviewer', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    crastate = models.TextField(db_column='CRAState', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cra2stateaction = models.TextField(db_column='CRA2StateAction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cra2stateapproveddeclinedby = models.TextField(db_column='CRA2StateApprovedDeclinedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    groupofcra2reviewer = models.TextField(db_column='GroupOfCRA2Reviewer', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cra2stateid = models.TextField(db_column='CRA2StateID', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mrastateaction = models.TextField(db_column='MRAStateAction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mrastateapproveddeclinedby = models.TextField(db_column='MRAStateApprovedDeclinedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    groupofmrareviewer = models.TextField(db_column='GroupOfMRAReviewer', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mrastate = models.TextField(db_column='MRAState', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RequestperAdvisor'


class Requestperadvisorapproveddeclined(models.Model):
    requestid = models.IntegerField(db_column='RequestID', blank=True, null=True)  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requestcreatedon = models.DateTimeField(db_column='RequestCreatedOn', blank=True, null=True)  # Field name made lowercase.
    requeststatus = models.TextField(db_column='RequestStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientid = models.TextField(db_column='ClientID', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.TextField(db_column='ClientName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterid = models.TextField(db_column='MatterID', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattername = models.TextField(db_column='MatterName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stateid = models.TextField(db_column='StateId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stateaction = models.TextField(db_column='StateAction', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approveddeclinedby = models.TextField(db_column='ApprovedDeclinedBy', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    teamname = models.TextField(db_column='TeamName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    teammember = models.TextField(db_column='TeamMember', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stk = models.TextField(db_column='STK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approved_with_conditions = models.TextField(db_column='Approved with conditions', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    conflicts_review_decline_reason = models.TextField(db_column='Conflicts Review Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    compliance_review_decline_reason = models.TextField(db_column='Compliance Review Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    cra_decline_reason = models.TextField(db_column='CRA Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    chra_decline_reason = models.TextField(db_column='CHRA Decline Reason', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    crp = models.TextField(db_column='CRP', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    duration = models.DecimalField(db_column='Duration', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    custom_requestid = models.CharField(db_column='Custom_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RequestperAdvisorApprovedDeclined'


class Requests(models.Model):
    request_id = models.IntegerField(db_column='Request_Id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    environment = models.CharField(db_column='Environment', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    substatus = models.CharField(db_column='SubStatus', max_length=1000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    progressstatus = models.CharField(db_column='ProgressStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby_id = models.IntegerField(db_column='CreatedBy_Id', blank=True, null=True)  # Field name made lowercase.
    requestedby_id = models.IntegerField(db_column='RequestedBy_Id', blank=True, null=True)  # Field name made lowercase.
    lastactionby_id = models.IntegerField(db_column='LastActionBy_Id', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    executionstatus = models.CharField(db_column='ExecutionStatus', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    includeadhocreviewer = models.BooleanField(db_column='IncludeAdhocReviewer', blank=True, null=True)  # Field name made lowercase.
    laststateid = models.CharField(db_column='LastStateId', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    laststateexitedon = models.DateTimeField(db_column='LastStateExitedOn', blank=True, null=True)  # Field name made lowercase.
    form_id = models.IntegerField(db_column='Form_Id', blank=True, null=True)  # Field name made lowercase.
    requestdefinition_id = models.IntegerField(db_column='RequestDefinition_Id', blank=True, null=True)  # Field name made lowercase.
    office_id = models.IntegerField(db_column='Office_Id', blank=True, null=True)  # Field name made lowercase.
    department_id = models.IntegerField(db_column='Department_Id', blank=True, null=True)  # Field name made lowercase.
    practicearea_id = models.IntegerField(db_column='PracticeArea_Id', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.
    canputonhold = models.BooleanField(db_column='CanPutOnHold', blank=True, null=True)  # Field name made lowercase.
    onhold = models.BooleanField(db_column='OnHold', blank=True, null=True)  # Field name made lowercase.
    putonholdafterinactivefor = models.IntegerField(db_column='PutOnHoldAfterInactiveFor', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    notificationsdisabled = models.BooleanField(db_column='NotificationsDisabled', blank=True, null=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattername = models.CharField(db_column='MatterName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    conflictsstateexitedon = models.DateTimeField(db_column='ConflictsStateExitedOn', blank=True, null=True)  # Field name made lowercase.
    customfieldsxml = models.IntegerField(db_column='CustomFieldsXml', blank=True, null=True)  # Field name made lowercase.
    party_id = models.IntegerField(db_column='Party_Id', blank=True, null=True)  # Field name made lowercase.
    partyname = models.CharField(db_column='PartyName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    scorelevel = models.CharField(db_column='ScoreLevel', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    scorestyle = models.CharField(db_column='ScoreStyle', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    scorevalue = models.IntegerField(db_column='ScoreValue', blank=True, null=True)  # Field name made lowercase.
    lasttransitionactioncomment_id = models.IntegerField(db_column='LastTransitionActionComment_Id', blank=True, null=True)  # Field name made lowercase.
    visibilityconfigurationxml = models.TextField(db_column='VisibilityConfigurationXml', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    laststategroupname = models.CharField(db_column='LastStateGroupName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    parent_request_id = models.IntegerField(db_column='Parent_Request_Id', blank=True, null=True)  # Field name made lowercase.
    custom_request_id = models.CharField(db_column='Custom_Request_Id', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Requests'


class RequestsKpis(models.Model):
    request_id = models.IntegerField(db_column='Request_Id', primary_key=True)  # Field name made lowercase.
    requesttype = models.TextField(db_column='RequestType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    currentstate = models.CharField(db_column='CurrentState', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.TextField(db_column='ClientName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattername = models.TextField(db_column='MatterName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientstatus = models.TextField(db_column='ClientStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hiddenrequesttype = models.TextField(db_column='HiddenRequestType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Requests_KPIs'


class RequestsKyc(models.Model):
    requestid = models.IntegerField(db_column='RequestId', primary_key=True)  # Field name made lowercase.
    name = models.TextField(db_column='Name', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requesttype = models.TextField(db_column='RequestType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientid = models.TextField(db_column='ClientId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matterid = models.TextField(db_column='MatterId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.TextField(db_column='CreatedOn', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.TextField(db_column='ModifiedOn', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    currentstate = models.CharField(db_column='CurrentState', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientname = models.TextField(db_column='ClientName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattername = models.TextField(db_column='MatterName', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientstatus = models.TextField(db_column='ClientStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hiddenrequesttype = models.TextField(db_column='HiddenRequestType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    department = models.TextField(db_column='Department', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.TextField(db_column='Office', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requeststatus = models.TextField(db_column='RequestStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hiddenclientstatus = models.TextField(db_column='HiddenClientStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hiddenmatterstatus = models.TextField(db_column='HiddenMatterStatus', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    btk = models.TextField(db_column='BTK', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    custome_requestid = models.CharField(db_column='Custome_RequestId', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Requests_KYC'


class Roles(models.Model):
    id = models.AutoField(db_column='Id')  # Field name made lowercase.
    cdskey = models.CharField(db_column='CdsKey', max_length=36, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    system = models.BooleanField(db_column='System', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    capabilities = models.BinaryField(db_column='Capabilities', blank=True, null=True)  # Field name made lowercase.
    cdsmodifiedon = models.DateTimeField(db_column='CdsModifiedOn', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Roles'


class Searchparties(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    searchid = models.CharField(db_column='SearchId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    affiliationtype = models.CharField(db_column='AffiliationType', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    notes = models.CharField(db_column='Notes', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relationshiptype = models.CharField(db_column='RelationshipType', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relationshiptypes = models.TextField(db_column='RelationshipTypes', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    partytype = models.CharField(db_column='PartyType', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    partyid = models.CharField(db_column='PartyId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    terms = models.TextField(db_column='Terms', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    treeterms = models.TextField(db_column='TreeTerms', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    corporatetrees = models.TextField(db_column='CorporateTrees', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    shareholders = models.CharField(db_column='Shareholders', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    boardmembers = models.CharField(db_column='BoardMembers', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    beneficialowners = models.CharField(db_column='BeneficialOwners', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    treefromparty = models.BooleanField(db_column='TreeFromParty', blank=True, null=True)  # Field name made lowercase.
    externalid = models.CharField(db_column='ExternalId', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    externaldataprovider = models.CharField(db_column='ExternalDataProvider', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    request_id = models.IntegerField(db_column='Request_Id', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SearchParties'


class Standardindustrycodes(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    key = models.CharField(db_column='Key', max_length=64, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    sector_id = models.IntegerField(db_column='Sector_Id', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'StandardIndustryCodes'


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


class Timecapturekpi(models.Model):
    kpiid = models.AutoField(db_column='KPIId', primary_key=True)  # Field name made lowercase.
    revenuerecovered = models.CharField(db_column='RevenueRecovered', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hourssaved = models.CharField(db_column='HoursSaved', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    roipercentage = models.CharField(db_column='ROIPercentage', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    avgrevenueperevent = models.CharField(db_column='AvgRevenuePerEvent', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeCaptureKPI'


class Timedistributionkpis(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    timerange = models.CharField(db_column='TimeRange', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    capturedcount = models.IntegerField(db_column='CapturedCount', blank=True, null=True)  # Field name made lowercase.
    convertedcount = models.IntegerField(db_column='ConvertedCount', blank=True, null=True)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeDistributionKPIs'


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


class Timeentriescsv(models.Model):
    timeentryid = models.SmallIntegerField(db_column='TimeEntryId')  # Field name made lowercase.
    timeentryreference = models.CharField(db_column='TimeEntryReference', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    deleted = models.SmallIntegerField(db_column='Deleted')  # Field name made lowercase.
    modifydate = models.CharField(db_column='ModifyDate', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    releasedate = models.CharField(db_column='ReleaseDate', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdate = models.CharField(db_column='CreateDate', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lastmodifiedby = models.CharField(db_column='LastModifiedBy', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdbyuser = models.CharField(db_column='CreatedByUser', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    workdate = models.CharField(db_column='WorkDate', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    durationseconds = models.SmallIntegerField(db_column='DurationSeconds')  # Field name made lowercase.
    clientid = models.IntegerField(db_column='ClientId')  # Field name made lowercase.
    matterid = models.IntegerField(db_column='MatterId')  # Field name made lowercase.
    narrative = models.CharField(db_column='Narrative', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    releasable = models.BooleanField(db_column='Releasable')  # Field name made lowercase.
    released = models.BooleanField(db_column='Released')  # Field name made lowercase.
    locked = models.BooleanField(db_column='Locked')  # Field name made lowercase.
    statusmessage = models.CharField(db_column='StatusMessage', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    billed = models.BooleanField(db_column='Billed')  # Field name made lowercase.
    billing = models.BooleanField(db_column='Billing')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    updatedby = models.CharField(db_column='UpdatedBy', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    synced = models.BooleanField(db_column='Synced')  # Field name made lowercase.
    modifiedaftersync = models.BooleanField(db_column='ModifiedAfterSync')  # Field name made lowercase.
    utcoffset = models.SmallIntegerField(db_column='Utcoffset')  # Field name made lowercase.
    externalid = models.IntegerField(db_column='ExternalId')  # Field name made lowercase.
    comment = models.CharField(db_column='Comment', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    manualtime = models.BooleanField(db_column='Manualtime', blank=True, null=True)  # Field name made lowercase.
    eventtype = models.CharField(db_column='EventType', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeEntriescsv'


class Timeentriescsvfinal(models.Model):
    timeentryid = models.SmallIntegerField(db_column='TimeEntryId')  # Field name made lowercase.
    timeentryreference = models.CharField(db_column='TimeEntryReference', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    deleted = models.SmallIntegerField(db_column='Deleted')  # Field name made lowercase.
    modifydate = models.CharField(db_column='ModifyDate', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    releasedate = models.CharField(db_column='ReleaseDate', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdate = models.CharField(db_column='CreateDate', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lastmodifiedby = models.CharField(db_column='LastModifiedBy', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdbyuser = models.CharField(db_column='CreatedByUser', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    workdate = models.CharField(db_column='WorkDate', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    durationseconds = models.SmallIntegerField(db_column='DurationSeconds')  # Field name made lowercase.
    clientid = models.IntegerField(db_column='ClientId')  # Field name made lowercase.
    matterid = models.IntegerField(db_column='MatterId')  # Field name made lowercase.
    narrative = models.CharField(db_column='Narrative', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    releasable = models.BooleanField(db_column='Releasable')  # Field name made lowercase.
    released = models.BooleanField(db_column='Released')  # Field name made lowercase.
    locked = models.BooleanField(db_column='Locked')  # Field name made lowercase.
    statusmessage = models.CharField(db_column='StatusMessage', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    billed = models.BooleanField(db_column='Billed')  # Field name made lowercase.
    billing = models.BooleanField(db_column='Billing')  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    updatedby = models.CharField(db_column='UpdatedBy', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    synced = models.BooleanField(db_column='Synced')  # Field name made lowercase.
    modifiedaftersync = models.BooleanField(db_column='ModifiedAfterSync')  # Field name made lowercase.
    utcoffset = models.SmallIntegerField(db_column='Utcoffset')  # Field name made lowercase.
    externalid = models.IntegerField(db_column='ExternalId')  # Field name made lowercase.
    comment = models.CharField(db_column='Comment', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    manualtime = models.BooleanField(db_column='Manualtime', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeEntriescsvfinal'


class Timeentrykpiresult(models.Model):
    kpiid = models.AutoField(db_column='KPIId', primary_key=True)  # Field name made lowercase.
    yearnum = models.IntegerField(db_column='YearNum', blank=True, null=True)  # Field name made lowercase.
    monthnum = models.IntegerField(db_column='MonthNum', blank=True, null=True)  # Field name made lowercase.
    billablehours = models.DecimalField(db_column='BillableHours', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    capturedevents = models.IntegerField(db_column='CapturedEvents', blank=True, null=True)  # Field name made lowercase.
    revenuerecovered = models.DecimalField(db_column='RevenueRecovered', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    cumulativeroi = models.DecimalField(db_column='CumulativeROI', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeEntryKPIResult'


class Timeentrykpis(models.Model):
    kpiid = models.AutoField(db_column='KPIId', primary_key=True)  # Field name made lowercase.
    reportrundate = models.DateTimeField(db_column='ReportRunDate')  # Field name made lowercase.
    startdate = models.DateField(db_column='StartDate', blank=True, null=True)  # Field name made lowercase.
    enddate = models.DateField(db_column='EndDate', blank=True, null=True)  # Field name made lowercase.
    loggedhours = models.DecimalField(db_column='LoggedHours', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    capturedhours = models.DecimalField(db_column='CapturedHours', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    capturetologgedpct = models.DecimalField(db_column='CaptureToLoggedPct', max_digits=7, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    billablehours = models.DecimalField(db_column='BillableHours', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    unbilledhours = models.DecimalField(db_column='UnbilledHours', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    billingcount = models.IntegerField(db_column='BillingCount', blank=True, null=True)  # Field name made lowercase.
    releasedhours = models.DecimalField(db_column='ReleasedHours', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    unreleasedhours = models.DecimalField(db_column='UnreleasedHours', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    pctmissingnarrative = models.DecimalField(db_column='PctMissingNarrative', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    pctwitherrors = models.DecimalField(db_column='PctWithErrors', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalcapturedactivities = models.IntegerField(db_column='TotalCapturedActivities', blank=True, null=True)  # Field name made lowercase.
    totaltimeentries = models.IntegerField(db_column='TotalTimeEntries', blank=True, null=True)  # Field name made lowercase.
    activitieswithouttimeentry = models.IntegerField(db_column='ActivitiesWithoutTimeEntry', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='CreatedBy', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    capturedduration = models.IntegerField(db_column='CapturedDuration', blank=True, null=True)  # Field name made lowercase.
    actualduration = models.IntegerField(db_column='ActualDuration', blank=True, null=True)  # Field name made lowercase.
    activityid = models.IntegerField(db_column='ActivityId', blank=True, null=True)  # Field name made lowercase.
    timeentryid = models.IntegerField(db_column='TimeEntryId', blank=True, null=True)  # Field name made lowercase.
    timeentryreference = models.CharField(db_column='TimeEntryReference', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    capturedduration_hourminute = models.CharField(db_column='CapturedDuration_HourMinute', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    timecardduration_hourminute = models.CharField(db_column='TimecardDuration_HourMinute', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    billable_hourminute = models.CharField(db_column='Billable_HourMinute', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    unbillable_hourminute = models.CharField(db_column='Unbillable_HourMinute', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    unbillablehours = models.DecimalField(db_column='UnbillableHours', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    billabletotal = models.IntegerField(db_column='BillableTotal', blank=True, null=True)  # Field name made lowercase.
    nonbillabletotal = models.IntegerField(db_column='NonBillableTotal', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeEntryKPIs'


class Timeentrysummary(models.Model):
    billabletotal = models.IntegerField(db_column='BillableTotal', blank=True, null=True)  # Field name made lowercase.
    nonbillabletotal = models.IntegerField(db_column='NonBillableTotal', blank=True, null=True)  # Field name made lowercase.
    lastupdated = models.DateTimeField(db_column='LastUpdated', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeEntrySummary'


class Timekeeperdata(models.Model):
    tkwdatekey = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')
    tkwdatekey1 = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    workdate = models.DateField(db_column='WorkDate')  # Field name made lowercase.
    bicatid = models.SmallIntegerField()
    targetbillable = models.SmallIntegerField(db_column='targetBillable')  # Field name made lowercase.
    isreleased = models.BooleanField(db_column='IsReleased')  # Field name made lowercase.
    releasedhours = models.SmallIntegerField(db_column='ReleasedHours')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimekeeperData'


class Timekeeperreport(models.Model):
    reportid = models.AutoField(db_column='ReportId', primary_key=True)  # Field name made lowercase.
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    workdate = models.DateField(db_column='WorkDate')  # Field name made lowercase.
    targetbillable = models.DecimalField(db_column='TargetBillable', max_digits=10, decimal_places=2)  # Field name made lowercase.
    hoursworked = models.DecimalField(db_column='HoursWorked', max_digits=10, decimal_places=2)  # Field name made lowercase.
    missinghours = models.DecimalField(db_column='MissingHours', max_digits=10, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimekeeperReport'


class Timekeeperreportt(models.Model):
    reportid = models.AutoField(db_column='ReportId', primary_key=True)  # Field name made lowercase.
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    workdate = models.DateField(db_column='WorkDate')  # Field name made lowercase.
    targetbillable = models.DecimalField(db_column='TargetBillable', max_digits=10, decimal_places=2)  # Field name made lowercase.
    hoursworked = models.DecimalField(db_column='HoursWorked', max_digits=10, decimal_places=2)  # Field name made lowercase.
    missinghours = models.DecimalField(db_column='MissingHours', max_digits=10, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimekeeperReportt'


class Topusers(models.Model):
    username = models.CharField(db_column='Username', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    totalcount = models.IntegerField(blank=True, null=True)
    getdatee = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Topusers'


class Turnaroundworkflowstate(models.Model):
    id = models.AutoField(db_column='ID')  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    workflow = models.CharField(db_column='Workflow', max_length=500, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=500, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    state = models.CharField(db_column='State', max_length=500, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TurnAroundWorkflowState'


class Usercodelists(models.Model):
    maxlength = models.TextField(db_column='maxLength', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    minlength = models.TextField(db_column='minLength', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    formattype = models.TextField(db_column='formatType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    listid = models.TextField(db_column='listId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    listindex = models.IntegerField(db_column='listIndex', blank=True, null=True)  # Field name made lowercase.
    name = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    originapplication = models.TextField(db_column='originApplication', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    screenlabel = models.TextField(db_column='screenLabel', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'UserCodeLists'


class Usercodes(models.Model):
    billablestatusid = models.TextField(db_column='billableStatusId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    closedon = models.DateTimeField(db_column='closedOn', blank=True, null=True)  # Field name made lowercase.
    default = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    defaultlinkgroupid = models.TextField(db_column='defaultLinkGroupId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    defaultvalue = models.TextField(db_column='defaultValue', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    defaultvaluelevel = models.TextField(db_column='defaultValueLevel', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dictionaryid = models.TextField(db_column='dictionaryId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ebillinghubvalidation = models.TextField(db_column='ebillinghubValidation', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    excludegroupid = models.TextField(db_column='excludeGroupId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    forcecodeid = models.TextField(db_column='forceCodeId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    includegroupid = models.TextField(db_column='includeGroupId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    listid = models.TextField(db_column='listId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    notreleasable = models.TextField(db_column='notReleasable', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    note = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    openedon = models.DateTimeField(db_column='openedOn', blank=True, null=True)  # Field name made lowercase.
    originapplication = models.TextField(db_column='originApplication', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    restrictedgroupid = models.TextField(db_column='restrictedGroupId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    restrictedmessage = models.TextField(db_column='restrictedMessage', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    unrestrictedgroupid = models.TextField(db_column='unrestrictedGroupId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    usercodeid = models.TextField(db_column='userCodeId', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    usercodeindex = models.TextField(db_column='userCodeIndex', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'UserCodes'


class Usertitles(models.Model):
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    keys = models.CharField(db_column='Keys', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    cdskey = models.CharField(db_column='CdsKey', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'UserTitles'


class Users(models.Model):
    userid = models.CharField(db_column='UserId', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    active = models.BooleanField(db_column='Active', blank=True, null=True)  # Field name made lowercase.
    emailaddress = models.CharField(db_column='EmailAddress', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    homephone = models.CharField(db_column='HomePhone', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    workphone = models.CharField(db_column='WorkPhone', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mobilephone = models.CharField(db_column='MobilePhone', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    title_id = models.IntegerField(db_column='Title_Id', blank=True, null=True)  # Field name made lowercase.
    office_id = models.IntegerField(db_column='Office_Id', blank=True, null=True)  # Field name made lowercase.
    managed = models.BooleanField(db_column='Managed', blank=True, null=True)  # Field name made lowercase.
    canlogin = models.BooleanField(db_column='CanLogin', blank=True, null=True)  # Field name made lowercase.
    lastloginon = models.DateTimeField(db_column='LastLoginOn', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    firstname = models.CharField(db_column='FirstName', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    middlename = models.CharField(db_column='MiddleName', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastname = models.CharField(db_column='LastName', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    timekeeperid = models.CharField(db_column='TimekeeperId', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dmssystemid = models.CharField(db_column='DmsSystemId', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    recordssystemid = models.CharField(db_column='RecordsSystemId', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    activedirectoryid = models.CharField(db_column='ActiveDirectoryId', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    customfieldsxml = models.IntegerField(db_column='CustomFieldsXml', blank=True, null=True)  # Field name made lowercase.
    timezoneid = models.CharField(db_column='TimeZoneId', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cdsuserkey = models.CharField(db_column='CdsUserKey', max_length=36, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cdspersonkey = models.CharField(db_column='CdsPersonKey', max_length=36, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cdsmodifiedon = models.DateTimeField(db_column='CdsModifiedOn', blank=True, null=True)  # Field name made lowercase.
    cdspersonmodifiedon = models.DateTimeField(db_column='CdsPersonModifiedOn', blank=True, null=True)  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    system_id = models.IntegerField(db_column='System_Id', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Users'


class Usersrole(models.Model):
    pk = models.CompositePrimaryKey('UserId', 'Role')
    id = models.IntegerField(db_column='Id')  # Field name made lowercase.
    userid = models.CharField(db_column='UserId', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    role = models.CharField(db_column='Role', max_length=36, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    eod_date = models.DateTimeField(db_column='EOD_Date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'UsersRole'


class Abc(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'abc'


class Sysdiagrams(models.Model):
    name = models.CharField(max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')
    principal_id = models.IntegerField()
    diagram_id = models.AutoField(primary_key=True)
    version = models.IntegerField(blank=True, null=True)
    definition = models.BinaryField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sysdiagrams'
        unique_together = (('principal_id', 'name'),)


class Tmp(models.Model):
    request_id = models.IntegerField(db_column='Request_Id')  # Field name made lowercase.
    requesttype = models.CharField(db_column='RequestType', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    request_name = models.CharField(db_column='Request Name', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    createdon = models.DateTimeField(db_column='CreatedOn', blank=True, null=True)  # Field name made lowercase.
    createdby_id = models.IntegerField(db_column='CreatedBy_Id', blank=True, null=True)  # Field name made lowercase.
    requestedby_id = models.IntegerField(db_column='RequestedBy_Id', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastactionby_id = models.IntegerField(db_column='LastActionBy_Id', blank=True, null=True)  # Field name made lowercase.
    modifiedon = models.DateTimeField(db_column='ModifiedOn', blank=True, null=True)  # Field name made lowercase.
    request_status = models.CharField(db_column='Request Status', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    clientname = models.CharField(db_column='ClientName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_id = models.TextField(db_column='Client_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mattername = models.CharField(db_column='MatterName', max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    matter_id = models.TextField(db_column='Matter_Id', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office_id = models.IntegerField(db_column='Office_Id', blank=True, null=True)  # Field name made lowercase.
    department_id = models.IntegerField(db_column='Department_Id', blank=True, null=True)  # Field name made lowercase.
    totalduration = models.CharField(db_column='TotalDuration', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hidden_client_risk_rating = models.TextField(db_column='Hidden: Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating = models.TextField(db_column='Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_client_risk_rating = models.TextField(db_column='Overview: Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_client_risk_rating = models.TextField(db_column='High: Client Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_risk_rating_details = models.TextField(db_column='Client Risk Rating Details', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    overview_matter_risk_rating = models.TextField(db_column='Overview Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    high_matter_risk_rating = models.TextField(db_column='High Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    matter_risk_rating = models.TextField(db_column='Matter Risk Rating', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    office_request = models.TextField(db_column='Office Request', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department_request = models.TextField(db_column='Department Request', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    jurisdiction_risk = models.TextField(db_column='Jurisdiction Risk', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    department = models.CharField(db_column='Department', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    office = models.CharField(db_column='Office', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientid = models.CharField(db_column='ClientId', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    client_name = models.CharField(db_column='Client Name', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    client_office = models.CharField(db_column='Client Office', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    industrycode_id = models.CharField(db_column='IndustryCode_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    openedon = models.DateTimeField(db_column='OpenedOn', blank=True, null=True)  # Field name made lowercase.
    status_id = models.CharField(db_column='Status_Id', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    closedon = models.DateTimeField(db_column='ClosedOn', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tmp'
