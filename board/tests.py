from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskModelTests(TestCase):
    def test_defaults(self):
        task = Task.objects.create(title="یک کار")
        self.assertEqual(task.status, Task.Status.TODO)
        self.assertEqual(task.priority, Task.Priority.MEDIUM)

    def test_advance_cycles_status(self):
        task = Task.objects.create(title="چرخه")
        self.assertEqual(task.advance(), Task.Status.DOING)
        self.assertEqual(task.advance(), Task.Status.DONE)
        self.assertEqual(task.advance(), Task.Status.TODO)

    def test_str(self):
        self.assertEqual(str(Task(title="x")), "x")


class BoardViewTests(TestCase):
    def test_index_ok(self):
        response = self.client.get(reverse("board:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "TaskBoard")

    def test_create_task(self):
        self.client.post(reverse("board:create"), {"title": "کار تستی", "priority": "high"})
        self.assertTrue(Task.objects.filter(title="کار تستی").exists())

    def test_create_ignores_blank_title(self):
        self.client.post(reverse("board:create"), {"title": "   "})
        self.assertEqual(Task.objects.count(), 0)

    def test_advance_and_delete(self):
        task = Task.objects.create(title="t")
        self.client.post(reverse("board:advance", args=[task.pk]))
        task.refresh_from_db()
        self.assertEqual(task.status, Task.Status.DOING)
        self.client.post(reverse("board:delete", args=[task.pk]))
        self.assertEqual(Task.objects.count(), 0)

    def test_api(self):
        Task.objects.create(title="a")
        response = self.client.get(reverse("board:api_tasks"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["count"], 1)
