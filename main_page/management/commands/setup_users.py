from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Creates default users for the application'

    def handle(self, *args, **kwargs):
        # Create superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@guube.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('[OK] Superuser created: username="admin", password="admin123"'))
        else:
            # Update password if exists
            admin = User.objects.get(username='admin')
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('[OK] Superuser "admin" password updated to "admin123"'))

        # Create regular test user
        if not User.objects.filter(username='testuser').exists():
            User.objects.create_user('testuser', 'test@guube.com', 'test123')
            self.stdout.write(self.style.SUCCESS('[OK] Test user created: username="testuser", password="test123"'))
        else:
            self.stdout.write(self.style.SUCCESS('[OK] Test user "testuser" already exists'))

        self.stdout.write(self.style.WARNING('\n=== Login Credentials ==='))
        self.stdout.write('Admin: username="admin", password="admin123"')
        self.stdout.write('User: username="testuser", password="test123"')
