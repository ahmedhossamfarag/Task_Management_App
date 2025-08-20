# Task Management & Collaboration App

(A lightweight Trello-like system with users, tasks, categories, and collaboration.)

## Project Overview

A Task Management Web App where users can:

- Register/Login (authentication).

- Create, edit, and delete tasks.

- Organize tasks into projects/boards.

- Assign tasks to themselves or others.

- Track task status (To-Do, In Progress, Done).

## Features
### Core Features
#### User Authentication

- Signup, login, logout, password reset.

- Profile page (username, email, avatar).

#### Tasks

- Create, edit, delete tasks.

- Fields: title, description, status, due date, priority.

- Default statuses: To Do, In Progress, Done.

#### Projects / Boards

- Users can create "Projects" (like categories).

- Each project has multiple tasks.

- A user can only see their own projects.

#### UI

- Simple dashboard: List all projects and tasks.

### Collaboration

#### Multi-User Projects

- Project owner can invite others (by email/username).

- Permissions: Admin (edit everything), Member (edit assigned tasks).

- Assignments

- Assign tasks to project members.

- Filter tasks by assigned user.

### Nice-to-Have

#### Kanban Board View

- Drag & drop tasks between columns (To Do → Done).

#### Notifications

- Email notification when assigned to a task.

- On-site notifications for task updates.

#### REST API

- Expose endpoints for projects and tasks.  
        Example: /api/tasks/ → returns JSON.

#### Search & Filters

- Filter tasks by status, due date, assignee.

## Tech & Tools

Backend: Django + Django REST Framework (later).

Frontend: Django Templates (start simple). Later you can add React/Vue if you like.

Database: SQLite (dev) → PostgreSQL (prod).

Auth: Django’s built-in auth.

Styling: TailwindCSS or Bootstrap (keep it clean).

Deployment: Render / Railway / Heroku (free & simple).