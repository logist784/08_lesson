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
        name="Сергей Сергеев",
        email="test_sergey@example.com"
    )
    db_session.add(student)
    db_session.commit()
    db_session.refresh(student)
    return student


def test_delete_student(db_session: Session, student_fixture: Student):
    """Тест на удаление студента"""
    student_id = student_fixture.id

    # Проверка, что студент существует
    student_before = db_session.query(Student).filter(
        Student.id == student_id
    ).first()
    assert student_before is not None
    assert student_before.is_deleted is False

    # Удаление студента
    db_session.delete(student_fixture)
    db_session.commit()

    # Проверка, что студент удален
    student_after = db_session.query(Student).filter(
        Student.id == student_id
    ).first()
    assert student_after is None
