"""
Exercise: School Enrollment System
Module 3 | Lesson 8 | ~35 min

Objective:
  Build a school database with both a one-to-many relationship
  (Department -> Teacher -> Course) and a many-to-many relationship
  (Course <-> Student), using SQLAlchemy's relationship() and an
  association table.
"""

from sqlalchemy import (
    create_engine, String, Integer, ForeignKey, Table, Column, select
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
from typing import List

engine = create_engine("sqlite:///:memory:", echo=False)

class Base(DeclarativeBase):
    pass

# ── TODO: Uncomment and complete the association table ────────────────────────
# This table links students to courses (many-to-many).
# It has no extra columns — just two foreign keys, both part of the PK.
#
student_courses = Table(
    "student_courses",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id",  Integer, ForeignKey("courses.id"),  primary_key=True),
)


# ── TODO: Implement the Department model ──────────────────────────────────────
# Table name: "departments"
# Columns:
#   id   — Integer, primary key
#   name — String, required, unique
# Relationship: one department -> many teachers

class Department(Base):
    __tablename__ = "departments"
    # TODO: id, name columns
    # TODO: relationship to Teacher (back_populates="department")

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False, unique=True)

    teachers: Mapped[list["Teacher"]] = relationship(back_populates="department")

    def __repr__(self):
        return f"{self.name}"


# ── TODO: Implement the Teacher model ─────────────────────────────────────────
# Table name: "teachers"
# Columns:
#   id            — Integer, primary key
#   name          — String, required
#   department_id — Integer, ForeignKey("departments.id")
# Relationships:
#   department (many-to-one, back_populates="teachers")
#   courses    (one-to-many, back_populates="teacher")

class Teacher(Base):
    __tablename__ = "teachers"
    # TODO: columns and relationships

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))

    department: Mapped["Department"] = relationship(back_populates="teachers")
    courses: Mapped[list["Course"]] = relationship(back_populates="teacher")

    def __repr__(self):
        return f"{self.name}"


# ── TODO: Implement the Course model ──────────────────────────────────────────
# Table name: "courses"
# Columns:
#   id         — Integer, primary key
#   title      — String, required
#   teacher_id — Integer, ForeignKey("teachers.id")
# Relationships:
#   teacher  (many-to-one, back_populates="courses")
#   students (many-to-many via student_courses, back_populates="courses")

class Course(Base):
    __tablename__ = "courses"
    # TODO: columns and relationships
    # TODO: students = relationship("Student", secondary=student_courses, back_populates="courses")

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    teacher_id: Mapped[int] = mapped_column(ForeignKey("teachers.id"))

    teacher: Mapped["Teacher"] = relationship(back_populates="courses")
    students: Mapped[list["Student"]] = relationship("Student", secondary=student_courses, back_populates="courses")

    def __repr__(self):
        return f"{self.title}"


# ── TODO: Implement the Student model ─────────────────────────────────────────
# Table name: "students"
# Columns:
#   id    — Integer, primary key
#   name  — String, required
#   email — String, unique, required
# Relationship:
#   courses (many-to-many via student_courses, back_populates="students")
class Student(Base):
    __tablename__ = "students"
    # TODO: columns and relationships

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)

    courses: Mapped[list["Course"]] = relationship("Course", secondary=student_courses, back_populates="students")

    def __repr__(self):
        return f"{self.name}"


# ── Test block ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        # ── Seed: 2+ departments, 4+ teachers, 5+ courses ────────────────────
        cs   = Department(name="Computer Science")
        math = Department(name="Mathematics")
        session.add_all([cs, math])
        session.flush()

        t1 = Teacher(name="Dr. Alice Park",   department_id=cs.id)
        t2 = Teacher(name="Prof. Bob Chen",   department_id=cs.id)
        t3 = Teacher(name="Dr. Carol White",  department_id=math.id)
        t4 = Teacher(name="Prof. Dan Rivera", department_id=math.id)
        session.add_all([t1, t2, t3, t4])
        session.flush()

        c1 = Course(title="Intro to Python", teacher_id=t1.id)
        c2 = Course(title="Data Structures",  teacher_id=t1.id)
        c3 = Course(title="Web Development",  teacher_id=t2.id)
        c4 = Course(title="Calculus I",       teacher_id=t3.id)
        c5 = Course(title="Linear Algebra",   teacher_id=t4.id)
        session.add_all([c1, c2, c3, c4, c5])
        session.flush()

        # ── Seed: 6+ students with various enrollments ───────────────────────
        s1 = Student(name="Zoe Adams",   email="zoe@school.edu")
        s2 = Student(name="Raj Patel",   email="raj@school.edu")
        s3 = Student(name="Nina Brown",  email="nina@school.edu")
        s4 = Student(name="Marco Diaz",  email="marco@school.edu")
        s5 = Student(name="Yuki Tanaka", email="yuki@school.edu")
        s6 = Student(name="Olu Okafor",  email="olu@school.edu")
        session.add_all([s1, s2, s3, s4, s5, s6])
        session.flush()

        # TODO: enroll students in courses using the relationship
        # Example: s1.courses.append(c1)
        s1.courses.append(c1)
        s1.courses.append(c2)
        s1.courses.append(c3)
        s1.courses.append(c4)
        s1.courses.append(c5)
        s2.courses.append(c4)
        s2.courses.append(c3)
        s2.courses.append(c5)
        s3.courses.append(c1)
        s3.courses.append(c2)
        s4.courses.append(c4)
        s4.courses.append(c3)
        s4.courses.append(c2)
        s4.courses.append(c5)
        s5.courses.append(c1)
        s5.courses.append(c5)
        s6.courses.append(c2)
        s6.courses.append(c4)
        s6.courses.append(c1)

        session.commit()

    # ── Demo 1: each department and its teachers ────────────────────────────
    print("=== Departments and Teachers ===")
    # TODO: query all departments and print each one with its teachers

    with Session(engine) as session:
        departments = session.query(Department).all()

        for department in departments:
            print(f"\n{department}:")

            for teacher in department.teachers:
                print(f"{teacher.name}")
            
    
    # ── Demo 2: each teacher and the courses they teach ─────────────────────
    print("\n=== Teachers and Their Courses ===")
    # TODO: query all teachers and print each one with the courses they teach
    
    with Session(engine) as session:
        teachers = session.query(Teacher).all()

        for teacher in teachers:
            print(f"\n{teacher.name}")

            for course in teacher.courses:
                print(f"{course.title}")

    # ── Demo 3: each course with its enrolled students ──────────────────────
    print("\n=== Courses and Enrolled Students ===")
    # TODO: query all courses and print each one with its students
    
    with Session(engine) as session:
        courses = session.query(Course).all()

        for course in courses:
            print(f"\n{course.title}")

            for student in course.students:
                print(f"{student}")

    # ── Demo 4: each student and the courses they're enrolled in ────────────
    print("\n=== Students and Their Courses ===")
    # TODO: query all students and print each one with their courses

    with Session(engine) as session:
        students = session.query(Student).all()

        for student in students:
            print(f"\n{student.name}")

            for course in student.courses:
                print(f"{course}")

    # ── Demo 5: any course with more than 3 students ────────────────────────
    print("\n=== Courses With More Than 3 Students ===\n")
    # TODO: hint - course.students is already a Python list, so len() works.
    # No need for func.count() / group_by() here.
    
    with Session(engine) as session:
        courses = session.query(Course).all()

        for course in courses:
            if len(course.students) > 3:
                print(f"{course} ({len(course.students)} students)")
