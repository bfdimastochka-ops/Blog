from datetime import timedelta
from django.db import models
from django.utils import timezone

class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(default=timezone.now)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='posts', null=True, blank=True)
    class Meta:
        ordering = ['-published_date']
    def __str__(self):
        return self.title
    def published_recently(self):
        now = timezone.now()
        return now - timedelta(days=7) <= self.published_date <= now
    def add_comment(self, author_name, text):
        return Comment.objects.create(post=self, author_name=author_name, text=text)
    def edit(self, title=None, content=None):
        update_fields = []
        if title is not None:
            self.title = title
            update_fields.append('title')
        if content is not None:
            self.content = content
            update_fields.append('content')
        if update_fields:
            self.save(update_fields=update_fields)

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author_name = models.CharField(max_length=100)
    text = models.TextField()
    created_date = models.DateTimeField(default=timezone.now)
    class Meta:
        ordering = ['created_date']
    def __str__(self):
        return f'{self.author_name}: {self.text[:30]}'
