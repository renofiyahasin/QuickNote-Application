# QuickNote – Personal Notes Manager

A beginner-friendly Full Stack Web Development project built with HTML, CSS, JavaScript, Python Flask and SQLite.

## Features
- Create and save notes
- View saved notes on the same page
- Edit existing notes
- Delete notes
- Notes remain saved in an SQLite database
- Responsive layout for desktop and mobile
- Simple JSON endpoint at `/api/notes`

## Requirements
- Python 3.10 or newer
- Visual Studio Code
- Internet connection for the first installation of Flask (Google Fonts are optional)

## Run on Windows (VS Code)

1. Extract `QuickNote_Application.zip`.
2. Open the extracted `QuickNote_Application` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt terminal and run:

   ```cmd
   .venv\Scripts\activate.bat
   ```

6. Install Flask:

   ```powershell
   python -m pip install -r requirements.txt
   ```

7. Start the application:

   ```powershell
   python app.py
   ```

8. Open this address in your browser:

   `http://127.0.0.1:5000`

The SQLite database file `quicknotes.db` is created automatically when the app starts and the first note is saved.

## How to use
1. Enter a title and note content.
2. Click **Save Note**.
3. Your note appears under **Saved notes**.
4. Use **Edit** to update a note.
5. Use **Delete** to remove a note.

## Project structure

```text
QuickNote_Application/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Internship task requirement mapping

| Task requirement | Implementation |
|---|---|
| Single-page notes application | `templates/index.html` |
| Send note to Python backend | Flask POST route `/notes` |
| Store notes in database | SQLite table `notes` |
| Display saved notes on same page | Flask loads notes and renders the page |
| Edit and delete notes | `/notes/<id>/edit` and `/notes/<id>/delete` |

## Important
This is a learning/demo project. Run it locally for development. Before deploying publicly, replace the development secret key, turn off Flask debug mode, and add appropriate security protections.
