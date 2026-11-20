import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
from matplotlib.gridspec import GridSpec

##1
#Загрузка данных
columns = [
    "checking_status", "duration", "credit_history", "purpose", "credit_amount",
    "savings_status", "employment_duration", "installment_rate", "personal_status",
    "other_debtors", "present_residence", "property", "age", "other_installment_plans",
    "housing", "existing_credits", "job", "dependents", "telephone", "foreign_worker", "target"
]
data = pd.read_csv("statlog+german+credit+data/german.data", sep=r"\s+", names=columns, header=None)
data2 = data.copy()

#Проверка на пропуски данных
missing_values = data2.isnull().sum()
print(missing_values)

##2
# Описание числовых признаков (статистики, распределения)
# Разделяем признаки на числовые и категориальные для кодирования
numerical_cols = ["duration", "credit_amount", "installment_rate", "present_residence", "age", "existing_credits", "dependents"]
categorical_cols = [col for col in columns if col not in numerical_cols]

print("--- ОПИСАТЕЛЬНАЯ СТАТИСТИКА ЧИСЛОВЫХ ПРИЗНАКОВ ---")
print(data2[numerical_cols].describe().T)

print("\n--- АНАЛИЗ РАСПРЕДЕЛЕНИЯ КАТЕГОРИАЛЬНЫХ ПРИЗНАКОВ ---")
for col in categorical_cols:
    print(f"\nПризнак: {col.upper()}")
    print("-" * 40)
    counts = data2[col].value_counts() # абсолютная частота
    percentages = data2[col].value_counts(normalize=True) * 100 # относительная частота
    dist_table = pd.DataFrame({
        'Количество (чел.)': counts,
        'Доля (%)': percentages.round(2)
    })
    print(dist_table)

print("\n--- КОДИРОВАНИЕ КАТЕГОРИАЛЬНЫХ ПРИЗНАКОВ ---")
for col in categorical_cols:
    le = LabelEncoder()
    data2[col] = le.fit_transform(data2[col])

print(data2.dtypes)

##3
#Отрисовка матрицы корреляций
fig = plt.figure(figsize=(18, 14))
gs = GridSpec(2, 1, height_ratios=[12, 1], hspace=0.7, wspace=0.3)
ax1 = fig.add_subplot(gs[0, :])
sns.heatmap(data2.corr(), annot=True, cmap="coolwarm", fmt=".2f", annot_kws={"size": 8}, ax=ax1)
ax1.set_xticklabels(ax1.get_xticklabels(), rotation=45, ha='right')
ax1.set_title("Корреляция между признаками", fontsize=14)

#Группировки и агрегации по ключевым признакам
print("ГРУППИРОВКА ПО TARGET")
target_aggregation = data2.groupby("target")[["credit_amount", "duration"]].agg(['mean', 'median', 'count']).T
print(target_aggregation)

print("ГРУППИРОВКА ПО PURPOSE")
purpose_aggregation = data2.groupby("purpose")[["credit_amount", "duration"]].agg(['mean', 'count']).T
print(purpose_aggregation)

print("ГРУППИРОВКА ПО CHECKING_STATUS")
savings_aggregation = data2.groupby("checking_status")[["credit_amount", "age"]].agg(['mean', 'median']).T
print(savings_aggregation)

##4
#Пострение графиков
#Распределение целей кредита по надежности заемщика
ax2 = fig.add_subplot(gs[0, :])
pivot_data = data.groupby(['purpose', 'target']).size().unstack(fill_value=0)
pivot_data.plot(kind='bar', ax=ax2, color=['b', 'r'], width=0.8)
purpose_labels = {'A40': 'car (new)', 'A41': 'car (used)', 'A42': 'furniture', 'A43': 'radio/tv',
                  'A44': 'appliances', 'A45': 'repairs', 'A46': 'education', 'A47': 'vacation',
                  'A48': 'retraining', 'A49': 'business', 'A410': 'others'
                }
