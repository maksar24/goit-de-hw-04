

# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press F9 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

from pyspark.sql import SparkSession

# Створюємо сесію Spark
spark = SparkSession.builder.master("local[*]").config("spark.sql.shuffle.partitions", "2").appName("MyGoitSparkSandbox").getOrCreate()

# Завантажуємо датасет
nuek_df = spark.read.option("header", "true").option("inferSchema", "true").csv('./nuek-vuh3.csv')

nuek_repart = nuek_df.repartition(2)

nuek_processed_cached = nuek_repart.where("final_priority < 3").select("unit_id", "final_priority").groupBy("unit_id").count().cache()

# Проміжний action: collect
nuek_processed_cached.collect()

# Ось ТУТ додано рядок
nuek_processed = nuek_processed_cached.where("count>2")

nuek_processed.collect()

input("Press Enter to continue...5")

# Звільняємо пям'ять від Dataframe
nuek_processed_cached.unpersist()

# Закриваємо сесію Spark
spark.stop()
