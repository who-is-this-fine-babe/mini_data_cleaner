import pandas as pd
def main():
    #1. Читаем даннвеые из CSV файла
    df = pd.read_csv("data.csv")

    #Показываем, какие вообще есть колоники
    print("Verfügbare Spalten im Datensatz:")
    print(df.columns)
    print()
    #Пишем названия колонок, которые являются числовыми
    numeric_column = "StudyTimeWeekly"
    
    #2. Удаляем строки с пропущенными значениями в этой колонке
    df = df.dropna(subset=[numeric_column])

    #3. Сортируем по этой числовой колонке
    df = df.sort_values(by=numeric_column)

    #4. Cчитаем среднее значение по этой колонке
    mean_value = df[numeric_column].mean()

    #5. Сохраняем среднее значение по этой колонке
    df.to_csv("cleanded_data.csv", index=False)

    #6. Выводим результат
    print("Durchschnittswert für '{StudyTimeWeekly}':", mean_value)

if __name__ == "__main__":
    main()
