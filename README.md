# 👤 Django User Profile Management System

A Django-based User Profile Management System that utilizes Django Signals to automate user profile creation upon registration.

The application automatically generates an associated profile for storing additional user information, including email address, phone number, and residential address, ensuring seamless user management, data consistency, and efficient profile administration.

This project demonstrates the practical implementation of Django's built-in authentication system, model relationships, Django Signals, and event-driven automation.

## 🚀 Features

- User account creation and registration
- Automatic user profile creation
- Django Signals integration
- Extended user information management
- Email address management
- Phone number management
- Residential address management
- One-to-one model relationship
- Automated database operations
- Centralized user profile management
- Improved data consistency
- Reduced manual profile creation

## 🎯 Project Objectives

- Develop an efficient user profile management system.
- Extend Django's built-in user model with additional information.
- Automate profile creation using Django Signals.
- Establish a relationship between user accounts and their profiles.
- Reduce repetitive database operations.
- Maintain consistency between user accounts and associated profiles.
- Demonstrate event-driven programming using Django.
- Establish a reusable foundation for applications requiring user management.

## 🏗️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application development |
| Django Signals | Event-driven automation |
| Django ORM | Database operations |
| Django Authentication | User account management |
| HTML | Web page structure |
| CSS | Application styling |
| Git | Version control |
| GitHub | Source code management |

## 👤 User Profile Information

The application manages additional user information through an associated profile model.

| Field | Description |
|---|---|
| User | Associated Django user account |
| Username | Unique account username |
| Email | User's email address |
| Phone Number | User's contact number |
| Address | User's residential address |

## ⚡ Django Signals Integration

Django Signals allow different components of an application to communicate when specific events occur.

In this project, the `post_save` signal is used to automatically create an associated user profile whenever a new user account is created.

### How It Works

1. A new user account is created.
2. Django saves the user information to the database.
3. The `post_save` signal is triggered.
4. The signal receiver checks whether the user is newly created.
5. An associated user profile is automatically generated.
6. Additional information can be stored in the generated profile.

This eliminates the need to manually create a profile for every registered user.

## 🗄️ Database Model Relationship

The application uses a one-to-one relationship between Django's User model and the Profile model.

```text
        User Model
             │
             │ One-to-One
             │
             ▼
       Profile Model
             │
             ├── Email
             ├── Phone Number
             └── Address
```

Each user account is associated with a single profile, ensuring structured and consistent user information management.

## 💻 Example Implementation

### Profile Model

```python
from django.db import models
from django.conf import settings


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    email = models.EmailField(blank=True)

    phone_no = models.CharField(
        max_length=20,
        blank=True
    )

    address = models.TextField(blank=True)

    def __str__(self):
        return str(self.user)
```

The `OneToOneField` establishes a unique relationship between a user account and its associated profile.

### Django Signal

Create a `signals.py` file inside the application.

```python
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Profile


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.get_or_create(
            user=instance,
            defaults={
                "email": instance.email
            }
        )
```

Whenever a new user is created, Django automatically generates an associated profile and copies the user's email address into it.

The phone number and residential address fields are created as empty fields until the user provides the required information.

### Registering Django Signals

Configure the application's `apps.py` file to load the signals.

```python
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "users"

    def ready(self):
        import users.signals
```

Register the application configuration in `settings.py`.

```python
INSTALLED_APPS = [
    # Other installed applications
    "users.apps.UsersConfig",
]
```

## 🏛️ System Architecture

```text
       User Registration
               │
               ▼
    Django Authentication System
               │
               ▼
        User Model Saved
               │
               ▼
       post_save Signal
               │
               ▼
        Signal Receiver
               │
               ▼
    Automatic Profile Creation
               │
               ▼
         Profile Model
               │
               ▼
            Database
```

## 📁 Project Structure

Illustrative Django project structure:

