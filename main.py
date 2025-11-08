import smtplib
import os
from dotenv import load_dotenv

load_dotenv()
EMAIL_USER = os.getenv('EMAIL_USER')
EMAIL_PASS = os.getenv('EMAIL_PASS')


text = """Привет, %friend_name%! %my_name% приглашает тебя на сайт %website%!

%website% — это новая версия онлайн-курса по программированию. 
Изучаем Python и не только. Решаем задачи. Получаем ревью от преподавателя. 

Как будет проходить ваше обучение на %website%? 

→ Попрактикуешься на реальных кейсах. 
Задачи от тимлидов со стажем от 10 лет в программировании.
→ Будешь учиться без стресса и бессонных ночей. 
Задачи не «сгорят» и не уйдут к другому. Занимайся в удобное время и ровно столько, сколько можешь.
→ Подготовишь крепкое резюме.
Все проекты — они же решение наших задачек — можно разместить на твоём GitHub. Работодатели такое оценят. 

Регистрируйся → %website%  
На курсы, которые еще не вышли, можно подписаться и получить уведомление о релизе сразу на имейл."""
website = 'https://dvmn.org/profession-ref-program/denissohin2771/mHObx/'
my_name = 'Денис'
friend_name = 'Саня'
text = text.replace('%website%', website)
text = text.replace('%friend_name%', friend_name)
text = text.replace('%my_name%', my_name)

letter = f"""\
From: {EMAIL_USER}
To: {EMAIL_USER}
Subject: Приглашение
Content-Type: text/plain; charset="UTF-8"

{text}
"""

server = smtplib.SMTP_SSL('smtp.yandex.ru', 465)
server.login(EMAIL_USER, EMAIL_PASS)
server.sendmail(EMAIL_USER, EMAIL_USER, letter.encode('utf-8'))
server.quit()

print(letter)
