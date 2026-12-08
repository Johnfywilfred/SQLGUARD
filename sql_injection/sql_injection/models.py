from django.db import models

class user_tb(models.Model):
    email = models.CharField(max_length=150)
    password = models.CharField(max_length=150)
    first_name = models.CharField(max_length=150, default='')
    last_name = models.CharField(max_length=150, default='')
    phone = models.CharField(max_length=150)

class SqlInjectionIncident(models.Model):
    email_attempted = models.CharField(max_length=150)
    password_attempted = models.CharField(max_length=150)
    detected_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)
    is_sql_injection = models.BooleanField(default=False)

class Feedback(models.Model):
    user = models.ForeignKey(user_tb, on_delete=models.CASCADE)
    message = models.TextField()
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=5)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback by {self.user.first_name} {self.user.last_name} on {self.submitted_at.strftime('%Y-%m-%d')}"