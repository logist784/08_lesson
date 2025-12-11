import pytest
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Student


@pytest.fixture(scope="function")
def db_session():
    """Фикстура для создания сессии БД"""
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    yield session
    # Очистка после теста
    session.query(Student).filter(
        Student.email.like("test_%")
    ).delete(synchronize_session=False)
    session.commit()
    session.close()


def test_create_student(db_session: Session):
    """Тест на добавление нового студента"""
    # Создание нового студента
    new_student = Student(
        name="Иван Иванов",
        email="test_ivan@example.com"
    )

    # Добавление в БД
    db_session.add(new_student)
    db_session.commit()
    db_session.refresh(new_student)

    # Проверка, что студент создан
    assert new_student.id is not None
    assert new_student.name == "Иван Иванов"
    assert new_student.email == "test_ivan@example.com"
    assert new_student.is_deleted is False

    # Проверка через запрос к БД
    student_from_db = db_session.query(Student).filter(
        Student.id == new_student.id
    ).first()

    assert student_from_db is not None
    assert student_from_db.name == "Иван Иванов"
    assert student_from_db.email == "test_ivan@example.com"
