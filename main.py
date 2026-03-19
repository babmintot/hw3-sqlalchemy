from database.engine import engine, SessionLocal, Base
from models.student import Student
import csv

def load_students_from_csv():
    db = SessionLocal()
    try:
        db.query(Student).delete()
        
        with open("students.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            count = 0
            for row in reader:
                student = Student(
                    last_name=row["Фамилия"],
                    first_name=row["Имя"],
                    faculty=row["Факультет"],
                    course=row["Курс"],
                    grade=int(row["Оценка"])
                )
                db.add(student)
                count += 1
        
        db.commit()
        print(f"Загружено {count} студентов из CSV")
        return count
    except FileNotFoundError:
        print(" Файл students.csv не найден")
        return 0
    finally:
        db.close()

def get_all_students():
    db = SessionLocal()
    try:
        students = db.query(Student).all()
        print(f"\nВсего записей: {len(students)}")
        print("\nПервые 10 студентов:")
        for s in students[:10]:
            print(f"  {s.id}. {s.last_name} {s.first_name} | {s.faculty} | {s.course} | Оценка: {s.grade}")
        return students
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 60)
    print("ДЗ: Работа с базами данных (SQLAlchemy + Alembic)")
    print("=" * 60)
    
    print("\n1. Загрузка данных из CSV...")
    load_students_from_csv()
    
    print("\n2. Получение всех студентов:")
    get_all_students()
    
    print("\n" + "=" * 60)
    print("Тестирование завершено!")
    print("=" * 60)