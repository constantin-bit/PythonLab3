import sqlite3

connection = sqlite3.connect('German-credit .db')
cursor = connection.cursor()

# Выборки по ключевым признакам
# 1. Выборка молодых заемщиков (до 25 лет) с плохой кредитной историей
# 2. Выборка крупных (> 10000) кредитов на бизнес
# 3. Выборка иностранных рабочих без телефона(TOP 20)
# 4. Выборка благонадежных клиентов без сбережений с арендованным жильём
# 5. Выборка клиентов с высокой долей платежа(TOP 15)
# 6. Выборка неженатых мужчин.
# 7. Выборка кредитов по покупке подержанного автомобиля до 1 года
# 8. Выборка долгосрочных кредитов (> 4 лет)
# 9. Выборка неблагонадежных клиентов (TOP 20).
# 10. Выборка квалифицированных специалистов в возрасте(> 60 лет), имеющие собственное жильё


# Агрегатные запросы
# 1. Средний кредит по целям
# 2. Количество заемщиков по типам жилья
# 3. Максимальный и минимальный возраст по профессиям
# 4. Процент дефолтов в зависимости от кредитной истории
# 5. Общая сумма выданных денег по статусу счета
# 6. Среднее количество иждивенцев у рисковых и нерисковых клиентов
# 7. Популярность целей кредитования у иностранных рабочих
# 8. Средний размер кредита для разных типов сбережений
# 9. Максимальная ставка рассрочки по типам рассрочных планов

# ВЫБОРКИ
# Выборка 1: Молодые заемщики (< 25 лет) с плохой кредитной историей (critical = 4)
cursor.execute('''
    SELECT id, duration, age, credit_amount, job
    FROM credits 
    WHERE credit_history = 4 AND age < 25
''')
print("\n1. Люди младше 25 лет с плохой кредитной историей:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 2: Крупные кредиты (> 10000) на бизнес (purpose = 9)
cursor.execute('''
    SELECT id, duration, credit_amount, employment_duration, target
    FROM credits 
    WHERE purpose = 9 AND credit_amount > 10000
''')
print("\n2. Крупные кредиты на бизнес:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 3: Топ-20 иностранных рабочих без телефона
cursor.execute('''
    SELECT id, duration, purpose, age, housing
    FROM credits 
    WHERE foreign_worker = 0 AND telephone = 0
    LIMIT 20
''')
print("\n3. Топ-20 иностранных рабочих без телефона:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 4: Благонадежные клиенты (credit_history = 2) без сбережений (savings = 4) с арендованным жильём (housing = 0)
cursor.execute('''
    SELECT id, age, credit_amount, duration, job
    FROM credits 
    WHERE credit_history = 2 AND savings_status = 4 AND housing = 0
''')
print("\n4. Благонадежные клиенты без сбережений с арендованным жильём:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 5: Топ-15 клиентов с высокой долей платежа (installment_rate = 4)
cursor.execute('''
    SELECT id, credit_amount, duration, installment_rate, target
    FROM credits 
    WHERE installment_rate = 4
    LIMIT 15
''')
print("\n5. Топ-15 клиентов с максимальной нагрузкой на доход:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 6: Топ-20 Выборка неженатых мужчин (personal_status = 2) с арендованным жильём (housing = 0)
cursor.execute('''
    SELECT id, age, personal_status, housing, credit_amount
    FROM credits 
    WHERE personal_status = 2 AND housing = 0
    LIMIT 20
''')
print("\n6. Выборка неженатых мужчин:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 7: Покупка подержанного автомобиля (purpose = 1) до 1 года (duration < 13)
cursor.execute('''
    SELECT id, age, credit_amount, duration, checking_status
    FROM credits 
    WHERE purpose = 1 AND duration < 13
''')
print("\n7. Кредиты на подержанные авто до 1 года:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 8: Долгосрочные кредиты (duration > 48)
cursor.execute('''
    SELECT id, duration, credit_amount, purpose, target
    FROM credits 
    WHERE duration > 48
''')
print("\n8. Долгосрочные кредиты (более 4 лет):")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 9: Топ-20 неблагонадёжных клиентов
cursor.execute('''
    SELECT id, age, credit_amount, duration, credit_history
    FROM credits 
    WHERE target = 1
    LIMIT 20
''')
print("\n9. Топ-20 неблагонадёжных клиентов:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Выборка 10: Квалифицированные специалисты (job = 2) старше 60 лет (age > 60) со своим жильем (housing = 1)
cursor.execute('''
    SELECT id, age, job, housing, credit_amount
    FROM credits 
    WHERE age > 60 AND job = 2 AND housing = 1
''')
print("\n10. Квалифицированные специалисты старше 60 со своим жильем:")
rows = cursor.fetchall()
for row in rows:
    print(row)

#АГРЕГАТНЫЕ ЗАПРОСЫ

# Запрос 1: Средний кредит по целям
cursor.execute('''
    SELECT purpose, ROUND(AVG(credit_amount), 2) AS avg_credit
    FROM credits
    GROUP BY purpose
    ORDER BY avg_credit DESC
''')
print("\n1. Средний кредит по целям:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Запрос 2: Количество заемщиков по типам жилья
cursor.execute('''
    SELECT housing, COUNT(*) AS client_count
    FROM credits
    GROUP BY housing
''')
print("\n2. Количество заемщиков по типу жилья:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Запрос 3: Максимальный и минимальный возраст по профессиям
cursor.execute('''
    SELECT job, MIN(age) AS min_age, MAX(age) AS max_age
    FROM credits
    GROUP BY job
''')
print("\n3. Мин/Макс возраст по профессиям:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Запрос 4: Процент дефолтов в зависимости от кредитной истории
cursor.execute('''
    SELECT credit_history, 
           SUM(target) AS bad_clients, 
           COUNT(*) AS total_clients,
           ROUND(SUM(target) * 100.0 / COUNT(*), 2) AS default_rate_percent
    FROM credits
    GROUP BY credit_history
''')
print("\n4. Процент дефолтов по кредитной истории:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Запрос 5: Общая сумма выданных денег по статусу счета
cursor.execute('''
    SELECT checking_status, SUM(credit_amount) AS total_issued
    FROM credits
    GROUP BY checking_status
''')
print("\n5. Общая сумма по статусу счета:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Запрос 6: Среднее количество иждивенцев у рисковых и нерисковых клиентов
cursor.execute('''
    SELECT target, ROUND(AVG(dependents), 2) AS avg_dependents
    FROM credits
    GROUP BY target
''')
print("\n6. Среднее число иждивенцев по target:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Запрос 7: Популярность целей кредитования у иностранных рабочих
cursor.execute('''
    SELECT purpose, COUNT(*) AS credit_count
    FROM credits
    WHERE foreign_worker = 0
    GROUP BY purpose
    ORDER BY credit_count DESC
''')
print("\n7. Цели у иностранных рабочих:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Запрос 8: Средний размер кредита для разных типов сбережений
cursor.execute('''
    SELECT savings_status, ROUND(AVG(credit_amount), 2) AS avg_credit
    FROM credits
    GROUP BY savings_status
''')
print("\n8. Средний кредит по типу сбережений:")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Запрос 9: Максимальная ставка рассрочки по типам рассрочных планов
cursor.execute('''
    SELECT other_installment_plans, MAX(installment_rate) AS max_rate
    FROM credits
    GROUP BY other_installment_plans
''')
print("\n9. Максимальная ставка по планам рассрочки:")
rows = cursor.fetchall()
for row in rows:
    print(row)

connection.commit()
connection.close()