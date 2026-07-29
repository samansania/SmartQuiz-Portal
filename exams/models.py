from django.db import models
from django.contrib.auth.models import User


class Subject(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Quiz(models.Model):

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    total_questions = models.IntegerField()

    duration = models.IntegerField(
        help_text="Duration in minutes"
    )

    def __str__(self):
        return self.title
   

class Question(models.Model):

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)

    question = models.TextField()

    option1 = models.CharField(max_length=200)

    option2 = models.CharField(max_length=200)

    option3 = models.CharField(max_length=200)

    option4 = models.CharField(max_length=200)

    correct_answer = models.CharField(max_length=200)

    def __str__(self):
        return self.question


class Result(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)

    score = models.IntegerField()

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username