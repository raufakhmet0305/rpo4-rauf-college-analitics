from django.db import models


class InstagramStat(models.Model):
    month = models.CharField(max_length=20)
    followers = models.IntegerField()
    engagement_rate = models.FloatField()

    def __str__(self):
        return self.month


class ReviewStat(models.Model):
    month = models.CharField(max_length=20)
    reviews_count = models.IntegerField()
    rating = models.FloatField()

    def __str__(self):
        return self.month


class Review(models.Model):
    PLATFORM_CHOICES = (
        ('Instagram', 'Instagram'),
        ('2GIS', '2GIS'),
    )

    SENTIMENT_CHOICES = (
        ('positive', 'Позитивный'),
        ('neutral', 'Нейтральный'),
        ('negative', 'Негативный'),
    )

    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES)

    author = models.CharField(max_length=100)
    text = models.TextField()

    created_at = models.DateField()

    def __str__(self):
        return f"{self.author}, ({self.platform})"