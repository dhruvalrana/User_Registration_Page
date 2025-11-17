# Quick Setup Guide

## Step-by-Step Instructions

### 1️⃣ Install Python Dependencies

Open PowerShell and navigate to the project directory:

```powershell
cd "d:\BIA\Sem - 3\New_Django\User Registration Page\project"
```

Create a virtual environment:

```powershell
python -m venv venv
```

Activate the virtual environment:

```powershell
venv\Scripts\Activate.ps1
```

If you get an error about execution policies, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again.

Install Django:

```powershell
pip install -r requirements.txt
```

### 2️⃣ Set Up the Database

Apply migrations to create the database:

```powershell
python manage.py migrate
```

### 3️⃣ (Optional) Create a Superuser

Create an admin account for accessing the Django admin panel:

```powershell
python manage.py createsuperuser
```

Follow the prompts to enter:
- Username
- Email (optional)
- Password
- Password confirmation

### 4️⃣ Run the Development Server

Start the server:

```powershell
python manage.py runserver
```

You should see output like:
```
Starting development server at http://127.0.0.1:8000/
```

### 5️⃣ Test the Application

Open your web browser and visit:

- **Home Page**: http://localhost:8000/
- **Register**: http://localhost:8000/register/
- **Login**: http://localhost:8000/login/
- **Admin Panel**: http://localhost:8000/admin/ (requires superuser)

### Test Flow:

1. Go to http://localhost:8000/
2. Click "Create Account"
3. Enter a username and password (must be strong)
4. Click "Register"
5. You'll be redirected to login page
6. Sign in with your new credentials
7. You'll see your profile page
8. Click "Logout" to sign out

## What Each Page Does

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Welcome page with navigation |
| Register | `/register/` | Create new account (GET shows form, POST saves user) |
| Login | `/login/` | Sign in with username/password |
| Profile | `/profile/` | View user details (login required) |
| Logout | `/logout/` | Sign out and redirect to home |
| Admin | `/admin/` | Django admin panel |

## Stopping the Server

Press `Ctrl+C` in the terminal to stop the development server.

## Deactivating Virtual Environment

When done, deactivate the virtual environment:

```powershell
deactivate
```

## Troubleshooting

### Error: "Python is not recognized"
- Make sure Python is installed and added to PATH
- Use the full path: `C:\Users\YourUsername\AppData\Local\Programs\Python\Python311\python.exe`

### Error: "No module named 'django'"
- Make sure virtual environment is activated (you should see `(venv)` in the terminal)
- Run `pip install -r requirements.txt` again

### Error: "The port 8000 is already in use"
- Use a different port: `python manage.py runserver 8001`

### Error: "No such table: auth_user"
- Run migrations: `python manage.py migrate`

## Project Files Overview

```
project/
├── manage.py              # Django CLI tool
├── db.sqlite3             # Database (created after migrate)
├── requirements.txt       # Python packages
├── README.md              # Full documentation
├── SETUP_GUIDE.md         # This file
├── project/
│   ├── settings.py        # Django configuration
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # Server configuration
└── app/
    ├── views.py           # Register, login, profile logic
    ├── urls.py            # App URL routing
    └── templates/
        ├── base.html      # Base template with styles
        ├── home.html      # Home page
        ├── register.html  # Registration form
        ├── login.html     # Login form
        └── profile.html   # User profile page
```

## Key Features Implemented

✅ **User Registration**
- Uses Django's built-in `UserCreationForm`
- Validates passwords and checks for duplicate usernames
- Saves user to database

✅ **User Login**
- Uses Django's built-in `LoginView`
- Session-based authentication
- Automatic redirect to profile after login

✅ **Protected Profile**
- Uses `@login_required` decorator
- Displays user information
- Only accessible to logged-in users

✅ **Responsive Design**
- Mobile-friendly CSS
- Clean, modern UI
- Navigation bar with dynamic links

## Next Steps

Once everything is working:

1. **Customize the styling** - Edit CSS in `base.html`
2. **Add more fields** - Create custom forms in a new `forms.py` file
3. **Add email verification** - Implement email confirmation
4. **Deploy** - Use platforms like Heroku, PythonAnywhere, or DigitalOcean

Enjoy! 🎉
