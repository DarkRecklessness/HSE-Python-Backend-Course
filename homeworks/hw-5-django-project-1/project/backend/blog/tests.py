from django.test import TestCase

# Create your tests here.
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Post, Comment, User

# ==========================================
# 1. ТЕСТЫ ДЛЯ ПОСТОВ (PostViewSet)
# ==========================================
class PostAPITests(APITestCase):
    def setUp(self):
        self.user_author = User.objects.create_user(username='author', password='123')
        self.user_reader = User.objects.create_user(username='reader', password='123')
        
        self.post = Post.objects.create(
            title='header', 
            content='text', 
            author=self.user_author
        )
        self.url_list = '/api/posts/'
        self.url_detail = f'/api/posts/{self.post.id}/'

    def test_get_posts_list_allowed_for_any(self):
        response = self.client.get(self.url_list)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_post_by_anonymous_fails(self):
        response = self.client.post(self.url_list, {'title': 'test', 'content': 'smth'})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_post_by_authenticated_success(self):
        self.client.force_authenticate(user=self.user_reader)
        response = self.client.post(self.url_list, {'title': 'test', 'content': 'wp'})
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Post.objects.count(), 2)
        # check the auto linked author
        self.assertEqual(Post.objects.last().author, self.user_reader)

    def test_update_post_by_author_success(self):
        self.client.force_authenticate(user=self.user_author)
        response = self.client.patch(self.url_detail, {'title': 'changed header'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, 'changed header')

    def test_update_post_by_non_author_fails(self):
        self.client.force_authenticate(user=self.user_reader)
        response = self.client.patch(self.url_detail, {'title': 'hack'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_post_by_non_author_fails(self):
        self.client.force_authenticate(user=self.user_reader)
        response = self.client.delete(self.url_detail)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


# ==========================================
# 2. ТЕСТЫ ДЛЯ КОММЕНТАРИЕВ (CommentViewSet)
# ==========================================
class CommentAPITests(APITestCase):
    def setUp(self):
        self.user_author = User.objects.create_user(username='commenter', password='123')
        self.user_other = User.objects.create_user(username='other', password='123')
        self.post = Post.objects.create(title='header', content='text', author=self.user_other)
        
        self.comment = Comment.objects.create(
            text='interesting_comment', 
            post=self.post, 
            author=self.user_author
        )
        self.url_list = '/api/comments/'
        self.url_detail = f'/api/comments/{self.comment.id}/'

    def test_create_comment_authenticated(self):
        self.client.force_authenticate(user=self.user_other)
        response = self.client.post(self.url_list, {'text': 'new_comment', 'post': self.post.id})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_delete_comment_by_author(self):
        self.client.force_authenticate(user=self.user_author)
        response = self.client.delete(self.url_detail)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_comment_by_non_author_fails(self):
        self.client.force_authenticate(user=self.user_other)
        response = self.client.delete(self.url_detail)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


# ==========================================
# 3. ТЕСТЫ ДЛЯ ПОЛЬЗОВАТЕЛЕЙ (UserViewSet)
# ==========================================
class UserAPITests(APITestCase):
    def setUp(self):
        self.user_target = User.objects.create_user(username='target_user', password='123', email='test@test.com')
        self.user_hacker = User.objects.create_user(username='bad_user', password='123')
        
        self.url_list = '/api/users/'
        self.url_detail = f'/api/users/{self.user_target.id}/'

    def test_register_new_user_success(self):
        self.client.logout() 
        data = {
            'username': 'new_user',
            'email': 'new@test.com',
            'password': 'securepassword123'
        }
        response = self.client.post(self.url_list, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 3)

    def test_update_self_profile_success(self):
        self.client.force_authenticate(user=self.user_target)
        response = self.client.patch(self.url_detail, {'email': 'new_email@test.com'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user_target.refresh_from_db()
        self.assertEqual(self.user_target.email, 'new_email@test.com')

    def test_update_other_profile_fails(self):
        self.client.force_authenticate(user=self.user_hacker)
        response = self.client.patch(self.url_detail, {'email': 'hacked@test.com'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
