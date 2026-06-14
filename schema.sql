CREATE TABLE project_students (
    id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    age INTEGER CHECK (age >= 0),
    active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE project_courses (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    difficulty TEXT NOT NULL,
    duration_hours INTEGER CHECK (duration_hours > 0),
    price NUMERIC CHECK (price >= 0),
    active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE project_enrollments (
    student_id INTEGER,
    course_id INTEGER,
    enrolled_at TIMESTAMP DEFAULT now(),
    status TEXT DEFAULT 'active',

    FOREIGN KEY (student_id) REFERENCES project_students(id),
    FOREIGN KEY (course_id) REFERENCES project_courses(id),
    PRIMARY KEY(student_id, course_id)
);

CREATE INDEX project_students_email_idx
ON project_students (email);
CREATE INDEX project_enrollments_student_id_idx
ON project_enrollments (student_id);
CREATE INDEX project_enrollments_course_id_idx
ON project_enrollments (course_id);