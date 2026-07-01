# InsiderJobs – Job Portal Management System

InsiderJobs is a full-stack Job Portal Management System that connects recruiters and job seekers through an interactive and dynamic web application.

## Features

### Recruiter

- Recruiter Registration & Login
- Add Job with Rich Text Editor
- Manage Posted Jobs
- Hide/Show Job Listings
- Delete Jobs
- View Job Applications
- Accept/Reject Applications

### Job Seeker

- Registration & Login
- Search Jobs
- Filter Jobs by Category & Location
- View Job Details
- Apply for Jobs
- Resume Upload
- Prevent Duplicate Applications
- Track Application Status
- Manage Profile
- Avatar Selection System

## Technology Stack

### Frontend
- HTML
- CSS
- Bootstrap
- JavaScript

### Backend
- Python Django

### Database
- MySQL

## Database

The system uses MySQL with three primary entities:

- User
- Job
- Application

## Project Structure

```
InsiderJobs/
│── accounts/
│── jobs/
│── templates/
│── static/
│── media/
│── manage.py
│── requirements.txt
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/InsiderJobs.git
```

2. Navigate to the project

```bash
cd InsiderJobs
```

3. Create a virtual environment

```bash
python -m venv venv
```

4. Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

5. Install dependencies

```bash
pip install -r requirements.txt
```

6. Configure MySQL database in `settings.py`.

7. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

8. Start the development server

```bash
python manage.py runserver
```

## Future Enhancements

- Recruiter company profile
- Company logo support
- Email notifications
- Saved jobs
- Interview scheduling
- Admin analytics dashboard

## Author

Tanya Sharma
