# Django User Registration System

A complete user registration and authentication system built with Django's built-in authentication framework.

## Features

- ✅ User Registration using Django's `UserCreationForm`
- ✅ User Login using Django's built-in `LoginView`
- ✅ User Logout functionality
- ✅ Protected Profile page (login required)
- ✅ Responsive and modern UI with CSS styling
- ✅ Navigation bar with dynamic menu based on authentication status

## Project Structure

```
project/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── project/                  # Project configuration
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # URL routing
│   └── wsgi.py              # WSGI configuration
├── app/                      # Main application
│   ├── __init__.py
│   ├── models.py            # Database models
│   ├── views.py             # Views (register, profile, etc.)
│   ├── urls.py              # App URL routing
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   └── templates/           # HTML templates
│       ├── base.html        # Base template with styling
│       ├── home.html        # Home page
│       ├── register.html    # Registration form
│       ├── login.html       # Login form
│       └── profile.html     # User profile (login required)
```

## Installation & Setup

### 1. Create a Virtual Environment

```bash
python -m venv venv
```

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Apply Migrations

```bash
python manage.py migrate
```

### 4. Create a Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. This is optional but useful for accessing the Django admin panel.

### 5. Run the Development Server

```bash
python manage.py runserver
```

The server will start at `http://localhost:8000`

## Usage

### Pages Available

1. **Home Page** (`http://localhost:8000/`)
   - Welcome page with links to register or login
   - Shows welcome message if user is logged in

2. **Register Page** (`http://localhost:8000/register/`)
   - Form to create a new account
   - Uses Django's built-in `UserCreationForm`
   - After successful registration, redirects to login page

3. **Login Page** (`http://localhost:8000/login/`)
   - Form to sign in with username and password
   - Uses Django's built-in `LoginView`
   - After successful login, redirects to profile page

4. **Profile Page** (`http://localhost:8000/profile/`)
   - Displays logged-in user's information
   - Only accessible to authenticated users
   - Shows username, email, first name, last name, account creation date, and last login time
   - Includes logout button

5. **Admin Panel** (`http://localhost:8000/admin/`)
   - Django admin interface for managing users and permissions
   - Requires superuser login

### User Registration Flow

1. Click "Register" on the home page
2. Fill in the registration form:
   - **Username**: Unique username for login
   - **Password**: Strong password (must meet Django's password validation)
   - **Password confirmation**: Confirm the password
3. Click "Register"
4. If successful, you'll be redirected to the login page
5. Sign in with your new credentials
6. You'll be redirected to your profile page

### User Login Flow

1. Click "Login" on the home page
2. Enter your username and password
3. Click "Sign In"
4. You'll be redirected to your profile page
5. View your account details
6. Click "Logout" to sign out

## Technical Details

### Forms Used

- **UserCreationForm**: Django's built-in form for user registration with password validation
  - Username field
  - Password field
  - Password confirmation field
  - Built-in password strength validation

### Views Used

- **Function-based view for registration** (`register`):
  - Handles GET requests to display blank form
  - Handles POST requests to save new user
  - Validates form and saves user to database
  
- **Django's built-in LoginView** (`django.contrib.auth.views.LoginView`):
  - Handles user authentication
  - Automatically redirects to profile on successful login
  
- **Function-based view for profile** (`profile`):
  - Requires login using `@login_required` decorator
  - Displays user information
  - Redirects to login page if not authenticated

### Authentication Features

- **Login Required Decorator**: The profile page uses `@login_required` to restrict access
- **CSRF Protection**: All forms include CSRF tokens
- **Password Hashing**: Django automatically hashes passwords using PBKDF2 algorithm
- **Session Management**: Django handles user sessions automatically

## Customization

### Add More User Fields

To add fields like email, phone number, etc., you can:

1. Create a custom User model or UserProfile model in `app/models.py`
2. Create a custom form extending `UserCreationForm` in a new `forms.py` file
3. Update the registration view to use the custom form

### Change the Registration Form

Edit `app/views.py` to use a custom form:

```python
from .forms import CustomUserCreationForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        # ... rest of the code
```

### Modify Styling

All CSS is in `app/templates/base.html`. You can:
- Change colors in the `<style>` section
- Add external CSS framework (Bootstrap, Tailwind, etc.)
- Create a `static/css/` directory for separate CSS files

## Security Considerations

⚠️ **Important for Production:**

1. Change `SECRET_KEY` in `project/settings.py`
2. Set `DEBUG = False` in production
3. Use a production database (PostgreSQL, MySQL, etc.)
4. Set `ALLOWED_HOSTS` to your domain
5. Use HTTPS
6. Configure proper CSRF settings
7. Enable CORS only for trusted domains
8. Use environment variables for sensitive data

## Troubleshooting

### "Port 8000 already in use"
```bash
python manage.py runserver 8001  # Use a different port
```

### "Migration errors"
```bash
python manage.py migrate --fake-initial
```

### "Template not found"
Ensure `app` is listed in `INSTALLED_APPS` in `settings.py`

### "Static files not loading"
```bash
python manage.py collectstatic
```

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Authentication System](https://docs.djangoproject.com/en/stable/topics/auth/)
- [UserCreationForm Documentation](https://docs.djangoproject.com/en/stable/topics/auth/default/#django.contrib.auth.forms.UserCreationForm)

## License

MIT License - Feel free to use this project for learning and development.
