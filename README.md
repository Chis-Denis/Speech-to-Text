# Speech-to-Text Medical System

## The problem

Doctors spend a disproportionate amount of time on paperwork. Studies show that for every hour of direct patient care, physicians spend nearly 2 additional hours on documentation and administrative tasks. In Romania, where this project was built and tested, the situation is no different. A general practitioner might see 30 to 40 patients a day, and for each one there are forms to fill out: consultation notes, prescriptions, medical reports, echocardiography results, new patient intake sheets. It adds up to hours of repetitive typing every single day.

This is time that could be spent with patients.

## What we built

This is a team project developed during our third year of university. We built a web application that lets doctors dictate their notes instead of typing them. The doctor speaks into a microphone, the audio gets transcribed in real time using speech-to-text, and then a language model extracts the relevant medical data and fills in the correct fields on the form automatically.

The system supports Romanian language natively. It handles 5 different medical form types:

- New patient intake forms (16 fields)
- Medical reports (6 fields)
- Consultation forms (4 fields)
- Prescription forms (4 fields)
- Echocardiography forms (7 fields)

Each form has its own structure and expected data. The extraction model knows which fields to look for and maps the spoken information to the right places. If the doctor says "diagnostic, probleme cu inima, tratament, aspirina 100 miligrame", the system puts "probleme cu inima" under diagnosis and "aspirina 100 miligrame" under treatment. It does not confuse the two.

On top of that, the application handles full patient management. Doctors can create patient records, attach documents, search and filter through their patient list, and export data to Word or PDF. Everything is tied to a login system so each doctor only sees their own patients.

## How much time it saves

Based on our testing with actual medical forms, the speech-to-text workflow reduces form filling time by 30 to 50 percent compared to manual typing. The exact number depends on the form complexity and how fast the doctor types, but the trend was consistent across all form types we tested.

For a doctor who fills out 30 forms a day and spends an average of 4 minutes per form, that is 2 hours of documentation work. A 40 percent reduction brings it down to roughly 1 hour and 12 minutes. Over a month, that is about 16 hours saved. Over a year, close to 200 hours.

Those are hours that go back to patient care, or at the very least, to the doctor not staying late to finish paperwork.

## Tech stack

- Backend: Python, FastAPI, SQLite with SQLAlchemy, Deepgram for transcription, HuggingFace for data extraction
- Frontend: Vue 3, Vite, vanilla CSS
- No cloud database. Everything runs locally. Patient data never leaves the machine.

## Requirements

- Python 3.10+
- Node.js 18+
- npm
- Deepgram API key (for audio transcription)
- HuggingFace API token (for data extraction)

## Quick Setup

### Automated

Run the setup script from the project root:

```bash
# Windows
setup.bat

# Linux/macOS
chmod +x setup.sh
./setup.sh
```

### Manual

1. Clone the repository:

```bash
git clone https://github.com/vladcenuse/PPI---Speech-to-Text.git
cd PPI---Speech-to-Text
```

2. Backend:

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/macOS
pip install -r requirements.txt
```

3. Add a `.env` file to the `backend/` directory (see `backend/.env.example`).

4. Frontend:

```bash
cd frontend/S2T-frontend
npm install
```

## Running

Start both servers in separate terminals:

```bash
# Terminal 1 - Backend
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

```bash
# Terminal 2 - Frontend
cd frontend/S2T-frontend
npm run dev
```

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs

The SQLite database is created automatically when the backend starts for the first time. There is no setup needed for the database.

## Project Structure

```
PPI---Speech-to-Text/
  backend/
    app/
      main.py              App factory and controller registration
      config.py            Loads .env keys and config.yaml settings
      database.py          SQLite + SQLAlchemy connection
      entities/            SQLAlchemy ORM models (one per table)
      schemas/             Pydantic request/response models (one per domain)
      controllers/         API route handlers (one per resource)
      services/            Business logic (transcription, extraction, text processing)
      utils/               Encoding helpers
    config.yaml            Non-sensitive configuration (CORS, LLM prompts, form schemas)
    requirements.txt
  frontend/
    S2T-frontend/
      src/
        components/        Vue components (auth, documents, layout, common)
        composables/       Audio recording and processing
        viewmodels/        State management (patients, search, UI)
        services/          API client, auth, cookies, error handling, export
        views/             Page-level views
      package.json
  setup.bat                Windows setup script
  setup.sh                 Linux/macOS setup script
```

See `backend/README.md` and `frontend/S2T-frontend/README.md` for details on each part.