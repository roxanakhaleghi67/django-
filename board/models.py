from django.db import models


class Task(models.Model):
    class Status(models.TextChoices):
        TODO = "todo", "در انتظار"
        DOING = "doing", "در حال انجام"
        DONE = "done", "انجام‌شده"

    class Priority(models.TextChoices):
        LOW = "low", "کم"
        MEDIUM = "medium", "متوسط"
        HIGH = "high", "زیاد"

    title = models.CharField("عنوان", max_length=200)
    notes = models.TextField("توضیح", blank=True)
    status = models.CharField("وضعیت", max_length=10, choices=Status.choices, default=Status.TODO)
    priority = models.CharField("اولویت", max_length=10, choices=Priority.choices, default=Priority.MEDIUM)
    created_at = models.DateTimeField("ساخته‌شده", auto_now_add=True)
    updated_at = models.DateTimeField("به‌روزرسانی", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "کار"
        verbose_name_plural = "کارها"

    def __str__(self) -> str:
        return self.title

    def next_status(self) -> str:
        order = [self.Status.TODO, self.Status.DOING, self.Status.DONE]
        idx = order.index(self.status)
        return order[(idx + 1) % len(order)]

    def advance(self) -> str:
        self.status = self.next_status()
        self.save(update_fields=["status", "updated_at"])
        return self.status
