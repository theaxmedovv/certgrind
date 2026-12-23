# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

**Bilimdon** is a school quiz platform in the style of Kahoot, with live rooms over WebSocket. It also has self-study sections: practice tests, PCEP exam prep, Python/HTML/CSS lessons and a grade journal. Everything runs in one Django 5 project (`config`) with one database. `README.md` (in Uzbek) covers features, setup and the management commands in detail. Read it before you change a feature you don't know.

## Language and conventions

- The user writes in Uzbek, so reply in Uzbek.
- UI text, URLs (`/darslar/`, `/mashq/`, `/panel/baholash/`), comments, docstrings and commit messages are all in Uzbek (Latin script, `o'`/`g'`). Keep new code consistent with this.
- Commit messages are short, plain Uzbek sentences, optionally with a section prefix (e.g. `PCEP: ...`).

## Local environment (Windows)

- Use the venv interpreter: `.venv/Scripts/python.exe`. It runs Python 3.14 here, while the README targets 3.12 on Mac.
- PostgreSQL must be running locally (DB `test_oyindb`, credentials in `.env`). On Windows, `config/settings.py` prepends `C:\Program Files\PostgreSQL\*\bin` to PATH so psycopg can find `libpq.dll`. The fallback `DEV_SQLITE=True` uses `db.sqlite3`.
- `.env` sets `DEV_NO_REDIS=True`. This means an in-memory channel layer, locmem cache, eager Celery and DB-based ranking. No Redis or Celery worker is needed, but it only works with a **single process**. Without Celery, timer deadlines are checked lazily on the server.

## Commands

```bash
.venv/Scripts/python.exe manage.py runserver 127.0.0.1:8001      # dev server (HTTP + WebSocket via daphne); preview config "bilimdon" in .claude/launch.json
.venv/Scripts/python.exe -m pytest                                # all tests
.venv/Scripts/python.exe -m pytest quiz/test_web.py               # one file
.venv/Scripts/python.exe -m pytest quiz/test_web.py::test_name    # one test (or -k "pattern")
.venv/Scripts/python.exe -m pytest lessons pcep/test_lessons.py   # after editing any lesson / PCEP darslik .md
.venv/Scripts/python.exe manage.py makemigrations && .venv/Scripts/python.exe manage.py migrate
.venv/Scripts/python.exe manage.py seed_demo                      # demo teacher ustoz/ustoz12345, classes, questions
```

There is no linter config and no frontend build step.

## Tests

