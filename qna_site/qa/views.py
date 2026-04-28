from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Question, Answer


def question_list(request):
    questions = Question.objects.all()
    return render(request, 'qa/question_list.html', {
        'questions': questions
    })


@login_required
def ask_question(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']

        Question.objects.create(
            title=title,
            content=content,
            author=request.user
        )
        return redirect('/')

    return render(request, 'qa/ask_question.html')


# 🔥 ЭНД ЗАСВАР
def question_detail(request, pk):
    question = get_object_or_404(Question, pk=pk)
    answers = question.answers.all()

    return render(request, 'qa/question_detail.html', {
        'question': question,
        'answers': answers
    })


@login_required
def add_answer(request, question_id):
    question = get_object_or_404(Question, id=question_id)

    if request.method == 'POST':
        content = request.POST['content']

        Answer.objects.create(
            content=content,
            question=question,
            author=request.user
        )
        return redirect(f'/question/{question_id}/')

    return render(request, 'qa/add_answer.html', {
        'question': question
    })