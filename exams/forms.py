from django import forms
from .models import Quiz
from .models import Question

class QuizForm(forms.ModelForm):

    class Meta:
        model = Quiz

        fields = [
            'subject',
            'title',
            'total_questions',
            'duration'
        ]



class QuestionForm(forms.ModelForm):

    class Meta:

        model = Question

        fields = [
            'quiz',
            'question',
            'option1',
            'option2',
            'option3',
            'option4',
            'correct_answer'
        ]