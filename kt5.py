import datetime

class TaskManager:
    def __init__(self, filename="tasks.txt"):
        self.filename = filename
        self.tasks = []
        self.current_date = datetime.date(2023, 12, 20)
        
    def load_tasks(self):
        self.tasks = []
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                for line in file:
                    line = line.strip()
                    if line and '|' in line:
                        name, date_str = line.split('|', 1)
                        try:
                            task_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
                            self.tasks.append({
                                'name': name,
                                'date': task_date
                            })
                        except ValueError:
                            continue
        except FileNotFoundError:
            print("Файл с задачами не найден!")
            return False
        return True
    
    def calculate_days_difference(self, task_date):
        return (task_date - self.current_date).days
    
    def display_tasks(self):
        past_tasks = []
        current_tasks = []
        future_tasks = []
        
        for task in self.tasks:
            days_diff = self.calculate_days_difference(task['date'])
            
            if days_diff < 0:
                past_tasks.append((task, abs(days_diff)))
            elif days_diff == 0:
                current_tasks.append((task, days_diff))
            else:
                future_tasks.append((task, days_diff))
        
        print("=" * 50)
        print("МОИ ТЕКУЩИЕ ЗАДАЧИ")
        print("=" * 50)
        print()
        
        # Просроченные задачи
        if past_tasks:
            print("ПРОШЛО:")
            for task, days in past_tasks:
                print(f"Прошло {days} дней от {task['name']}")
            print()
        
        # Текущие задачи
        if current_tasks:
            print("ПРОИСХОДИТ СЕЙЧАС:")
            for task, days in current_tasks:
                print(f"Прино шаз происходит {task['name']}")
            print()
        
        # Будущие задачи
        if future_tasks:
            print("ОСТАЛОСЬ:")
            for task, days in future_tasks:
                print(f"Осталось {days} дней до {task['name']}")
            print()
    
    def add_task(self, name, date_str):
        try:
            task_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
            new_task = f"{name}|{date_str}\n"
            
            with open(self.filename, 'a', encoding='utf-8') as file:
                file.write(new_task)
            
            print(f"Задача '{name}' успешно добавлена!")
            return True
        except ValueError:
            print("Ошибка: неверный формат даты. Используйте ГГГГ-ММ-ДД")
            return False
    
    def update_current_date(self, new_date_str):
        try:
            self.current_date = datetime.datetime.strptime(new_date_str, '%Y-%m-%d').date()
            print(f"Текущая дата обновлена на: {self.current_date}")
            return True
        except ValueError:
            print("Ошибка: неверный формат даты. Используйте ГГГГ-ММ-ДД")
            return False

def main():
    task_manager = TaskManager()
    
    if not task_manager.load_tasks():
        return
    
    while True:
        print("\n" + "=" * 50)
        print("НАПОМИНАЛКА - ГЛАВНОЕ МЕНЮ")
        print("=" * 50)
        print("1. Показать все задачи")
        print("2. Добавить новую задачу")
        print("3. Обновить текущую дату")
        print("4. Выйти")
        print("=" * 50)
        
        choice = input("Выберите действие (1-4): ").strip()
        
        if choice == '1':
            task_manager.display_tasks()
            print(f"\nОбновлено: {task_manager.current_date.strftime('%d.%m.%Y')}")
            
        elif choice == '2':
            print("\n" + "=" * 30)
            print("ДОБАВЛЕНИЕ НОВОЙ ЗАДАЧИ")
            print("=" * 30)
            name = input("Введите название задачи: ").strip()
            date_str = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
            
            if name and date_str:
                if task_manager.add_task(name, date_str):
                    task_manager.load_tasks()
            else:
                print("Ошибка: название и дата не могут быть пустыми!")
                
        elif choice == '3':
            print("\n" + "=" * 30)
            print("ОБНОВЛЕНИЕ ТЕКУЩЕЙ ДАТЫ")
            print("=" * 30)
            new_date = input("Введите новую дату (ГГГГ-ММ-ДД): ").strip()
            if new_date:
                if task_manager.update_current_date(new_date):
                    task_manager.load_tasks()
            else:
                print("Ошибка: дата не может быть пустой!")
                
        elif choice == '4':
            print("До свидания!")
            break
            
        else:
            print("Ошибка: выберите действие от 1 до 4!")

if __name__ == "__main__":
    main()
