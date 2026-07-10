# Music Streaming Service

**Student:** Hu Jin Xian

**Project type:** Full-Stack Web Application

**Framework used:** Django

**Description:** This project implements the backend of a music streaming service: is a full-stack web application built with Django that simulates a music streaming platform. The application features a relational database structure designed to manage a music catalog (genres and songs) and personalized user content (playlists).
It also has a modular structure divided into 2 apps:
- **accounts:** manages profiles, registration and login.
- **streaming:** manages the song catalog, genres and playlists and suggestions.

## Features (user role)

### Guest (Unauthenticated)
- **Browse Catalog:** View the complete list of available songs and music genres on the platform.
- **Search & Filter:** Search for specific tracks or artists using the dynamic search bar.
- **Authentication:** Access to secure registration and login forms to create an account.

### Listener (Standard Authenticated User)
- *Inherits all Anonymous User features, plus:*
- **Personal Playlists (Full CRUD):** Create, view, edit (add/remove songs), and delete personalized playlists.
- **Data Isolation:** Users can only view, manage, and access playlists that they personally created.
- **Simulated Streaming:** Interactive UI elements to simulate song playback directly from the catalog or playlists.

### Curator (Platform Administrator/Content Manager)
Inherits all Anonymous User features, plus:
- **Catalog Management (Create):** Direct access to a specialized form to upload and publish new songs into the global catalog.
- **Role-Based Access Control:** Access to management links is dynamically displayed, while unauthorized roles (Listeners/Anonymous) are strictly blocked and redirected with feedback messages.
- **Django Admin Access:** Full administrative control over genres, songs, and user profiles via the secure `/admin` backend interface.

## Local installation instructions

1. **Clone the repository:**
   ```powershell
   git clone https://github.com/wshjx/music_streaming_project
   cd music_streaming_project
   ```
2. **Create the virtual environment:**
   ```powershell
   python -m venv .venv
   ```
3. **Activate the virtual environment:**
   ```powershell
   .venv\Scripts\activate
   ```
4. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
5. **Apply the migrations:**
   ```powershell
   python manage.py migrate
   ```
6. **Start local server:**
   ```powershell
   python manage.py runserver
   ```
   
## Database and demo data

This project includes a pre-populated SQLite database file with realistic demo data and accounts: **db.sqlite3**. 

## Demo accounts

1. **Role: Superuser**
   - **Username:** admin_demo
   - **Password:** admin12345

2. **Role: Listener**
   - **Username:** listener_demo
   - **Password:** aaa12345

3. **Role: Curator**
   - **Username:** curator_demo
   - **Password:** bbb12345

## Online deployment link
https://music-streaming-project-hujinxian.onrender.com
## Browser-Based Testing Scenario

1. **Anonymous Browsing:** Access the Home page. You can view the music catalog, but you cannot access or create playlists.
2. **Test Curator Permissions:** - Click **Login** and log in with the `curator_demo` user.
   - The yellow **"Add Song (Curator)"** link will appear in the Navbar.
   - Click the link, fill out the form to add a new song, and submit. Verify that the song is visible in the general catalog with a success message.
3. **Test Listener & CRUD Logic Permissions:**
   - Log out and log in with the `listener_demo` user.
   - Note that the link to add songs is now hidden. (If you try to force the URL http://127.0.0.1:8000/songs/add/, the application will block access and redirect you.)
   - Navigate to **"My Playlists"** and click **"Create New Playlist"**.
   - Enter a name, select a few songs from the catalog (including the one previously created by the curator), and save.
   - Verify that the playlist was created correctly and is associated only with the current user.