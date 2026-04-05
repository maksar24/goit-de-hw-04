# Частина 1

5 Jobs тому що Job створюється тільки при Action. Action тут - collect(). Spark розбиває pipeline на кілька Job через:

* repartition() → shuffle
* groupBy() → shuffle
* where() після aggregation → новий stage

✔️ Тому один collect() ≠ один Job
✔️ Spark створює 5 Job через shuffle і стадії

# Частина 2 

Ми додали - nuek_processed.collect(), а це вже ще один Action. Так як Spark НЕ зберігає проміжні результати автоматично, то:
1️⃣ Перший collect() → запускає ВСІ обчислення
2️⃣ Другий collect() → запускає ВСЕ З НУЛЯ 

✔️ +3 Jobs → бо весь DAG виконується ще раз

# Частина 3

Тут з’являється - .cache(). Наш nuek_processed_cached.cache() - зберігає DataFrame в пам’яті після першого виконання.
Як це працює:

1️⃣ Перший collect()
→ Spark рахує + кешує результат

2️⃣ Другий collect()
→ Spark НЕ рахує заново
→ бере дані з пам’яті

❌ Без cache:
Action → рахуємо все заново
Action → знову рахуємо 
✅ З cache:
Action → рахуємо і зберігаємо
Action → беремо з пам’яті 

## Висновки

- Кількість Jobs залежить від кількості Action та shuffle операцій
- Додавання collect() збільшує кількість Jobs, оскільки Spark повторно виконує весь DAG
- cache() дозволяє зберегти проміжні результати в пам’яті
- Використання cache() зменшує кількість обчислень і Jobs