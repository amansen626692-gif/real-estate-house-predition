import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Prediction',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('location', models.CharField(max_length=50)),
                ('area', models.FloatField()),
                ('floor', models.IntegerField()),
                ('bathrooms', models.IntegerField()),
                ('balcony', models.IntegerField()),
                ('furnishing', models.CharField(max_length=50)),
                ('transaction', models.CharField(max_length=50)),
                ('ownership', models.CharField(max_length=50)),
                ('facing', models.CharField(max_length=50)),
                ('predicted_price', models.FloatField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]
