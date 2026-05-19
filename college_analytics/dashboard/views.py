from django.shortcuts import render
from .models import InstagramStat, ReviewStat, Review


def index(request):

    instagram_stats = InstagramStat.objects.all()
    review_stats = ReviewStat.objects.all()
    reviews = Review.objects.all()

    positive_count = Review.objects.filter(
        sentiment='positive'
    ).count()

    neutral_count = Review.objects.filter(
        sentiment='neutral'
    ).count()

    negative_count = Review.objects.filter(
        sentiment='negative'
    ).count()

    context = {
        'instagram_stats': instagram_stats,
        'review_stats': review_stats,
        'reviews': reviews,

        'positive_count': positive_count,
        'neutral_count': neutral_count,
        'negative_count': negative_count,
    }

    return render(request, 'index.html', context)