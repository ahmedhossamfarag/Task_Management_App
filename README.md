# Task Management & Collaboration App

(A lightweight Trello-like system with users, tasks, categories, and collaboration.)

## Project Overview

A Task Management Web App where users can:

- Register/Login (authentication).

- Create, edit tasks.

- Organize tasks into projects/boards.

- Assign tasks to themselves or others.

- Track task status (Pending, In Progress, Completed).

## Features
### Core Features
#### User Authentication

- Signup, login, logout.

#### Tasks

- Create, edit tasks.

- Fields: title, description, status, due date.

- Default statuses: Pending, In Progress, Completed.

#### Projects / Boards

- Users can create "Projects" (like categories).

- Each project has multiple tasks.

- A user can only see their own projects.

#### UI

- Simple dashboard: List all projects and tasks.

### Collaboration

#### Multi-User Projects

- Project owner can add others (by username).

- Permissions: Owner (edit everything), Member (edit assigned tasks).

- Assignments

- Assign tasks to project members.

### Nice-to-Have

#### Kanban Board View

- Drag & drop tasks between columns (Pending, In Progress, Completed).

#### Notifications

- Email notification when assigned to a task.


## Tech & Tools

Backend: Django.

Frontend: Django Templates

Database: SQLite

Auth: Django’s built-in auth.

Styling: Bootstrap.

## Screenshots
![screenshot](screenshots/1.png)
![screenshot](screenshots/2.png)
![screenshot](screenshots/3.png)
![screenshot](screenshots/4.png)