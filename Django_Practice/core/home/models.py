from django.db import models

# Create your models here.


class Department(models.Model):

    department_name = models.CharField(max_length=20)
    department_head = models.CharField(max_length=100)


class Skills(models.Model):
    skill_name = models.CharField(max_length=100)


class Students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=18)
    marks = models.FloatField(null=True, blank=True)
    gender = models.CharField(
        max_length=10,
        choices=[("Male", "Male"), ("Female", "Female")],
        # choices = [( saved in db , show to user ) , (saved in db , show to user)]
    )
    dob = models.DateField()
    image = models.ImageField(upload_to="images/")
    file = models.FileField()
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()

    # Relationship
    department = models.OneToOneField(
        Department, on_delete=models.CASCADE, null=True, blank=True
    )
    skill = models.ManyToManyField(Skills, blank=True)


class Marksheet(models.Model):
    student = models.ForeignKey(Students, on_delete=models.CASCADE)
    marksheet_link = models.URLField()
