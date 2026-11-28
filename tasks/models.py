from django.db import models


class Task(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'в ожидании'
        IN_PROGRESS = 'in_progress', 'в процессе'
        COMPLETED = 'completed', 'завершено'

    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(
        max_length=20,choices=Status.choices, default=Status.PENDING
    )
    priority = models.IntegerField(default=0)  
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
