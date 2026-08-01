from pathlib import Path

def total_salary(path):
    sum_salary = 0
    avg_salary = 0
    try:
        file_path = Path(path)
        with open(file_path, encoding='utf-8') as file:
            salaries_lines = file.readlines()
            count = 0
            for el in salaries_lines:
                employee, salary = el.split(',')
                sum_salary += int(salary)
                count += 1
            if count == 0:
                return 0, 0
            avg_salary = sum_salary / count
            return sum_salary, avg_salary
    except FileNotFoundError:
        print("Файлу за таким шляхом не знайдено")
        return None, None

total, average = total_salary("task1/salaries.txt")
if total is not None:
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
