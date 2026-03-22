from django.db import models

class HeartData(models.Model):
    date = models.DateTimeField(auto_now_add=True)
    hrv_baseline = models.FloatField()
    current_hrv = models.FloatField()
    recommendation = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.date.strftime('%Y-%m-%d')} - {self.recommendation}"