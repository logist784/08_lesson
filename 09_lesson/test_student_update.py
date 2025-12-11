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


@pytest.fixture(scope="function")
def student_fixture(db_session: Session):
    """Фикстура для создания тестового студента"""
    student = Student(
        name="Петр Петров",
        email="test_petr@example.com"
    )
    db_session.add(student)
    db_session.commit()
    db_session.refresh(student)
    return student


def test_update_student(db_session: Session, student_fixture: Student):
    """Тест на изменение данных студента"""
    student_id = student_fixture.id

    # Обновление данных
    student_fixture.name = "Петр Сидоров"
    student_fixture.email = "test_petr_sidorov@example.com"
    db_session.commit()
    db_session.refresh(student_fixture)

    # Проверка обновленных данных
    assert student_fixture.name == "Петр Сидоров"
    assert student_fixture.email == "test_petr_sidorov@example.com"

    # Проверка через запрос к БД
    updated_student = db_session.query(Student).filter(
        Student.id == student_id
    ).first()

    assert updated_student is not None
    assert updated_student.name == "Петр Сидоров"
    assert updated_student.email == "test_petr_sidorov@example.com"
