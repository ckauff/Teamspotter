from django.core.management.base import (
    BaseCommand,
    CommandError,
)
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Create new users in the system.'

    def handle(self, *args, **kwargs):
        email, password = args

        try:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
            )
        except Exception as ex:
            raise CommandError(
                "Error creating new user %s: %s" % (
                    email,
                    ex,
                ),
            )

        self.stdout.write("Created user %s successfully." % user)
