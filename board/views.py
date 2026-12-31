from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Task


def index(request):
    """Render the board with one column per status."""
    columns = [
        {"key": Task.Status.TODO, "label": "در انتظار", "tasks": Task.objects.filter(status=Task.Status.TODO)},
        {"key": Task.Status.DOING, "label": "در حال انجام", "tasks": Task.objects.filter(status=Task.Status.DOING)},
        {"key": Task.Status.DONE, "label": "انجام‌شده", "tasks": Task.objects.filter(status=Task.Status.DONE)},
    ]
    return render(request, "board/index.html", {"columns": columns, "total": Task.objects.count()})


@require_POST
def create_task(request):
    title = (request.POST.get("title") or "").strip()
    if title:
        Task.objects.create(
            title=title[:200],
            notes=(request.POST.get("notes") or "").strip(),
            priority=request.POST.get("priority") or Task.Priority.MEDIUM,
        )
    return redirect("board:index")


@require_POST
def advance_task(request, pk: int):
    task = get_object_or_404(Task, pk=pk)
    task.advance()
    return redirect("board:index")


@require_POST
def delete_task(request, pk: int):
    get_object_or_404(Task, pk=pk).delete()
    return redirect("board:index")


def api_tasks(request):
    """A tiny read-only JSON API."""
    data = [
        {
            "id": t.id,
            "title": t.title,
            "status": t.status,
            "priority": t.priority,
            "created_at": t.created_at.isoformat(),
        }
        for t in Task.objects.all()
    ]
    return JsonResponse({"count": len(data), "tasks": data})
