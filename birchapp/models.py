from django.db import models


# Create your models here.
class User(models.Model):
    ROLE_CHOICES = (
        ('editor', 'Editor'),
        ('reviewer', 'Reviewer'),
        ('user', 'User'),
        ('admin', 'Admin'),
    )

    name = models.CharField(max_length=25)
    email = models.EmailField()
    password = models.CharField(max_length=10)
    otp = models.IntegerField(default=1234)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')

    def __str__(self):
        return self.email

class Contact(models.Model):
    name = models.CharField(max_length=25)
    email = models.EmailField()
    subject = models.CharField(max_length=50)
    message = models.TextField(max_length=150)

    def __str__(self):
        return self.name

class Books(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=30)
    upload = models.FileField(upload_to='uploads/')

    def __str__(self):
        return self.title
    
class Courses(models.Model):
    title = models.CharField(max_length=25)
    description = models.CharField(max_length=250)

    def __str__(self):
        return self.title
    
# class Diploma(models.Model):
#     title = models.CharField(max_length=200)
#     credits = models.IntegerField()
#     duration = models.CharField(max_length=50)
#     fees = models.DecimalField(max_digits=10, decimal_places=2)

#     def __str__(self):
#         return self.title

class Redem(models.Model):
    code = models.CharField(max_length=50, unique=True)
    redeemed = models.BooleanField(default=False)
    redeemed_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    redeemed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.code
    
class Enrollform(models.Model):
    first_name= models.CharField(max_length=70)
    last_name = models.CharField(max_length=70)
    address = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=20)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=30)
    country = models.CharField(max_length=30)
    pincode = models.IntegerField()
    email = models.EmailField()
    mobile = models.IntegerField()
    course = models.CharField(max_length=50)

    def __str__(self):
        return self.course
    
class Event(models.Model):
    EVENT_TYPES = [
        ('conference', 'Conference'),
        ('webinar', 'Webinar'),
        ('workshop', 'Workshop'),
    ]
    title = models.CharField(max_length=200)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return self.title
    
class EventRegistration(models.Model):
    EVENT_CHOICES = [
        ('conference', 'Conference'),
        ('webinar', 'Webinar'),
        ('workshop', 'Workshop'),
    ]
    event_type = models.CharField(max_length=20, choices=EVENT_CHOICES)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)
    event_title = models.CharField(max_length=255)
    
    def __str__(self):
        return f'{self.name} - {self.event_type} ({self.event_title})'

class Journal(models.Model):
    title = models.CharField(max_length=255)
    authors = models.CharField(max_length=255)
    volume = models.CharField(max_length=50)
    number = models.CharField(max_length=50)
    issue = models.CharField(max_length=50)
    publication_date = models.DateField()
    
    def __str__(self):
        return f"{self.volume} {self.number} {self.issue} - {self.title}"

class Archive(models.Model):
    journals = models.ForeignKey(Journal, on_delete=models.CASCADE, related_name='archives')

    def __str__(self):
        return f"Archive: {self.journals.volume} {self.journals.number} {self.journals.issue}"

class JournalArticle(models.Model):
    issue = models.ForeignKey(Journal, on_delete=models.CASCADE, related_name='articles')
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=100)
    pdf = models.FileField(upload_to='documents/pdfs/')
    html_content = models.TextField(default="")
    abstract = models.TextField()
    thumbnails = models.ImageField(upload_to='documents/thumbnails/', null=True, blank=True)
    related_content = models.TextField(null=True, blank=True)
    supplemental_material = models.FileField(upload_to='documents/supplementals/', null=True, blank=True)

    def __str__(self):
        return self.title
    
    