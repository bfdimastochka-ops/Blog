from datetime import timedelta
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Author, Comment, Post

class BlogTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(name='Іван', bio='Автор блогу')
        self.post = Post.objects.create(
            title='Тестовий пост',
            content='Зміст тестового посту',
            author=self.author,
        )
    def test_create_post_and_add_comments(self):
        comment1 = self.post.add_comment(author_name='Олена', text='Перший коментар')
        comment2 = Comment.objects.create(post=self.post, author_name='Марія', text='Другий коментар')
        self.assertEqual(self.post.comments.count(), 2)
        self.assertEqual(list(self.post.comments.all()), [comment1, comment2])
        self.assertEqual(comment1.author_name, 'Олена')
        self.assertIsNotNone(self.post.published_date)
        self.assertIsNotNone(comment1.created_date)
    def test_edit_post(self):
        self.post.edit(title='Оновлена назва', content='Оновлений зміст')
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, 'Оновлена назва')
        self.assertEqual(self.post.content, 'Оновлений зміст')
    def test_published_recently(self):
        old_post = Post.objects.create(
            title='Старий пост',
            content='Текст',
            author=self.author,
            published_date=timezone.now() - timedelta(days=10),
        )
        self.assertTrue(self.post.published_recently())
        self.assertFalse(old_post.published_recently())
    def test_views(self):
        self.post.add_comment(author_name='Максим', text='Класна стаття!')
        list_resp = self.client.get(reverse('post_list'))
        detail_resp = self.client.get(reverse('post_detail', args=[self.post.pk]))
        author_resp = self.client.get(reverse('author_posts', args=[self.author.pk]))
        self.assertEqual(list_resp.status_code, 200)
        self.assertEqual(detail_resp.status_code, 200)
        self.assertEqual(author_resp.status_code, 200)
        self.assertContains(detail_resp, 'Класна стаття!')
        self.assertContains(author_resp, self.post.title)
