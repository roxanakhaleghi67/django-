# Generated initial migration for the Task model.
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Task",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200, verbose_name="عنوان")),
                ("notes", models.TextField(blank=True, verbose_name="توضیح")),
                (
                    "status",
                    models.CharField(
                        choices=[("todo", "در انتظار"), ("doing", "در حال انجام"), ("done", "انجام‌شده")],
                        default="todo",
                        max_length=10,
                        verbose_name="وضعیت",
                    ),
                ),
                (
                    "priority",
                    models.CharField(
                        choices=[("low", "کم"), ("medium", "متوسط"), ("high", "زیاد")],
                        default="medium",
                        max_length=10,
                        verbose_name="اولویت",
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="ساخته‌شده")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="به‌روزرسانی")),
            ],
            options={
                "verbose_name": "کار",
                "verbose_name_plural": "کارها",
                "ordering": ["-created_at"],
            },
        ),
    ]