```text
user_profile_management/
│
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── user_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── users/
    ├── models.py
    ├── views.py
    ├── signals.py
    ├── apps.py
    ├── forms.py
    ├── urls.py
    ├── admin.py
    ├── tests.py
    │
    ├── migrations/
    │
    ├── templates/
    │   ├── register.html
    │   └── profile.html
    │
    └── static/
        ├── css/
        └── js/
```

## ⚙️ Installation and Configuration

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/user_profile_management.git

cd user_profile_management
```

### 2. Create a Virtual Environment

```bash
python -m venv env
```

Activate the environment on Windows:

```bash
env\Scripts\activate
```

On Linux/macOS:

```bash
source env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively, install Django:

```bash
pip install django
```

### 4. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Access the application through:

```text
http://127.0.0.1:8000/
```

Access the Django administration dashboard:

```text
http://127.0.0.1:8000/admin/
```

## 🧪 Testing Automatic Profile Creation

Open the Django shell:

```bash
python manage.py shell
```

Create a new user:

```python
from django.contrib.auth import get_user_model

User = get_user_model()

user = User.objects.create_user(
    username="john",
    email="john@example.com",
    password="ExamplePassword123!"
)
```

Verify that the associated profile has been automatically created:

```python
print(user.profile)
print(user.profile.email)
```

Update additional profile information:

```python
user.profile.phone_no = "08012345678"
user.profile.address = "Lagos, Nigeria"

user.profile.save()
```

Retrieve the profile information:

```python
print(user.profile.email)
print(user.profile.phone_no)
print(user.profile.address)
```

### Expected Output

```text
john@example.com
08012345678
Lagos, Nigeria
```

## 🔄 Application Workflow

1. A user registers on the platform.
2. Django creates and saves the user account.
3. The `post_save` signal is automatically triggered.
4. The signal receiver creates an associated profile.
5. The user's email address is copied into the profile.
6. Additional information, such as phone number and address, can be provided.
7. The profile information is saved in the database.
8. User information can be retrieved through the associated profile model.

## 📈 Benefits of Django Signals

- Automated user profile creation
- Reduced repetitive code
- Improved separation of concerns
- Reduced manual database operations
- Improved application maintainability
- Consistent user-to-profile relationships
- Reusable event-driven architecture
- Simplified user management processes

## 🔐 Security and Data Protection

Recommended security practices include:

- Django's built-in password hashing
- User authentication and authorization
- CSRF protection
- Server-side form validation
- Restricted access to personal information
- Secure profile update operations
- Protection against unauthorized account modifications
- Secure database configuration
- HTTPS implementation in production

## 🏆 Project Achievements

- Developed a Django-based user profile management platform.
- Integrated Django Signals for automated profile creation.
- Implemented a one-to-one relationship between user and profile models.
- Extended Django's built-in user management functionality.
- Automated profile initialization upon user registration.
- Reduced repetitive profile creation operations.
- Demonstrated event-driven programming and backend automation.
- Established a reusable user management architecture for future Django applications.

## 🔮 Future Improvements

- User login and logout functionality
- Profile photograph uploads
- Email verification
- Password reset functionality
- Role-based access control
- Two-factor authentication

## 🌍 Potential Use Cases

- Employee management systems
- Student management platforms
- Customer relationship management systems
- E-commerce applications
- Membership management platforms
- Enterprise resource planning systems
- Financial management applications
- Healthcare management platforms
- Social networking applications

## 👨‍💻 Author

**AI/ML Engineer & Django Developer**

Specializing in Python, Django, Django REST Framework, FastAPI, Machine Learning, Agentic AI, intelligent automation, Docker, and AWS cloud deployment.

**GitHub:** https://github.com/ayoobas

## 📌 Conclusion

The Django User Profile Management System demonstrates how Django Signals and model relationships can automate user management processes and improve application efficiency.

By automatically generating associated user profiles upon registration, the application reduces manual operations, promotes data consistency, and establishes a scalable foundation for developing intelligent and automated user management systems.
