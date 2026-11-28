EVENTS = [
    {
        'id': 1,
        'title': 'Хакатон по Python',
        'date': '2026-10-10',
        'place': 'Главный корпус, ауд. 301',
        'category': 'Учёба',
        'description': 'Командное соревнование: за день нужно собрать рабочее веб-приложение.',
        'image': 'events/img/hackathon.jpg',
    },
    {
        'id': 2,
        'title': 'Концерт университетского оркестра',
        'date': '2026-10-17',
        'place': 'Актовый зал',
        'category': 'Культура',
        'description': 'Осенняя программа: классика и современная музыка.',
        'image': 'events/img/concert.jpg',
    },
    {
        'id': 3,
        'title': 'Турнир по мини-футболу',
        'date': '2026-10-24',
        'place': 'Спортивный комплекс',
        'category': 'Спорт',
        'description': 'Соревнование между факультетами, регистрация команд на месте.',
        'image': 'events/img/football.jpg',
    },
]

NOTIFY_CHOICES = {
    'on': 'Включены',
    'off': 'Выключены',
}

REMIND_CHOICES = {
    '15m': 'За 15 минут',
    '1h': 'За 1 час',
    '1d': 'За 1 день',
}

CHANNEL_CHOICES = {
    'site': 'На сайте',
    'email': 'По e-mail',
    'sms': 'По SMS',
}