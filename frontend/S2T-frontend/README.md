# Frontend - Speech-to-Text Medical System

Vue 3 + Vite single-page application for managing patients and medical documents with speech-to-text support.

## Requirements

- Node.js 18+
- npm

## Setup

1. Install dependencies:

```bash
npm install
```

2. Start the development server:

```bash
npm run dev
```

The app will be available at http://localhost:5173.

3. Build for production:

```bash
npm run build
```

## Project Structure

```
src/
  main.js                    App entry point and router setup
  App.vue                    Root component
  views/
    MainView.vue             Main application view (patient + document panels)
  components/
    auth/
      LoginPage.vue          Login and registration page
    layout/
      HeaderBar.vue          Top navigation bar
    patient/
      PatientForm.vue        Patient create/edit form
    documents/
      ConsultationForm.vue       Consultation form with speech-to-text
      EchocardiographyForm.vue   Echocardiography form with speech-to-text
      FirstTimeNewPatient.vue    New patient intake form with speech-to-text
      MedicalReport.vue          Medical report form with speech-to-text
      PrescriptionForm.vue       Prescription form with speech-to-text
    sections/
      DocumentManagement.vue  Document list and form selection panel
      PatientManagement.vue   Patient list and search panel
    common/
      Button.vue             Reusable button component
      ConfirmModal.vue       Confirmation dialog
      GlobalToast.vue        Toast notification display
      Modal.vue              Generic modal wrapper
      Spinner.vue            Loading spinner
  composables/
    useAudioProcessor.js     Audio recording and transcription logic
  viewmodels/
    PatientViewModel.js      Patient state and operations
    SearchViewModel.js       Search and filtering logic
    UIStateViewModel.js      UI state management (modals, panels)
  services/
    ApiClient.js             HTTP client for backend communication
    AuthService.js           Authentication (login, register, token storage)
    CookieService.js         Cookie-based preferences storage
    ErrorService.js          Error categorization and user-friendly messages
    ExportServiceToWord-PDF.js  Patient data export to Word/PDF
    FilterService.js         Data filtering and sorting
    ToastService.js          Toast notification management
  models/
    PatientForm.js           Patient form field definitions
  config/
    app.config.js            Application configuration constants
```

## Notes

- The backend must be running at http://localhost:8000 for the app to work.
- Authentication tokens are stored in localStorage.
- All medical forms support speech-to-text input via the browser microphone.
