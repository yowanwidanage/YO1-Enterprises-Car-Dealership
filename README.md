# YO[1] ENTERPRISES – Django Car Dealership Website

## Project Overview

YO[1] ENTERPRISES is a Django-based car dealership website developed to provide customers with a convenient platform to explore available vehicles, view vehicle information, submit enquiries, and book test drives.

The website includes an administration system that allows authorised administrators to manage vehicle listings, customer enquiries, and test-drive bookings.

## Main Features

- Modern, light-themed website design.
- Browse available vehicles.
- View detailed vehicle information and image galleries.
- Filter vehicles by make, category, and price range.
- Sort vehicles by price.
- Submit customer enquiries with CAPTCHA verification.
- Email notifications using Gmail SMTP.
- Book test drives for available vehicles.
- Secure Django administration login.
- Add, update, and remove vehicle listings.
- Mark vehicles as sold or available.
- Manage customer enquiries and test-drive bookings.
- Responsive design for desktop, tablet, and mobile devices.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- SQLite
- Pillow
- django-simple-captcha
- python-dotenv
- Gmail SMTP

## Project Structure

```text
CarDealership/
│
├── cars/
│   ├── migrations/
│   ├── templates/
│   │   └── cars/
│   ├── static/
│   │   └── cars/
│   │       └── css/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── media/
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yowanwidanage/YO1-Enterprises-Car-Dealership.git
```

### 2. Open the Project Folder

```bash
cd YO1-Enterprises-Car-Dealership
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory, next to `manage.py`.

Add the following variables using your own credentials:

```ini
SECRET_KEY=your_django_secret_key
EMAIL_HOST_USER=your_gmail_address
EMAIL_HOST_PASSWORD=your_gmail_app_password
DEALERSHIP_EMAIL=your_recipient_email
```

**Important:** Never upload your `.env` file or share your Gmail App Password or Django secret key publicly.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the instructions to create your administrator account.

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

http://127.0.0.1:8000/

## Django Administration

Access the administration dashboard at:

http://127.0.0.1:8000/admin/

Log in using your superuser credentials.

Administrators can manage:
- Cars and vehicle images
- Vehicle availability and sold status
- Customer enquiries
- Test-drive bookings

## Testing

The project includes automated Django tests covering important application functionality.

Run the tests using:

```bash
python manage.py test cars
```

## Email Configuration

The website uses Gmail SMTP to send customer enquiry notifications.

Gmail SMTP configuration:
- SMTP Host: smtp.gmail.com
- SMTP Port: 587
- Encryption: TLS

A Gmail App Password is required for authentication.

## Database Information

The project uses SQLite for local development. The database file is not included in the GitHub repository. Running the migrations creates a new database, and the administrator can add vehicle records through Django Admin.

## Developer

**Project:** YO[1] ENTERPRISES – Django Car Dealership Website

**Framework:** Django

**Language:** Python
