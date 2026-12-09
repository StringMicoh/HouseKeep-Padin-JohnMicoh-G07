# HouseKeep — Household Maintenance Management System

A Django full-stack web application designed to help household users organize and manage their household maintenance activities. HouseKeep provides account management, role-based dashboards, and maintenance task tracking using PostgreSQL for data persistence.

## Live Deployment

**Deployment URL:** https://housekeep-cbqe.onrender.com/

HouseKeep is deployed on Render and uses a hosted PostgreSQL database through Supabase. The application is publicly accessible over HTTPS. The Render Free web service may spin down after inactivity, so the first request after a period without traffic can take longer while the service starts.

## Implemented Features

### Project Development 1 — Account Management
- Account registration with required-field, email-format, unique username/email, and password confirmation validation.
- Secure password hashing using Django authentication.
- Login and logout with session handling and feedback messages.
- Two user roles: **Administrator** and **Household User**.
- Separate role-based dashboards with server-side access restrictions.
- Profile viewing and updating for the currently logged-in user.
- Optional profile photo upload.
- Django Admin for account administration.

### Project Development 2 — Maintenance Task Management
- Create maintenance tasks with task name, description, category, and due date.
- View a list of personally created maintenance tasks.
- View individual task details.
- Update existing maintenance tasks.
- Delete maintenance tasks.
- Mark maintenance tasks as completed.
- Automatically create a Maintenance History record when a task is completed.
- Store completion date and time, including optional completion notes.
- Validate required task information and display error messages.
- Restrict users to viewing and managing their own maintenance tasks.
- Display task summaries and completion rate on the Household User Dashboard.

### Project Development 3 — Hardening of Core Features
- Improved server-side form validation and error handling.
- Added non-field error display to the profile form.
- Improved signup template error/help-text handling by removing unsafe rendering.
- Added custom 404 and 500 error templates.
- Added automated tests for maintenance task validation, authentication requirements, task ownership, invalid task IDs, and completion behavior.
- Added tests confirming that users cannot update or delete another user's maintenance task.
- Added a test confirming that completing a task through a GET request is rejected.
- Retained the existing Maintenance Task Management scope without introducing new application modules.

## User Roles

| Role | Access |
|---|---|
| Administrator | Administrator Dashboard, account statistics, account administration, and own profile |
| Household User | Household Dashboard, profile management, and personal maintenance task management |

## Test Accounts

The following test accounts are provided for evaluation. These are test credentials only; do not use personal passwords for public demonstration accounts.

| Role | Username | Test Password |
|---|---|---|
| Administrator | `micoh` | `supermicoh` |
| Household User | `john` | `johnlopez123` |

## Technologies Used

- Python 3.15.2
- Django 6.1.3
- PostgreSQL / Supabase
- psycopg
- HTML and CSS
- Bootstrap 5
- JavaScript

## Requirements

- Python 3.15.2
- PostgreSQL 15+ or a configured Supabase PostgreSQL database
- Git
- Internet connection for Bootstrap CDN styling

## Windows Setup (PowerShell or CMD)

1. Clone the repository:

   ```bash
   git clone https://github.com/StringMicoh/HouseKeep-Padin-JohnMicoh-G07.git
   cd HouseKeep-Padin-JohnMicoh-G07
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the required dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Configure the environment variables:

   - Copy `.env.example` and rename the copy to `.env`.
   - Set a secure Django `SECRET_KEY`.
   - Set `DEBUG=True` for local development.
   - Configure `ALLOWED_HOSTS`.
   - Enter the PostgreSQL database name, username, password, host, and port.
   - Keep `.env` private and do not commit it to GitHub.

5. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

6. Check the Django project configuration:

   ```bash
   python manage.py check
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open the application:

   `http://127.0.0.1:8000/`

## Deployment Steps (Render + Supabase)

The production deployment uses Render for the Django web service and Supabase for hosted PostgreSQL. The production service is deployed from the `main` branch.

1. Create a PostgreSQL project in Supabase and obtain its connection details. Use the database host, database name, user, password, and port supplied by Supabase.
2. Create a Web Service in Render and connect this GitHub repository. Select `main` as the production branch.
3. Configure the Render build command to run the repository's `build.sh` script. The script installs `requirements.txt`, runs `collectstatic`, and applies database migrations.
4. Configure the Render start command as:

   ```bash
   gunicorn housekeep.wsgi:application
   ```

5. Add the required environment variables in the Render service settings. Do not place production secrets in source code or commit them to GitHub.

   | Variable | Production value / purpose |
   |---|---|
   | `SECRET_KEY` | A strong, private Django secret key |
   | `DEBUG` | `False` |
   | `ALLOWED_HOSTS` | `housekeep-cbqe.onrender.com` |
   | `CSRF_TRUSTED_ORIGINS` | `https://housekeep-cbqe.onrender.com` |
   | `DB_NAME` | Supabase PostgreSQL database name |
   | `DB_USER` | Supabase PostgreSQL user |
   | `DB_PASSWORD` | Supabase PostgreSQL password |
   | `DB_HOST` | Supabase PostgreSQL host |
   | `DB_PORT` | Supabase PostgreSQL port (commonly `5432`; use the value supplied by Supabase) |
   | `AWS_ACCESS_KEY_ID` | Supabase Storage S3 access key used for profile-photo storage |
   | `AWS_SECRET_ACCESS_KEY` | Supabase Storage S3 secret key |
   | `AWS_STORAGE_BUCKET_NAME` | Supabase Storage bucket name (`profile-photos`) |
   | `AWS_S3_ENDPOINT_URL` | Supabase project's S3-compatible Storage endpoint |
   | `AWS_S3_REGION_NAME` | Region configured for the Supabase Storage bucket |