ax2.set_xticklabels([purpose_labels.get(x.get_text(), x.get_text()) for x in ax2.get_xticklabels()], rotation=45, ha='right')
ax2.set_title("Распределение кредитов по целям и надёжностям клиентов")
ax2.set_xlabel("Цель получения кредита")
ax2.set_ylabel("Количество заемщиков (чел.)")
#Зависимость суммы кредита от того, вернул ли его клиент
ax3 =fig.add_subplot(gs[0, :])
sns.boxplot(x=data2["target"], y=data2["credit_amount"], ax=ax3)
ax3.set_title("Зависимость сумма кредитов от надежности заемщика")
ax3.set_xlabel("Статус заемщика (Target)")
ax3.set_ylabel("Сумма кредита")
#Распределение возрастов по надежности заемщика
ax4 = fig.add_subplot(gs[0, :])
sns.kdeplot(x=data["age"], hue=data["target"], fill=True, common_norm=False, palette="Set1", alpha=0.5, ax=ax4)
ax4.set_title("Плотность распределения возраста в зависимости от надежности заемщика")
ax4.set_xlabel("Возраст заемщика (лет)")
ax4.set_ylabel("Плотность распределения")
#Распределение age по personal_status
ax5 =fig.add_subplot(gs[0, :])
sns.boxplot(x=data["personal_status"], y=data["age"], ax=ax5)
personal_status_labels = {'A91': 'male, divorced/separated', 'A92': 'female, divorced/separated/married', 'A93': 'male, single',
                          'A94': 'male, married/widowed', 'A95': 'female, single'
                        }
ax5.set_xticklabels([personal_status_labels.get(x.get_text(), x.get_text()) for x in ax5.get_xticklabels()], rotation=45, ha='right')
ax5.set_title("Зависимость семейного положения от возраста")
ax5.set_xlabel("Семейное положение")
ax5.set_ylabel("Возраст")
#Распределение целей кредита по длительности
ax6 = fig.add_subplot(gs[0, :])
sns.boxplot(x=data["purpose"], y=data["duration"], ax=ax6)
purpose_labels = {'A40': 'car (new)', 'A41': 'car (used)', 'A42': 'furniture', 'A43': 'radio/tv',
                  'A44': 'appliances', 'A45': 'repairs', 'A46': 'education', 'A47': 'vacation',
                  'A48': 'retraining', 'A49': 'business', 'A410': 'others'
                }
ax6.set_xticklabels([purpose_labels.get(x.get_text(), x.get_text()) for x in ax6.get_xticklabels()], rotation=45, ha='right')
ax6.set_title("Распределение кредитов по целям и длительности")
ax6.set_xlabel("Цель получения кредита")
ax6.set_ylabel("Длительность кредита")

##5
#Создание базы данных SQLite и таблицы, в которую будут записаны обработанные данные
connection = sqlite3.connect('German-credit .db')
cursor = connection.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS credits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    checking_status INTEGER NOT NULL,
    duration INTEGER NOT NULL,
    credit_history INTEGER NOT NULL,
    purpose INTEGER NOT NULL,
    credit_amount INTEGER NOT NULL,
    savings_status INTEGER NOT NULL,
    employment_duration INTEGER NOT NULL,
    installment_rate INTEGER NOT NULL,
    personal_status INTEGER NOT NULL,
    other_debtors INTEGER NOT NULL,
    present_residence INTEGER NOT NULL,
    property INTEGER NOT NULL,
    age INTEGER NOT NULL,
    other_installment_plans INTEGER NOT NULL,
    housing INTEGER NOT NULL,
    existing_credits INTEGER NOT NULL,
    job INTEGER NOT NULL,
    dependents INTEGER NOT NULL,
    telephone INTEGER NOT NULL,
    foreign_worker INTEGER NOT NULL,
    target INTEGER NOT NULL
)
''')

# Добавление строк в таблицу базы данных
data2.to_sql('credits', connection, if_exists='append', index=False)

connection.commit()
connection.close()

plt.tight_layout()
plt.show()
