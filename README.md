# Gradly Application System

Gradly is a streamlined, role-based platform designed to make the student application process straightforward and error-free by utilizing an AI-powered OCR framework that instantly extracts marks from uploaded 12th-grade marksheets.

## Features Up Until Now

* **Automated Data Extraction (OCR):** Students can upload an image of their marksheet, and the Python backend extracts their subjects and scores.
* **Role-Based Authentication:**
  * **Students:** Log in to a focused dashboard to manage and submit verifiable applications (`student-dashboard.html`).
  * **Admins:** Log in (`admin` / `admin123`) to a centralized hub that calculates live statistics, displaying all applications in a review table (`admin-dashboard.html`).
* **Database Persistency:** A local SQLite database (`database.db`) efficiently stores structured data and image file pathways.
* **Interactive Reviews:** Admins can view complete forms and uploaded documents inside a popup modal to quickly `Approve` or `Reject` students.

---

## Code Structure

* **`server.py`:** The main Python/Flask backend. It intercepts API commands, triggers the OCR scripts, configures the SQLite `database.db`, and spins up the local frontend server.
* **`ocr_lib.py`:** A dedicated script leveraging `pytesseract` and `Pillow` to clean, parse, and return JSON arrays of student marks.
* **`database.db`:** The automatically generated SQLite repository holding applications.
* **`/uploads`:** An auto-generated directory storing incoming images/documents from student applicants.
* **`index.html`:** The frontend landing page.
* **`login1.html`:** The sign-in gatekeeper that routes users seamlessly connecting to `script.js`.
* **`script.js`:** The frontend logic handling layout animations, form verification, and determining whether you are redirected to the Admin or Student environments.
* **`student-dashboard.html` / `admin-dashboard.html`:** The distinctly mapped UI dashboards representing isolated user boundaries.
* **`application.html`:** Contains the primary multipart form submission code, firing the Fetch API into the backend.
* **`style1.css`:** The universal stylesheet providing glassmorphism interfaces, cohesive palettes, and modern typography.

---

## How to Run It Properly

To ensure both the database saving and Python OCR pipelines operate flawlessly, you must serve the files via the backend rather than double-clicking the HTML files in your local folders.

### 1. Install Dependencies
Open your Unix/Mac terminal or VS Code internal terminal inside the project directory and verify you have the correct Python modules.
```bash
pip3 install flask pillow pytesseract
```

### 2. Start the Local Server
```bash
python3 server.py
```
*Note: Do not close this terminal, doing so terminates the API and shuts down your server!*

### 3. Open in Browser
Head over to Google Chrome or Safari and enter:
```
http://localhost:8000
```

### 4. Admin Credentials
If you want to view applications as a reviewer:
* **Username:** `admin`
* **Password:** `admin123`