6. Save the environment variables and deploy the service. The build script runs database migrations and collects static files.
7. After deployment, open the HTTPS deployment URL and test the login page, both role-specific accounts, the maintenance task feature, and profile-photo storage.
8. Confirm that the production site uses `DEBUG=False` and that invalid URLs display the custom 404 page.

**Note:** The exact database and storage credentials are private and must be obtained from the project's Supabase settings. They are intentionally not included in this README.

## Running Automated Tests

Make sure the virtual environment is active and the database configuration in `.env` is correct.

Run the complete Django test suite:

```bash
python manage.py test
```

The maintenance tests cover areas including:

- Valid and invalid maintenance task form submissions.
- Required task information.
- Task ownership when creating tasks.
- Login requirements for protected maintenance pages.
- Access restrictions for another user's task.
- Prevention of unauthorized task updates and deletions.
- Handling of invalid task IDs.
- Maintenance task completion and history creation.
- Rejection of completion requests made through GET.

The test suite should be run before merging changes into the integration branch.

## Main Routes

| Route | Purpose |
|---|---|
| `/accounts/signup/` | Create an account |
| `/accounts/login/` | Sign in |
| `/accounts/logout/` | Sign out |
| `/` | Household User Dashboard |
| `/admin-dashboard/` | Administrator Dashboard |
| `/accounts/profile/` | View and update own profile |
| `/maintenance/` | View personal maintenance tasks |
| `/maintenance/create/` | Create a maintenance task |
| `/maintenance/<id>/` | View task details |
| `/maintenance/<id>/edit/` | Update a maintenance task |
| `/maintenance/<id>/delete/` | Delete a maintenance task |
| `/maintenance/<id>/complete/` | Mark a task as completed |
| `/admin/` | Django Administration |

## Database Models

### CustomUser
Stores user account information, including username, full name, email, password, contact number, profile photo, and role.

### MaintenanceTask
Stores maintenance task information, including:
- Task name
- Description
- Category
- Status
- Due date
- Created and updated timestamps
- User ForeignKey identifying the task owner

### MaintenanceHistory
Stores completed maintenance task records, including:
- Task OneToOne relationship
- User ForeignKey
- Completion date and time
- Optional completion notes

## Business Rules and Validation

- Each registered user must have a unique email address and username.
- Passwords are securely hashed using Django authentication.
- Public registration assigns the Household User role.
- Only authenticated users can access protected pages.
- Users can only view, update, and delete their own maintenance tasks.
- Task name, category, and due date are required.
- Tasks can have Pending, Completed, or Overdue statuses.
- Completing a task automatically creates a corresponding Maintenance History record.
- A task can have only one Maintenance History record.
- Dashboard task statistics are calculated from actual database records.

## Important Implementation Notes

- `AUTH_USER_MODEL` is configured to use `accounts.CustomUser`.
- PostgreSQL credentials are loaded from environment variables using `.env`.
- The project uses Django migrations to manage database changes.
- Task ownership is enforced through user-specific database queries.
- Maintenance History is connected to MaintenanceTask through a OneToOne relationship.
- The administrator dashboard and Household User dashboard have separate access restrictions.
- Bootstrap 5 is loaded through a CDN.
- Custom 404 and 500 templates are located in the project's `templates` directory.
- Django's `DEBUG` setting is controlled through the `.env` configuration.
- `.env` and `.venv` are excluded from Git tracking through `.gitignore`.

## GitHub Repository and Branching

Repository:  
https://github.com/StringMicoh/HouseKeep-Padin-JohnMicoh-G07

The project follows a branch-based workflow:

- `main` — stable project version.
- `develop` — integration branch.
- `feature/maintenance-tasks` — Maintenance Task CRUD implementation.
- `feature/task-history` — Task completion and Maintenance History implementation.
- `fix/validation-errors` — validation and error-handling improvements.
- `hardening/server-validation` — server-side validation and error-handling improvements.
- `test/maintenance-security` — maintenance task ownership security tests.
- `docs/pd3-readme-report` — PD3 README and report documentation.

Work branches are created from `develop` and merged into `develop` through Pull Requests after review. The completed increment is then merged from `develop` into `main`.

## Security and Configuration

- Keep `.env` and database credentials private.
- Do not commit `.venv/`, `__pycache__/`, or other local environment files.
- Use Django authentication and password hashing.
- Apply server-side role and ownership checks.
- Keep `requirements.txt` updated with project dependencies.
- Use environment variables for sensitive configuration.
- Use `DEBUG=True` only for local development; production deployment should use `DEBUG=False` and an appropriate `ALLOWED_HOSTS` configuration.

## Future Development

The following items remain planned for future project increments and are not included as completed PD3 features:

- Area Management
- Household Item Management
- Appliance Management
- Schedule Management
- House Reminders
- Expanded Maintenance History features
- Dashboard analytics improvements
