# Personalized Study Path Generator

A simple Django project that generates basic study plans using a mock AI function (which can easily be replaced with OpenAI API).

## Features
- User Authentication (Login, Signup, Logout)
- Form to input Subject, Skill Level, and Duration
- Generated study path displayed dynamically
- History of previously generated plans

## Prerequisites
- Python 3.8+ (Make sure Python is installed and added to your system PATH)

## How to Run

1. **Open a Terminal** (Command Prompt or PowerShell) and navigate to this folder:
   ```cmd
   cd study_path_generator
   ```

2. **Create a Virtual Environment** (Optional but recommended):
   ```cmd
   python -m venv venv
   ```
   Activate it:
   - On Windows: `venv\Scripts\activate`
   - On Mac/Linux: `source venv/bin/activate`

3. **Install Dependencies**:
   ```cmd
   pip install -r requirements.txt
   ```

4. **Run Migrations** (To setup the SQLite database):
   ```cmd
   python manage.py makemigrations planner
   python manage.py migrate
   ```

5. **Start the Development Server**:
   ```cmd
   python manage.py runserver
   ```

6. **Access the Web App**:
   Open your browser and go to `http://127.0.0.1:8000`

## AI Integration
Currently, the project uses a `generate_mock_plan` function in `planner/views.py` so it works out of the box. 
To use the real OpenAI API:
1. Open `planner/views.py`.
2. Find the `home` view.
3. Uncomment the OpenAI code snippet and add your actual `OPENAI_API_KEY`.
