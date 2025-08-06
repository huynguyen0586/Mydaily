from django.db import models
from django.contrib.auth.models import User  # Import User model to link tasks and journals to users

# Model representing a daily Task
class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  
    # Link each task to a user; if user deleted, related tasks are also deleted
    title = models.CharField(max_length=200)  # Task description or title
    completed = models.BooleanField(default=False)  # Status whether task is done or not
    created_at = models.DateTimeField(auto_now_add=True)  
    # Timestamp when task was created, set automatically once on creation

    def __str__(self):
        return self.title  # Display task title when object is printed or in admin

# Model representing a daily Journal Entry
class JournalEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  
    # Link each journal entry to a user; cascade deletes with user
    content = models.TextField()  # The journal text content
    date = models.DateField(auto_now_add=True)  
    # Date of entry creation; stores only date (no time), set once automatically

    def __str__(self):
        return f"Entry on {self.date}"  # Display entry date when object is printed or in admin
