import random
from datetime import date, timedelta

from dashboard.models import InstagramStat, ReviewStat, Review


def run():
    # очистка
    InstagramStat.objects.all().delete()
    ReviewStat.objects.all().delete()
    Review.objects.all().delete()

    # =========================
    # INSTAGRAM (реальный рост + ускорение к концу)
    # =========================
    instagram_data = [
        ('Янв 2026', 2800, 2.4),
        ('Фев 2026', 2950, 2.6),
        ('Мар 2026', 3200, 2.9),
        ('Апр 2026', 3600, 3.1),
        ('Май 2026', 4200, 3.6),
        ('Июн 2026', 5100, 4.0),
    ]

    for month, followers, er in instagram_data:
        InstagramStat.objects.create(
            month=month,
            followers=followers,
            engagement_rate=er
        )

    # =========================
    # REVIEWS STAT (более реалистичный рост + всплеск)
    # =========================
    review_data = [
        ('Янв 2026', 10, 3.9),
        ('Фев 2026', 14, 4.0),
        ('Мар 2026', 18, 4.1),
        ('Апр 2026', 26, 4.2),
        ('Май 2026', 35, 4.3),
        ('Июн 2026', 48, 4.4),
    ]

    for month, reviews_count, rating in review_data:
        ReviewStat.objects.create(
            month=month,
            reviews_count=reviews_count,
            rating=rating
        )

    # =========================
    # REVIEWS TEXT (реалистичнее, меньше "повторов")
    # =========================
    positive_reviews = [
        'Колледж реально даёт практику, это плюс.',
        'Преподаватели объясняют доступно.',
        'Много проектов и командной работы.',
        'Хорошая база для IT-старта.',
        'Понравился подход к программированию.',
        'Есть реальные задания, а не только теория.',
        'Современные темы и технологии.'
    ]

    neutral_reviews = [
        'В целом нормально, но есть недочёты.',
        'Учёба стандартная, без сильных отличий.',
        'Иногда перегруженное расписание.',
        'Есть интересные предметы, есть скучные.'
    ]

    negative_reviews = [
        'Хотелось бы больше современного оборудования.',
        'Организация иногда подводит.',
        'Не всегда хватает практики.',
        'Некоторые темы объясняют поверхностно.'
    ]

    authors = [
        'Арман', 'Алина', 'Дамир', 'Руслан', 'Мадина',
        'Диас', 'Ерасыл', 'Аружан', 'Нурсултан', 'Мирас',
        'Ильяс', 'Айгерим', 'Санжар', 'Тимур', 'Адилет'
    ]

    platforms = ['Instagram', '2GIS']

    # =========================
    # REVIEWS GENERATION (более разнообразная динамика)
    # =========================
    for i in range(80):
        sentiment = random.choices(
            ['positive', 'neutral', 'negative'],
            weights=[65, 25, 10]
        )[0]

        if sentiment == 'positive':
            text = random.choice(positive_reviews)
        elif sentiment == 'neutral':
            text = random.choice(neutral_reviews)
        else:
            text = random.choice(negative_reviews)

        random_date = date(2026, 1, 1) + timedelta(
            days=random.randint(0, 150)
        )

        Review.objects.create(
            platform=random.choice(platforms),
            sentiment=sentiment,
            author=random.choice(authors),
            text=text,
            created_at=random_date
        )

    print("База заполнена (обновлённые реалистичные данные)")


run()