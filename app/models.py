import uuid
from django.db import models


# Create your models here.
class Projects(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # company = models.ForeignKey("Companies", on_delete=models.CASCADE)
    company_id = models.UUIDField(
        primary_key=False, null=False
    )  # Foreign key to Companies table
    name = models.CharField(max_length=255, null=False)
    code = models.CharField(max_length=100, null=False, unique=True)
    description = models.TextField()
    project_manager = models.UUIDField(
        primary_key=False, null=False
    )  # Foreign key to Users table
    start_date = models.DateField()
    end_date = models.DateField()
    budget = models.DecimalField(decimal_places=2, max_digits=15)
    status = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    modified_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "projects"


class Asset_Groups(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255, null=False)
    code = models.CharField(max_length=50, null=False, unique=True)
    description = models.TextField(null=True, blank=True)
    category = models.CharField(max_length=50)
    icon = models.CharField(max_length=50)
    color = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    modified_at = models.DateTimeField(auto_now=True)
    modified_by = models.UUIDField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "asset_groups"


class Asset_Group_Actions(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    asset_group = models.ForeignKey(Asset_Groups, on_delete=models.CASCADE)
    workflow_id = models.UUIDField(primary_key=False, null=False)
    action_name = models.CharField(max_length=100, null=False)
    action_code = models.CharField(max_length=50, null=False, unique=True)
    description = models.TextField()
    action_type = models.CharField(max_length=50, null=False)
    requires_approval = models.BooleanField(default=False)
    estimated_duration_minutes = models.IntegerField(null=True, blank=True)
    downtime_required = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    modified_at = models.DateTimeField(auto_now=True)
    modified_by = models.UUIDField(primary_key=False, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "asset_group_actions"


class Assets(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company_id = models.UUIDField(primary_key=False, null=False)
    location_id = models.UUIDField(primary_key=False, null=False)
    asset_group = models.ForeignKey(Asset_Groups, on_delete=models.CASCADE)
    project = models.ForeignKey(Projects, on_delete=models.CASCADE)
    name = models.CharField(max_length=255, null=False)
    asset_tag = models.CharField(max_length=100, null=False, unique=True)
    serial_number = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    dt_born = models.DateField(null=True, blank=True)
    dt_expiry = models.DateField(null=True, blank=True)
    cost = models.DecimalField(decimal_places=2, max_digits=15, null=True, blank=True)
    rack_position = models.CharField(max_length=50)
    u_height = models.IntegerField(null=True, blank=True)
    power_consumption_watts = models.IntegerField(null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    mac_address = models.CharField(max_length=17, unique=True)
    status = models.CharField(max_length=50)
    notes = models.TextField()
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    modified_at = models.DateTimeField(auto_now=True)
    modified_by = models.UUIDField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "assets"


class Asset_Dependencies(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    asset = models.ForeignKey(Assets, on_delete=models.CASCADE, null=False)
    dependency_type = models.CharField(max_length=50)
    depends_on_asset_id = models.UUIDField(primary_key=False, null=True)
    is_critical = models.BooleanField(default=False)
    description = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    modified_at = models.DateTimeField(auto_now=True)
    modified_by = models.UUIDField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "asset_dependencies"
