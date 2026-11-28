from django.shortcuts import render, redirect

from .data import EVENTS, NOTIFY_CHOICES, REMIND_CHOICES, CHANNEL_CHOICES

YEAR = 60 * 60 * 24 * 365


def get_user_settings(request):
    return {
        'notify': request.COOKIES.get('notify', 'on'),
        'remind': request.COOKIES.get('remind', '1h'),
        'channel': request.COOKIES.get('channel', 'site'),
    }


def index(request):
    context = {
        'events': EVENTS,
        'user_settings': get_user_settings(request),
        'remind_choices': REMIND_CHOICES,
        'channel_choices': CHANNEL_CHOICES,
        'notify_choices': NOTIFY_CHOICES,
    }
    return render(request, 'events/index.html', context)


def settings_page(request):
    if request.method == 'POST':
        response = redirect('index')
        response.set_cookie('notify', request.POST.get('notify', 'off'), max_age=YEAR)
        response.set_cookie('remind', request.POST.get('remind', '1h'), max_age=YEAR)
        response.set_cookie('channel', request.POST.get('channel', 'site'), max_age=YEAR)
        return response

    context = {
        'user_settings': get_user_settings(request),
        'remind_choices': REMIND_CHOICES,
        'channel_choices': CHANNEL_CHOICES,
    }
    return render(request, 'events/settings.html', context)
