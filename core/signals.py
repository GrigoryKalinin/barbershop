from django.db.models.signals import post_save, m2m_changed
from django.dispatch import receiver
from .models import Review, Order
from .tg_bot import send_tg_message
from asyncio import run
from dotenv import load_dotenv
import os
import sys

load_dotenv()
TG_BOT = os.getenv('TELEGRAM_TOKEN')
TG_ID = os.getenv('TELEGRAM_CHAT_ID')

@receiver(post_save, sender=Review)
def send_review_to_tg(sender, instance, created, **kwargs):
    if 'loaddata' in sys.argv:
        return

    if created:
        url = f'http://brutalbarbershop.ru/admin/core/review/{instance.id}/change/'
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


@receiver(m2m_changed, sender=Order.services.through)
def send_telegram_notification(sender, instance, action, **kwargs):

    if 'loaddata' in sys.argv:
        return
    
    print(f"Signal triggered: action={action}, pk_set={kwargs.get('pk_set')}")  # для отладки
    if action == 'post_add' and kwargs.get('pk_set'):

        services = [service.name for service in instance.services.all()]

        if instance.appointment_data:
            appointment_date = instance.appointment_data.strftime("%d.%m.%Y %H:%M")
        else:
            appointment_date = 'не указана'

        url = f'http://brutalbarbershop.ru/admin/core/order/{instance.id}/change/'
        date_created = instance.date_created.strftime("%d.%m.%Y %H:%M")
        
        message = f"""
*Новая запись для {instance.master.name}* 

*Имя:* {instance.client_name} 
*Телефон:* {instance.phone} 
*Комментарий:* {instance.comment or 'не указан'}
*Мастер:* {instance.master.name} 
*Услуга:* {', '.join(services)}
*Запись на:* {appointment_date}
*Дата создания:* {date_created}
*Ссылка на запись:* [Открыть запись]({url})
"""

        run(send_tg_message(TG_BOT, TG_ID, message))
