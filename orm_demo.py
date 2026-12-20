import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from blog.models import Author, Comment, Post

def main():
    author = Author.objects.create(name='Іван Коваленко', bio='Python та Django розробник')
    post1 = Post.objects.create(
        title='Перший пост у блозі',
        content='Вітаємо у нашому новому блозі на Django!',
        author=author,
    )
    post2 = Post.objects.create(
        title='Робота з Django ORM',
        content='Django ORM дозволяє зручно працювати з базою даних через Python.',
        author=author,
    )
    post1.add_comment(author_name='Олена', text='Дуже цікавий початок!')
    Comment.objects.create(post=post1, author_name='Максим', text='Чекаю на нові публікації.')
    post2.add_comment(author_name='Дмитро', text='ORM значно спрощує розробку.')
    post1.edit(
        title='Перший пост у блозі (оновлено)',
        content='Вітаємо у нашому новому блозі на Django! Статтю оновлено.',
    )
    for post in Post.objects.select_related('author').prefetch_related('comments'):
        print(f'Пост: {post.title} ({post.published_date:%Y-%m-%d %H:%M}) | Автор: {post.author}')
        print(f'Новий: {post.published_recently()}')
        print(f'Зміст: {post.content}')
        print('Коментарі:')
        for comment in post.comments.all():
            print(f'  - [{comment.created_date:%Y-%m-%d %H:%M}] {comment.author_name}: {comment.text}')
        print()

if __name__ == '__main__':
    main()
