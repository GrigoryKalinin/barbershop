import boto3
import os
from zipfile import ZipFile
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'barbershop.settings')
django.setup()

# Получаем переменные окружения
s3_settings = {
    'aws_access_key_id': os.environ.get('S3_ACCESS_KEY'),
    'aws_secret_access_key': os.environ.get('S3_SECRET_KEY'),
    'endpoint_url': os.environ.get('S3_ENDPOINT_URL'),
    'region_name': 'ru-1'
}

def setup_deployment():
    try:
        s3_client = boto3.client('s3', **s3_settings)
        bucket_name = os.environ.get('S3_BUCKET_NAME')
        
        # Скачиваем файлы
        s3_client.download_file(bucket_name, 'db_dump.json', 'db_dump.json')
        s3_client.download_file(bucket_name, 'media.zip', 'media.zip')
        
        # Распаковываем медиа
        with ZipFile('media.zip', 'r') as zip_ref:
            zip_ref.extractall('media')
        
        # Загружаем данные в БД
        os.system('python manage.py loaddata db_dump.json')
        
        # Очистка
        os.remove('db_dump.json')
        os.remove('media.zip')
        
        print("Deployment setup completed successfully!")
        
    except Exception as e:
        print(f"Error during deployment setup: {str(e)}")
        raise e

if __name__ == '__main__':
    setup_deployment()