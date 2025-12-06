from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from Assignment.models import Assignment
from .models import Reminder

@login_required
def set_reminder(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id, created_by=request.user)

    if request.method == "POST":
        reminder_time = request.POST.get("reminder_time")

        Reminder.objects.create(
            user=request.user,
            assignment=assignment,
            subject=assignment.title,
            message=assignment.description,
            reminder_time=reminder_time,
        )

        return redirect("dashboard")

    return render(request, "notification_system/set_reminder.html", {
        "assignment": assignment
    })
