CREATE TABLE Vacancies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    position TEXT NOT NULL,
    description TEXT
);

CREATE TABLE Candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    contacts TEXT,
    resume TEXT
);

CREATE TABLE Applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    candidate_id INTEGER NOT NULL,
    vacancy_id INTEGER NOT NULL,
    applied_date DATE DEFAULT (date('now')),
    FOREIGN KEY(candidate_id) REFERENCES Candidates(id),
    FOREIGN KEY(vacancy_id) REFERENCES Vacancies(id)
);

CREATE TABLE Interviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    application_id INTEGER NOT NULL,
    stage TEXT NOT NULL,
    date DATE,
    interviewer TEXT,
    result TEXT,
    FOREIGN KEY(application_id) REFERENCES Applications(id)
);