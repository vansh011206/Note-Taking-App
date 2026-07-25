from django.db import models


# Create your models here.
class Notes(models.Model):
    note_name = models.CharField(max_length=100)
    note_content = models.CharField(max_length=100000)
    date_at_created = models.DateField(auto_now_add=True)
    time_at_created = models.TimeField(auto_now_add=True)
    
    def __str__(self):
        return self.note_name    