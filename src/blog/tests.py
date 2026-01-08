from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import BlogPost

class BlogPostTests(APITestCase):
    def setUp(self):
        # Create a superuser/admin
        self.admin_user = User.objects.create_superuser(username='admin', password='password123')
        # Create a normal user
        self.normal_user = User.objects.create_user(username='user', password='password123')
        
        self.url = reverse('blogpost-list') # Assuming DefaultRouter names the list view 'blogpost-list'

    def test_create_post_authenticated_admin(self):
        """
        Ensure admin can create a new blog post.
        """
        self.client.force_authenticate(user=self.admin_user)
        data = {'title': 'New Post', 'content': 'Content of the new post'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(BlogPost.objects.count(), 1)
        self.assertEqual(BlogPost.objects.get().title, 'New Post')

    def test_create_post_unauthenticated(self):
        """
        Ensure unauthenticated users cannot create a post.
        """
        data = {'title': 'New Post', 'content': 'Content'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
    def test_create_post_non_admin(self):
        """
        Ensure non-admin authenticated users cannot create a post.
        """
        self.client.force_authenticate(user=self.normal_user)
        data = {'title': 'New Post', 'content': 'Content'}
        response = self.client.post(self.url, data, format='json')
        self.assertIn(response.status_code, [status.HTTP_403_FORBIDDEN, status.HTTP_401_UNAUTHORIZED]) 

    def test_list_posts_public(self):
        """
        Ensure anyone can list posts.
        """
        # Create a post as admin first
        BlogPost.objects.create(author=self.admin_user, title='Test Post', content='Test Content')
        
        response = self.client.get(self.url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
