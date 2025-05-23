from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Review
from .tg_bot import send_tg_message
from asyncio import run
from dotenv import load_dotenv
import os

load_dotenv()
TG_BOT = os.getenv('TELEGRAM_TOKEN')
TG_ID = os.getenv('TELEGRAM_CHAT_ID')

@receiver(post_save, sender=Review)
def send_review_to_tg(sender, instance, created, **kwargs):
    if created:
        url = f'http://127.0.0.1:8000/admin/core/review/{instance.id}/change/'
        is_published = 'Да' if instance.is_published else 'Нет'
        message = f"""
*Новый отзыв!*

*Имя клиента:* {instance.client_name}
*Рейтинг:* {instance.rating}
*Текст отзыва:* {instance.text}
*Опубликован:* {is_published}
*Ссылка на отзыв:* [Открыть отзыв]({url})
"""
        run(send_tg_message(TG_BOT, TG_ID, message))

