from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Choice, Question, Submission


@login_required
def submit(request, course_id=None):
    if request.method == "POST":
        selected_choice_ids = request.POST.getlist("choice")
        submission = Submission.objects.create(user=request.user)
        choices = Choice.objects.filter(id__in=selected_choice_ids)
        submission.choices.set(choices)
        submission.save()
        return redirect("onlinecourse:show_exam_result", submission_id=submission.id)

    questions = Question.objects.all()
    return render(request, "onlinecourse/course_details_bootstrap.html", {
        "questions": questions,
        "course_id": course_id,
    })


@login_required
def show_exam_result(request, submission_id):
    submission = get_object_or_404(Submission, id=submission_id, user=request.user)
    total = submission.choices.count()
    correct = submission.choices.filter(is_correct=True).count()
    score = int((correct / total) * 100) if total else 0

    return render(request, "onlinecourse/exam_result.html", {
        "submission": submission,
        "score": score,
        "correct": correct,
        "total": total,
    })
