from django.db import migrations
from django.contrib.auth.hashers import make_password
import sys

def create_mock_data(apps, schema_editor):
    if 'test' in sys.argv:
        return

    User = apps.get_model('blog', 'User')
    Post = apps.get_model('blog', 'Post')
    Comment = apps.get_model('blog', 'Comment')

    user1 = User.objects.create(username='Gena', password=make_password('pass123'))
    user2 = User.objects.create(username='Cheburashka', password=make_password('pass123'))

    post1 = Post.objects.create(title='Test', content='Test content', author=user1)

    comment1 = Comment.objects.create(text='Test comment', author=user2, post=post1)

    post1.likes.add(user2)

class Migration(migrations.Migration):
    dependencies = [
        ('blog', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_mock_data),
    ]
