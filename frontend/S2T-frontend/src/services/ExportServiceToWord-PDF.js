class ExportService {
  constructor() {
    this.supportedFormats = ['docx', 'pdf']
  }

  async exportPatientToWord(patient, recordings = []) {
    try {
      const htmlContent = this._generatePatientHTML(patient, recordings)
      const wordHtml = this._wrapForWord(htmlContent)
      const blob = new Blob([wordHtml], { type: 'text/html;charset=utf-8' })
      const filename = `Pacient_${patient.name.replace(/\s+/g, '_')}_${this._formatDate(new Date())}.html`

      this._downloadBlob(blob, filename)
      return { success: true, filename }
    } catch (error) {
      return { success: false, error: error.message }
    }
  }

  async exportPatientToPDF(patient, recordings = []) {
    try {
      const htmlContent = this._generatePatientHTML(patient, recordings)
      const printWindow = window.open('', '_blank', 'width=800,height=600')

      if (!printWindow) {
        throw new Error('Popup blocked. Please allow popups for this site.')
      }

      printWindow.document.write(htmlContent)
      printWindow.document.close()

      const style = printWindow.document.createElement('style')
      style.textContent = `
        @media print {
          body { font-family: Arial, sans-serif; margin: 0; padding: 20px; font-size: 12px; }
          .header { border-bottom: 2px solid #333; padding-bottom: 10px; margin-bottom: 20px; }
          .section { margin-bottom: 15px; page-break-inside: avoid; }
          .section h3 { color: #333; border-bottom: 1px solid #ccc; font-size: 14px; }
          .observation { background: #f5f5f5; padding: 8px; margin: 8px 0; border-left: 3px solid #007bff; }
        }
        @page { margin: 1cm; size: A4; }
      `
      printWindow.document.head.appendChild(style)

      setTimeout(() => {
        printWindow.focus()
        printWindow.print()
        setTimeout(() => printWindow.close(), 1000)
      }, 500)

      return { success: true }
    } catch (error) {
      return { success: false, error: error.message }
    }
  }

  async exportBatchPatients(patients, format = 'docx') {
    try {
      const htmlContent = this._generateBatchHTML(patients)
      const blob = new Blob([htmlContent], {
        type: format === 'pdf' ? 'text/html' : 'application/msword',
      })
      const filename = `Pacienti_${this._formatDate(new Date())}.${format === 'pdf' ? 'html' : 'doc'}`

      this._downloadBlob(blob, filename)
      return { success: true, filename }
    } catch (error) {
      return { success: false, error: error.message }
    }
  }

  _downloadBlob(blob, filename) {
    const url = URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = filename
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    URL.revokeObjectURL(url)
  }

  _wrapForWord(htmlContent) {
    return `
      <html xmlns:o="urn:schemas-microsoft-com:office:office"
            xmlns:w="urn:schemas-microsoft-com:office:word"
            xmlns="http://www.w3.org/TR/REC-html40">
      <head>
        <meta charset="utf-8">
        <style>
          body { font-family: 'Times New Roman', serif; font-size: 12pt; line-height: 1.5; }
          h1 { font-size: 16pt; font-weight: bold; text-align: center; margin-bottom: 20pt; }
          h3 { font-size: 14pt; font-weight: bold; border-bottom: 1pt solid #000; padding-bottom: 5pt; }
          .info-grid { display: table; width: 100%; }
          .info-item { display: table-row; }
          .info-label { display: table-cell; font-weight: bold; width: 30%; padding: 2pt 5pt; }
          .info-value { display: table-cell; padding: 2pt 5pt; }
          .observation { background-color: #f8f8f8; border-left: 3pt solid #007bff; padding: 8pt; margin: 8pt 0; }
        </style>
      </head>
      <body>${htmlContent}</body>
      </html>
    `
  }

  _generatePatientHTML(patient, recordings = []) {
    const date = this._formatDate(new Date())
    return `
      <div class="header">
        <h1>FISA PACIENTULUI</h1>
        <div class="date">Generat la: ${date}</div>
      </div>
      <div class="section">
        <h3>INFORMATII PERSONALE</h3>
        <div class="info-grid">
          ${this._infoRow('Nume', patient.name)}
          ${this._infoRow('Varsta', `${patient.age} ani`)}
          ${this._infoRow('Sex', patient.gender)}
          ${this._infoRow('Data nasterii', patient.dateOfBirth)}
          ${this._infoRow('Telefon', patient.phone)}
          ${this._infoRow('Email', patient.email)}
          ${this._infoRow('Adresa', patient.address)}
        </div>
      </div>
      <div class="section">
        <h3>INFORMATII MEDICALE</h3>
        <div class="info-grid">
          ${this._infoRow('Grup sanguin', patient.bloodType)}
          ${this._infoRow('Numar asigurare', patient.insuranceNumber)}
        </div>
        ${this._infoRow('Istoric medical', patient.medicalHistory || 'Nu exista informatii')}
        ${this._infoRow('Alergii', patient.allergies || 'Nu sunt cunoscute alergii')}
        ${this._infoRow('Medicamente curente', patient.currentMedications || 'Nu exista medicamente')}
        ${this._infoRow('Contact urgenta', patient.emergencyContact || 'Nu exista informatii')}
      </div>
      ${recordings.length > 0 ? `
      <div class="section">
        <h3>OBSERVATII SI TRANSCRIPTII</h3>
        ${recordings.map(r => `
          <div class="observation">
            <div>${this._formatDate(r.timestamp)} - ${r.transcription ? 'Transcriptie audio' : 'Observatie manuala'}</div>
            <div>${r.transcription || r.text}</div>
          </div>
        `).join('')}
      </div>
      ` : ''}
      <div style="margin-top: 30pt; border-top: 1pt solid #ccc; padding-top: 10pt; text-align: center; color: #666;">
        <p>Document generat automat - ${date}</p>
      </div>
    `
  }

  _generateBatchHTML(patients) {
    const date = this._formatDate(new Date())
    return `
      <!DOCTYPE html>
      <html><head><meta charset="UTF-8"><title>Lista Pacienti - ${date}</title>
      <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .header { text-align: center; margin-bottom: 30px; border-bottom: 2px solid #333; padding-bottom: 15px; }
        .patient-summary { border: 1px solid #ccc; margin-bottom: 20px; padding: 15px; border-radius: 5px; }
        .info-label { font-weight: bold; display: inline-block; width: 150px; }
      </style></head><body>
      <div class="header"><h1>LISTA PACIENTI</h1><p>Generat la: ${date}</p></div>
      ${patients.map(p => `
        <div class="patient-summary">
          <h3>${p.name}</h3>
          <div><span class="info-label">Varsta:</span> ${p.age} ani</div>
          <div><span class="info-label">Sex:</span> ${p.gender}</div>
          <div><span class="info-label">Telefon:</span> ${p.phone || 'N/A'}</div>
        </div>
      `).join('')}
      </body></html>
    `
  }

  _infoRow(label, value) {
    return `
      <div class="info-item">
        <span class="info-label">${label}:</span>
        <span class="info-value">${value || 'N/A'}</span>
      </div>
    `
  }

  _formatDate(date) {
    return new Date(date).toLocaleDateString('ro-RO', {
      year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit',
    })
  }

  getSupportedFormats() {
    return this.supportedFormats
  }

  validateExportData(patient) {
    const errors = []
    if (!patient || !patient.name) errors.push('Patient data is required')
    if (!patient.age || patient.age < 0) errors.push('Valid patient age is required')
    return { isValid: errors.length === 0, errors }
  }
}

export const exportService = new ExportService()
export default exportService
