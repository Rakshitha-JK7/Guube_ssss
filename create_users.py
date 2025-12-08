"""
Script to create default users in the database.
Run this with: python manage.py shell < create_users.py
"""
from django.contrib.auth.models import User

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@guube.com', 'admin123')
    print("✓ Superuser created: username='admin', password='admin123'")
else:
    print("✓ Superuser 'admin' already exists")

# Create regular test user
if not User.objects.filter(username='testuser').exists():
    User.objects.create_user('testuser', 'test@guube.com', 'test123')
    print("✓ Test user created: username='testuser', password='test123'")
else:
    print("✓ Test user 'testuser' already exists")

print("\n=== Login Credentials ===")
print("Admin: username='admin', password='admin123'")
print("User: username='testuser', password='test123'")