- `pytest.ini` uses `config.test_settings`: in-memory channels, locmem cache, `RANKING_BACKEND="db"`, eager Celery, MD5 hasher. Tests still need PostgreSQL, because pytest-django creates a `test_` database.
- Test files are `tests.py` and `test_*.py` inside each app. Shared helpers: `students.factories.make_student(school_class, ...)` and `quiz.tests.make_questions`.
- Lesson and PCEP content tests **execute every code example with real Python**. They compare each result with the ```` ```output ```` block and the quiz answers. So when you edit lesson Markdown, the shown output must be exactly right. `pcep/test_extra_questions.py` checks answers to PCEP questions the same way.

## Architecture

### URL layout and two separate auth systems
- `config/urls.py` mounts teacher apps under `/panel/` and student pages at `/`. `pcep/urls.py` and `lessons/urls.py` each serve **both** sides: student pages at `/pcep/...` and `/darslar/...`, teacher pages at `/panel/pcep/...` and `/panel/darslar/...`.
- **Teachers** use Django `User`, with `login_required` and login at `/accounts/login/`.
- **Students** are not Django users. They are the `students.Student` model, kept in the session under the key `student_id` and managed in `students/auth.py`: `current_student`, `student_required`, `member_required`, `login_student`. Login codes are stored only as HMAC hashes (`students/codes.py`).
- `students.auth.shell(request, ...)` picks `base_template`: `student/base.html`, or `teacher/base.html` when a teacher is previewing. Shared pages (PCEP, lessons) use `{% extends base_template %}` so they render inside either frame.

### Live quiz (`rooms` + `quiz`)
- When a room is created, the selected questions are **copied** into `RoomQuestion` (`rooms/services.snapshot_question`, which also copies images to `media/snapshots/`). Editing a `questions.Question` later does not change existing rooms.
- All game rules live in `quiz/services.py` and run server-side: scoring, per-student shuffled order, timers, freezes, power-up codes, violations, late joins. `GameError(code, message)` is the error type that reaches users.
- `quiz/consumers.py` is a thin WebSocket layer. A student socket opens only if the `?t=` token matches the `pt` cookie. A newer socket replaces older ones for the same participant. `quiz/events.py` defines the group names (teacher, students, projector, participant) and the broadcast helpers. `quiz/snapshots.py` builds the teacher and projector state.
- `quiz/tasks.py` holds the Celery tasks for finishing a room and unfreezing a student. `quiz/ranking.py` uses a Redis sorted set or the DB, depending on `RANKING_BACKEND`.
- Security rules you must keep: correct answers are never sent to the client before the test ends; answers are idempotent via `client_uuid`; points and time are computed only on the server.

### Question banks
- `questions` is the general bank: Subject → Topic → Question/QuestionOption, plus SchoolClass (with its class join code) and QuestionSet. The set generator and its distribution modes are in `questions/sets.py`. Excel import goes through `import_questions`.
- `pcep` is a **separate** bank (`PcepQuestion`, `PcepModule`). Modules 1–4 are official. Extra modules 5+ get their own module test and are excluded from the mixed test and exam mode (`pcep/modules.py`).
  - `pcep/question_service.py` is the only layer for validating and saving PCEP questions. The form, Excel import and export all go through it.
  - `pcep/fingerprint.py` is Django-free and migrations use it for duplicate detection. Changing the formula breaks duplicate detection against existing rows.
  - User-supplied Python runs only through `pcep/sandbox.run_python` (subprocess, `python -I`, timeout). Never use `eval`/`exec`.
  - Seed data is in `pcep/data/*.json`. Question authoring rules are in `docs/pcep/`.

### Content-as-files lessons
- Courses are folders of `NN-slug.md` files with front matter: `lessons/content/` (Python, 22 lessons), `lessons/html/` and `lessons/css/`. They are registered as `Course` objects in `lessons/content.py`. That module's docstring is the **format spec**: special fenced blocks `python`/`py`/`output`/`stdin`/`quiz`/`solution`/`html`, and for HTML/CSS exactly 2 Oson + 2 O'rtacha + 1 Qiyin tasks.
- `lessons/frontend/` is the old combined HTML+CSS course. `LessonProgress.Course.FRONTEND` is kept only for old progress records.
- Lesson code runs **in the browser** (Pyodide from a CDN; HTML in a sandboxed iframe). The server never executes lesson code.
- PCEP "darsliklar" (`pcep/lessons.py`, files in `pcep/darsliklar/{uz,en}/`) reuse the `lessons.content` renderer. Each lesson has a uz/en file pair, and students see only the ones a teacher opened (`PcepLessonOpen`).

### Other apps
- `students`: student accounts, practice tests (`practice.py`), stats and analytics, and the teacher-side student pages (`teacher_urls.py`, `teacher_views.py`).
- `stats`: room results.
- `journal`: daily colour grades per class.
- `accounts`: teacher login and settings, the `{% active %}` template tag (`templatetags/ui.py`), and the lazy `panel` context processor.

### Frontend
- Server-rendered Django templates with Tailwind (CDN), Alpine.js, Chart.js and GSAP. No bundler.
- Colour tokens are CSS variables in `static/css/app.css`, wired into the Tailwind config in `templates/base.html`. Student and teacher frames are `templates/student/base.html` and `templates/teacher/base.html`.

### Deployment
- `config/asgi.py` with daphne is required for WebSockets. `passenger_wsgi.py` is the WSGI entry for Passenger hosting.
- `CSRF_TRUSTED_ORIGINS` and `ALLOWED_HOSTS` come from `.env`.
