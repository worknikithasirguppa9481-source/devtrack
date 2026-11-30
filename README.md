\# DevTrack – Issue Tracking Backend



\*\*Project Status:\*\* In Progress



DevTrack is a backend application designed to manage engineering issues and bug reports. The goal is to build a simple issue-tracking system where engineers can report issues, assign priorities, and track their progress.



\## Technology Stack



\- Python 3.9

\- Django 4.2

\- SQLite (development database)

\- Git and GitHub



\## Planned Features



\- Reporter management

\- Issue creation and tracking

\- Issue priority management

\- Issue status updates

\- Database integration

\- Backend API development and testing using Postman



\## Project Structure



```text

devtrack/

├── devtrack/

├── issues/

├── manage.py

├── .gitignore

└── README.md

```



\## Setup Instructions



1\. Clone the repository:



```bash

git clone https://github.com/worknikithasirguppa9481-source/devtrack.git

cd devtrack

```



2\. Create and activate a virtual environment:



```bash

python -m venv .venv

```



Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



3\. Install Django:



```bash

pip install Django==4.2.30

```



4\. Run database migrations:



```bash

python manage.py migrate

```



5\. Start the development server:



```bash

python manage.py runserver

```



Open `http://127.0.0.1:8000/` in your browser.



\## Development Progress



The initial Django project structure and application setup are complete. Data models, issue management functionality, and backend APIs are planned as the next development steps.



\## Author



Nikitha S



