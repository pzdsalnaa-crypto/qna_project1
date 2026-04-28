from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from qa.models import Question, Answer

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        # users
        users = []
        for i in range(1, 6):
            user, created = User.objects.get_or_create(
                username=f'user{i}'
            )
            user.set_password('test1234')
            user.save()
            users.append(user)

        # questions
        for i in range(1, 11):
            q = Question.objects.create(
                title=f'Question {i}',
                content='This is a sample question.',
                author=users[i % 5]
            )

            # answers
            for j in range(2):
                Answer.objects.create(
                    question=q,
                    content='Sample answer',
                    author=users[j]
                )

        self.stdout.write(self.style.SUCCESS('Seed data created!'))