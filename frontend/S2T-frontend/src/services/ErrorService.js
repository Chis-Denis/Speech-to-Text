import { reactive, ref } from 'vue'
import { toastService } from './ToastService.js'

class ErrorService {
  constructor() {
    this.errors = reactive([])
    this.globalError = ref(null)
    this.maxErrors = 50
  }

  handleError(error, context = null, options = {}) {
    const errorInfo = this._categorize(error, context, options)
    this._addError(errorInfo)

    if (options.showToast !== false) {
      this._showToast(errorInfo)
    }

    return errorInfo
  }

  _categorize(error, context, options) {
    const type = this._determineType(error)
    return {
      id: Date.now() + Math.random(),
      message: this._extractMessage(error),
      type,
      context,
      timestamp: new Date().toISOString(),
      userMessage: options.userMessage || this._getUserMessage(type),
      severity: ['network', 'server', 'unknown'].includes(type) ? 'error' : 'warning',
      recoverable: ['validation', 'network', 'client'].includes(type),
    }
  }

  _extractMessage(error) {
    if (typeof error === 'string') return error
    return error?.message || error?.error?.message || 'An unknown error occurred'
  }

  _determineType(error) {
    const status = error?.status || error?.statusCode
    if (status === 403) return 'permission'
    if (status >= 500) return 'server'
    if (status >= 400) return 'client'
    if (error?.name === 'NetworkError' || error?.message?.includes('network')) return 'network'
    if (error?.name === 'ValidationError') return 'validation'
    return 'unknown'
  }

  _getUserMessage(type) {
    const messages = {
      validation: 'Please check the entered data and try again.',
      network: 'Please check your internet connection and try again.',
      permission: 'You do not have permission to perform this action.',
      server: 'A server problem occurred. Please try again later.',
      client: 'A problem occurred with the request. Please try again.',
      unknown: 'An unexpected problem occurred.',
    }
    return messages[type] || messages.unknown
  }

  _addError(errorInfo) {
    this.errors.push(errorInfo)
    if (this.errors.length > this.maxErrors) {
      this.errors.shift()
    }
  }

  _showToast(errorInfo) {
    if (errorInfo.severity === 'error') {
      toastService.error(errorInfo.userMessage)
    } else {
      toastService.warning(errorInfo.userMessage)
    }
  }

  clearErrors() {
    this.errors.splice(0)
    this.globalError.value = null
  }

  hasErrors() {
    return this.errors.length > 0 || this.globalError.value !== null
  }

  async retry(operation, maxRetries = 3, delay = 1000) {
    for (let attempt = 1; attempt <= maxRetries; attempt++) {
      try {
        return await operation()
      } catch (error) {
        if (attempt === maxRetries) {
          this.handleError(error, 'retry', {
            userMessage: `Operation failed after ${maxRetries} attempts.`,
          })
          throw error
        }
        await new Promise((resolve) => setTimeout(resolve, delay * attempt))
      }
    }
  }
}

export const errorService = new ErrorService()
export default errorService
