from django.db import models
from django.contrib.auth.models import User
# Create your models here.



class Asset(models.Model):
    asset_id = models.AutoField(primary_key=True)

    asset_name = models.CharField(max_length=255)
    asset_description = models.TextField(blank=True, null=True)
    purchase_date = models.DateField()
    purchase_cost = models.DecimalField(max_digits=10, decimal_places=2)
    asset_Status = models.CharField(max_length=50)
    asset_IsActive = models.BooleanField(default=True)
    assigned_to = models.TextField(blank=True, null=True)

    
    
    def __str__(self):
        return self.asset_name
    

class ArchieveAsset(models.Model):
    asset_id = models.AutoField(primary_key=True)
    asset_name = models.CharField(max_length=255)
    asset_description = models.TextField(blank=True, null=True)
    purchase_date = models.DateField()
    purchase_cost = models.DecimalField(max_digits=10, decimal_places=2)
    asset_Status = models.CharField(max_length=50)
    asset_IsActive = models.BooleanField(default=False)
    asset_ArchieveID = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.asset_name    





class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=150, unique=True)

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=50)
    password = models.CharField(max_length=128)
    IsActive = models.BooleanField(default=True)

    

    

    def __str__(self):
        return self.username

class UserProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    role = models.CharField(
        max_length=50,
        default="User"
    )

    IsActive = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.user.username

    

class ArchieveUser(models.Model):
    user_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=50)
    password = models.CharField(max_length=128)
    IsActive = models.BooleanField(default=False)
    user_ArchieveID = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.username


class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=255, unique=False)
    category_description = models.TextField(blank=True, null=True)
    category_IsActive = models.BooleanField(default=True)

    def __str__(self):
        return self.category_name    
    
class ArchieveCategory(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=255, unique=False)
    category_description = models.TextField(blank=True, null=True)
    category_IsActive = models.BooleanField(default=False)
    category_ArchieveID = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.category_name    
    




class Assignment(models.Model):
    assignment_id = models.AutoField(primary_key=True)
    assetId = models.ForeignKey(Asset, on_delete=models.CASCADE)
    userId = models.ForeignKey(User, on_delete=models.CASCADE)
    assigned_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)
    assignment_purpose = models.TextField(blank=True, null=True)
    assignment_status = models.CharField(max_length=50)
    assignment_IsActive = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.asset.asset_name} assigned to {self.user.username}"   
       

class ArchieveAssignment(models.Model):
    assignment_id = models.AutoField(primary_key=True)
    assetId = models.ForeignKey(Asset, on_delete=models.CASCADE)
    userId = models.ForeignKey(User, on_delete=models.CASCADE)
    assigned_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)
    assignment_purpose = models.TextField(blank=True, null=True)
    assignment_status = models.CharField(max_length=50)
    assignment_IsActive = models.BooleanField(default=False)
    assignment_ArchieveID = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.asset.asset_name} assigned to {self.user.username}"    






class Maintenance(models.Model):
    maintenance_id = models.AutoField(primary_key=True)
    assetId = models.ForeignKey(Asset, on_delete=models.CASCADE)
    maintenance_date = models.DateField()
    maintenance_type = models.CharField(max_length=50)
    maintenance_cost = models.DecimalField(max_digits=10, decimal_places=2)
    maintenance_performed_by = models.CharField(max_length=255)
    maintenance_description = models.TextField(blank=True, null=True)
    maintenance_IsActive = models.DecimalField(max_digits=10, decimal_places=2, default=True)

    def __str__(self):
        return f"{self.maintenance_type} for {self.asset.asset_name} on {self.maintenance_date}"

class ArchieveMaintenance(models.Model):
    maintenance_id = models.AutoField(primary_key=True)
    assetId = models.ForeignKey(Asset, on_delete=models.CASCADE)
    maintenance_date = models.DateField()
    maintenance_type = models.CharField(max_length=50)
    maintenance_cost = models.DecimalField(max_digits=10, decimal_places=2)
    maintenance_performed_by = models.CharField(max_length=255)
    maintenance_description = models.TextField(blank=True, null=True)
    maintenance_IsActive = models.DecimalField(max_digits=10, decimal_places=2, default=False)
    maintenance_ArchieveID = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.maintenance_type} for {self.asset.asset_name} on {self.maintenance_date}"    






class Asset_Unit(Asset):
    
    asset_unit_id = models.AutoField(primary_key=True)
    asset_type = models.CharField(max_length=255, unique=True)
    serial_number = models.CharField(max_length=255, unique=True)
    asset_warranty_expiry_date = models.DateField()

    

    def __str__(self):
        return f"{self.asset.asset_name} - {self.serial_number}"
    


class Department(models.Model):
    department_id = models.AutoField(primary_key=True)
    department_name = models.CharField(max_length=255, unique=True)
    department_description = models.TextField(blank=True, null=True)
    department_IsActive = models.BooleanField(default=True)

    def __str__(self):
        return self.department_name

class ArchieveDepartment(models.Model):
    department_id = models.AutoField(primary_key=True)
    department_name = models.CharField(max_length=255)
    department_description = models.TextField(blank=True, null=True)
    department_IsActive = models.BooleanField(default=False)
    department_ArchieveID = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.department_name        


class Location(models.Model):
    location_id = models.AutoField(primary_key=True)
    location_name = models.CharField(max_length=255, unique=True)
    location_address = models.TextField(blank=True, null=True)
    location_type = models.CharField(max_length=50)
    location_dept_fk = models.ForeignKey(Department, on_delete=models.CASCADE)
    location_description = models.TextField(blank=True, null=True)
    location_IsActive = models.BooleanField(default=True)

    def __str__(self):
        return self.location_name
        


class ArchieveLocation(models.Model):
    location_id = models.AutoField(primary_key=True)
    location_name = models.CharField(max_length=255)
    location_address = models.TextField(blank=True, null=True)
    location_type = models.CharField(max_length=50)
    location_dept_fk = models.ForeignKey(Department, on_delete=models.CASCADE)
    location_description = models.TextField(blank=True, null=True)
    location_IsActive = models.BooleanField(default=False)
    location_ArchieveID = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.location_name


