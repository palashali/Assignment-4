# Student Management System

A small Python project that demonstrates core OOP concepts.

## Class Structure

```
Student
 ├── UndergraduateStudent
 └── GraduateStudent
```

## How to Run

```bash
python3 student_management.py
```

## OOP Concepts Used

| Concept | Where |
|---|---|
| Class & Object | `Student`, `UndergraduateStudent`, `GraduateStudent` objects created in `main()` |
| Attributes | `name`, `student_id`, `email`, `age`, `department`, `semester`, `credits_completed`, `research_topic`, `supervisor` |
| Methods | `display_info()`, `calculate_result()`, `get_student_type()`, `add_marks()`, `average_marks()` |
| Inheritance | `UndergraduateStudent` and `GraduateStudent` inherit from `Student` and call `super().__init__()` |
| Polymorphism | Looping over a list of mixed students and calling `get_student_type()` / `display_info()` |
| Method Overriding | `get_student_type()` in both child classes; `calculate_result()` in `GraduateStudent` (stricter grading) |
| Method Overloading | `add_marks(*args, **kwargs)` accepts one subject, many tuples, or keyword arguments; `display_info(show_marks=False)` uses a default argument |
| Encapsulation | Private `__email` and `__marks` with getter/setter methods and a private `__set_mark()` helper |
