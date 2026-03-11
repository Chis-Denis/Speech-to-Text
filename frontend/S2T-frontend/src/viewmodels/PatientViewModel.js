import { reactive, computed } from 'vue'
import { PatientForm } from '@/models/PatientForm.js'
import { apiClient } from '@/services/ApiClient.js'
import { exportService } from '@/services/ExportServiceToWord-PDF.js'
import { filterService } from '@/services/FilterService.js'
import { toastService } from '@/services/ToastService.js'
import { errorService } from '@/services/ErrorService.js'

export function usePatientViewModel() {
  const state = reactive({
    patients: [],
    currentPatient: null,
    isLoading: false,
    error: null,
    searchQuery: '',
    filters: {
      name: '',
      ageRange: { min: null, max: null },
      gender: '',
      hasRecordings: null
    },
    sortBy: 'name',
    sortOrder: 'asc'
  })

  const filteredPatients = computed(() => {
    let result = [...state.patients]

    if (state.searchQuery) {
      result = filterService.searchPatients(result, state.searchQuery)
    }

    result = filterService.filterPatients(result, state.filters)
    result = filterService.sortPatients(result, state.sortBy, state.sortOrder)

    return result
  })

  const patientsCount = computed(() => state.patients.length)
  const filteredPatientsCount = computed(() => filteredPatients.value.length)

  const _mapApiToPatientForm = (data) => {
    return new PatientForm({
      id: data.id,
      name: data.name,
      age: data.age,
      gender: data.gender,
      dateOfBirth: data.date_of_birth,
      phone: data.phone,
      email: data.email,
      address: data.address,
      medicalHistory: data.medical_history,
      allergies: data.allergies,
      currentMedications: data.current_medications,
      bloodType: data.blood_type,
      insuranceNumber: data.insurance_number,
      emergencyContact: data.emergency_contact,
      createdAt: data.created_at,
      updatedAt: data.updated_at
    })
  }

  const _mapPatientFormToApi = (patientData) => {
    return {
      name: patientData.name,
      age: patientData.age,
      gender: patientData.gender,
      date_of_birth: patientData.dateOfBirth,
      phone: patientData.phone,
      email: patientData.email,
      address: patientData.address,
      medical_history: patientData.medicalHistory,
      allergies: patientData.allergies,
      current_medications: patientData.currentMedications,
      blood_type: patientData.bloodType,
      insurance_number: patientData.insuranceNumber,
      emergency_contact: patientData.emergencyContact
    }
  }

  const loadPatients = async () => {
    state.isLoading = true
    state.error = null

    try {
      const patientsData = await apiClient.getPatients()
      state.patients = patientsData.map(_mapApiToPatientForm)
      toastService.info(`Loaded ${state.patients.length} patients`)
    } catch (error) {
      state.error = error.message
      toastService.error('Failed to load patients', error.message)
      errorService.handleError(error, 'loadPatients', {
        userMessage: 'Error loading patients'
      })
    } finally {
      state.isLoading = false
    }
  }

  const createPatient = async (patientData) => {
    state.isLoading = true
    state.error = null

    try {
      const apiData = _mapPatientFormToApi(patientData)
      const createdPatient = await apiClient.createPatient(apiData)
      const newPatient = _mapApiToPatientForm(createdPatient)

      state.patients.push(newPatient)
      toastService.success(`Pacientul "${newPatient.name}" a fost creat cu succes!`)

      return { success: true, patient: newPatient }
    } catch (error) {
      state.error = error.message
      errorService.handleError(error, 'createPatient', {
        userMessage: 'Eroare la crearea pacientului'
      })
      return { success: false, error: error.message }
    } finally {
      state.isLoading = false
    }
  }

  const updatePatient = async (patientId, patientData) => {
    state.isLoading = true
    state.error = null

    try {
      const apiData = _mapPatientFormToApi(patientData)
      const updatedPatientData = await apiClient.updatePatient(patientId, apiData)
      const updatedPatient = _mapApiToPatientForm(updatedPatientData)

      const patientIndex = state.patients.findIndex(p => p.id === patientId)
      if (patientIndex !== -1) {
        state.patients[patientIndex] = updatedPatient
      }

      return { success: true, patient: updatedPatient }
    } catch (error) {
      state.error = error.message
      return { success: false, error: error.message }
    } finally {
      state.isLoading = false
    }
  }

  const deletePatient = async (patientId) => {
    state.isLoading = true
    state.error = null

    try {
      await apiClient.deletePatient(patientId)

      const patientIndex = state.patients.findIndex(p => p.id === patientId)
      if (patientIndex !== -1) {
        state.patients.splice(patientIndex, 1)
      }

      return { success: true }
    } catch (error) {
      state.error = error.message
      return { success: false, error: error.message }
    } finally {
      state.isLoading = false
    }
  }

  const getPatientById = (patientId) => {
    return state.patients.find(p => p.id === patientId)
  }

  const setCurrentPatient = (patient) => {
    state.currentPatient = patient
  }

  const addPatientObservation = (patientId, observation) => {
    const patient = getPatientById(patientId)
    if (patient) {
      patient.addObservation(observation)
    }
  }

  const addTranscriptionObservation = (patientId, transcription) => {
    const patient = getPatientById(patientId)
    if (patient) {
      patient.addTranscriptionObservation(transcription)
    }
  }

  const exportPatient = async (patientId, format = 'docx') => {
    try {
      const patient = getPatientById(patientId)
      if (!patient) {
        throw new Error('Patient not found')
      }

      const recordings = patient.observations || []

      if (format === 'docx') {
        return await exportService.exportPatientToWord(patient, recordings)
      } else if (format === 'pdf') {
        return await exportService.exportPatientToPDF(patient, recordings)
      } else {
        throw new Error('Unsupported export format')
      }
    } catch (error) {
      state.error = error.message
      return { success: false, error: error.message }
    }
  }

  const exportAllPatients = async (format = 'docx') => {
    try {
      return await exportService.exportBatchPatients(state.patients, format)
    } catch (error) {
      state.error = error.message
      return { success: false, error: error.message }
    }
  }

  const setSearchQuery = (query) => {
    state.searchQuery = query
  }

  const setFilters = (filters) => {
    state.filters = { ...state.filters, ...filters }
  }

  const setSorting = (sortBy, sortOrder) => {
    state.sortBy = sortBy
    state.sortOrder = sortOrder
  }

  const clearFilters = () => {
    state.searchQuery = ''
    state.filters = {
      name: '',
      ageRange: { min: null, max: null },
      gender: '',
      hasRecordings: null
    }
  }

  return {
    patients: filteredPatients,
    currentPatient: computed(() => state.currentPatient),
    isLoading: computed(() => state.isLoading),
    error: computed(() => state.error),
    searchQuery: computed(() => state.searchQuery),
    filters: computed(() => state.filters),
    sortBy: computed(() => state.sortBy),
    sortOrder: computed(() => state.sortOrder),

    patientsCount,
    filteredPatientsCount,

    loadPatients,
    createPatient,
    updatePatient,
    deletePatient,
    getPatientById,
    setCurrentPatient,
    addPatientObservation,
    addTranscriptionObservation,
    exportPatient,
    exportAllPatients,
    setSearchQuery,
    setFilters,
    setSorting,
    clearFilters
  }
}
