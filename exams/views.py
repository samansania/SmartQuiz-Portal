from django.shortcuts import render, redirect
from .models import Quiz, Question, Result
from .forms import QuizForm
from .forms import QuizForm, QuestionForm
def quiz_list(request):

    quizzes = Quiz.objects.all()

    return render(
        request,
        'quiz_list.html',
        {'quizzes': quizzes}
    )
def add_quiz(request):

    if request.method == 'POST':

        form = QuizForm(request.POST)

        if form.is_valid():

            quiz = form.save(commit=False)

            quiz.created_by = request.user

            quiz.save()

            return redirect('quiz_list')

    else:

        form = QuizForm()

    return render(
        request,
        'add_quiz.html',
        {'form': form}
    )
def add_question(request):

    if request.method == 'POST':

        form = QuestionForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('quiz_list')

    else:

        form = QuestionForm()

    return render(
        request,
        'add_question.html',
        {'form': form}
    )
def start_quiz(request, quiz_id):

    quiz = Quiz.objects.get(id=quiz_id)

    questions = Question.objects.filter(quiz=quiz)

    if request.method == 'POST':

        score = 0

        for question in questions:

            selected = request.POST.get(str(question.pk))

            if selected == question.correct_answer:
                score += 1

        Result.objects.create(
            user=request.user,
            quiz=quiz,
            score=score
        )

        return render(
            request,
            'result.html',
            {
                'score': score,
                'total': questions.count()
            }
        )

    return render(
        request,
        'start_quiz.html',
        {
            'quiz': quiz,
            'questions': questions
        }
    )
