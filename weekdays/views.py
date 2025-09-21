from django.shortcuts import render
import datetime

DAYS = {
    0: "Понедельник",
    1: "Вторник",
    2: "Среда",
    3: "Четверг",
    4: "Пятница",
    5: "Суббота",
    6: "Воскресенье",
}

DAY_BODY_CLASS = {
    0: "body-monday",
    1: "body-tuesday",
    2: "body-wednesday",
    3: "body-thursday",
    4: "body-friday",
    5: "body-saturday",
    6: "body-sunday",
}

def today(request):
    now = datetime.datetime.now()
    weekday_index = now.weekday()
    day_name = DAYS[weekday_index]
    body_class = DAY_BODY_CLASS[weekday_index]

    ctx = {
        'day_name': day_name,
        'body_class': body_class,
        'now': now,
    }
    return render(request, 'weekdays/today.html', ctx)
