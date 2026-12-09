# RideNest 🚗

A Django-based car rental experience for browsing vehicles, requesting bookings, and managing the fleet.

---

## 📋 Project Overview

The **Car Rental System** is a full-stack Django web application designed to simplify vehicle rental operations. It allows users to browse available vehicles, make bookings, manage rental details, and generate bills for their rentals.

### ✨ Key Features

- 🚗 **Vehicle Management** - Browse and manage cars with images and pricing
- 📅 **Booking System** - Easy-to-use booking interface with date selection
- 💰 **Dynamic Billing** - Real-time bill calculation based on vehicle and rental duration
- 👤 **User Authentication** - Secure login/signup for customers
- 📝 **Order Tracking** - Store and manage rental orders
- 📧 **Contact Form** - Customer inquiries and feedback
- 🎨 **Responsive Design** - Mobile-friendly interface with attractive UI

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| **Django 5.2 LTS** | Web Framework |
| **Python 3.12** | Backend Language |
| **SQLite3 / PostgreSQL** | Local / Production database |
| **Bootstrap 5** | Frontend Styling |
| **Pillow** | Image Processing |
| **HTML5/CSS3/JavaScript** | Frontend |

---

## 📦 Installation & Setup

### Prerequisites
- Python 3.11+
- pip (Python Package Manager)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/DevvratWelekar/car-rental-system.git
cd car-rental-system
```

### Step 2: Create a Virtual Environment
```bash
py -3.12 -m venv .venv
```

### Step 3: Install Dependencies
```bash
# Windows PowerShell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

On macOS/Linux, create the environment with `python3 -m venv .venv`, then run:
```bash
.venv/bin/python -m pip install -r requirements.txt
```

### Step 4: Apply Migrations
```bash
.\.venv\Scripts\python.exe manage.py migrate
```

### Step 5: Check the Project and Create an Admin (Optional)
```bash
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py createsuperuser
```

### Step 6: Run the Development Server
```bash
.\.venv\Scripts\python.exe manage.py runserver
```

Visit: `http://127.0.0.1:8000/` 🎉

For local development, Django defaults to `DEBUG=True`. `.env.example` documents
deployment settings; Django does not load `.env` files automatically, so set
production environment variables in your hosting platform.

---

## 🗂️ Project Structure

```
Car-Rental-System/
├── MyApp/                   # Django app: models, views, routes, migrations
├── vehicles/                # Django settings and project-level routes
├── templates/               # Django HTML templates
├── static/                  # CSS, JavaScript, and static images
│   └── images/cars/         # Bundled, licensed fleet photos
├── media/                   # Uploaded vehicle images
├── legacy_console/          # Separate, file-backed console rental program
│   ├── Project.py
│   └── *.txt                # Console app data files
├── manage.py                # Django command-line entry point
├── requirements.txt         # Django app dependencies
├── .venv/                   # Local virtual environment (create locally)
├── .env.example             # Production environment variable reference
└── README.md
```

`assign_images.py` is a Django utility for matching files in
`media/car/images/` to existing vehicle records.

The curated fleet migration adds sample Indian-road and luxury vehicles,
including Hyundai Creta, Mahindra Thar, Tata Nexon, Maruti Suzuki Brezza,
Audi Q5 Sportback, and Mercedes-Benz GLC. The listed daily rates are demo
values; review them in Django Admin before accepting real bookings. Bundled
vehicle photo sources and licenses are documented in [IMAGE_CREDITS.md](./IMAGE_CREDITS.md).

---

## 🚀 Usage

### For Customers:
1. **Sign Up/Login** - Create an account or login
2. **Browse Vehicles** - View all available cars with details and prices
3. **Select Vehicle** - Click "BOOK NOW" on any car
4. **Fill Booking Details** - Enter rental information and duration
5. **Calculate Bill** - Click "Display Bill" to see pricing
6. **Confirm Booking** - Submit to complete the rental

### For Administrators:
1. **Access Admin Panel** - Go to `/admin/` with superuser credentials
2. **Manage Vehicles** - Add, edit, or delete cars
3. **View Orders** - Track all rental bookings
4. **Manage Users** - Handle customer accounts
5. **Contact Messages** - View customer inquiries

---

## 🚀 Deploy to Render

This repository contains a Django app; it is not a Streamlit app. Use a
Django-compatible service on Render rather than Streamlit Community Cloud.

1. Push the project to a GitHub repository and ensure the new `render.yaml`,
   `build.sh`, settings, and dependency changes are included.
2. In Render, create a PostgreSQL database in the same region as the web service.
   Copy its **internal database URL**. Choose a plan appropriate for your data:
   Render free databases are temporary and can expire; use a persistent plan for
   real bookings.
3. In the Render Dashboard, choose **New → Blueprint**, connect the repository,
   and select the branch containing `render.yaml`.
4. When prompted for `DATABASE_URL`, paste the database's internal URL. The
   Blueprint generates `DJANGO_SECRET_KEY`, sets production `DEBUG=False`, and
   pins Python 3.12.10. Render's external hostname is added to Django's allowed
   hosts and CSRF trusted origins automatically.
5. Apply the Blueprint. The build script installs dependencies, collects static
   files, and runs migrations. Once the service is live, create an admin account
   from the service's Shell:

   ```bash
   python manage.py createsuperuser
   ```

6. Open `/admin/` on the deployed service to add cars and manage bookings.

### Deployment notes

- The included Render web service uses the free web plan by default, which may
  sleep when idle. You can change the plan in Render.
- The database is not provisioned automatically by `render.yaml`; create it
  first and provide its internal URL when applying the Blueprint. Do not use a
  temporary database for real booking data. The deployed PostgreSQL database
  starts empty; the local ignored `db.sqlite3` is not copied. Add vehicle
  records through the admin, then upload or assign their images.
- Render's web filesystem is ephemeral. Uploaded vehicle images under `media/`
  can be lost on redeploy/restart. Before accepting real uploads, configure
  persistent media storage (such as an object-storage service or a paid
  persistent disk) and back it up.
- Static files are collected during each build and served by WhiteNoise.
- For a custom domain, set `DJANGO_ALLOWED_HOSTS` to include the domain and
  `DJANGO_CSRF_TRUSTED_ORIGINS` to its HTTPS origin, for example
  `https://rent.example.com`.
- Never commit `.env`, credentials, production database URLs, or generated
  secret keys. Django does not read `.env` automatically; configure secrets in
  the Render Dashboard.
- Run `python manage.py check --deploy` with production environment variables
  before release.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## 👨‍💻 Author

**Devvrat Welekar**

- 📧 Email: [devwelekar@gmail.com](mailto:devwelekar@gmail.com)
- 🔗 GitHub: [github.com/devvratwelekar2003](https://github.com/devvratwelekar2003)
- 💼 LinkedIn: [linkedin.com/in/devvrat-welekar](https://linkedin.com/in/devvrat-welekar)

---

## 📝 License

This project is open source and available under the MIT License.

---

<p align="center">
  Made with ❤️ by Devvrat Welekar
</p>
