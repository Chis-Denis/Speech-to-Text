import Cookies from 'js-cookie'

class CookieService {
  constructor() {
    this.defaultOptions = {
      expires: 365,
      secure: process.env.NODE_ENV === 'production',
      sameSite: 'lax',
    }

    this.cookieKeys = {
      theme: 's2t_theme',
      language: 's2t_language',
      sidebarCollapsed: 's2t_sidebar_collapsed',
      compactMode: 's2t_compact_mode',
      lastRoute: 's2t_last_route',
      searchFilters: 's2t_search_filters',
      userPreferences: 's2t_user_preferences',
      sessionId: 's2t_session_id',
      lastActivity: 's2t_last_activity',
    }
  }

  set(name, value, options = {}) {
    try {
      Cookies.set(name, value, { ...this.defaultOptions, ...options })
      return true
    } catch (error) {
      console.error('Failed to set cookie:', error)
      return false
    }
  }

  get(name, defaultValue = null) {
    try {
      const value = Cookies.get(name)
      return value !== undefined ? value : defaultValue
    } catch (error) {
      return defaultValue
    }
  }

  remove(name) {
    try {
      Cookies.remove(name)
      return true
    } catch (error) {
      return false
    }
  }

  exists(name) {
    return Cookies.get(name) !== undefined
  }

  getAll() {
    try {
      return Cookies.get()
    } catch (error) {
      return {}
    }
  }

  clearAll() {
    try {
      Object.values(this.cookieKeys).forEach((key) => Cookies.remove(key))
      return true
    } catch (error) {
      return false
    }
  }

  setTheme(theme) { return this.set(this.cookieKeys.theme, theme) }
  getTheme() { return this.get(this.cookieKeys.theme, 'light') }

  setLanguage(language) { return this.set(this.cookieKeys.language, language) }
  getLanguage() { return this.get(this.cookieKeys.language, 'ro') }

  setSidebarCollapsed(collapsed) { return this.set(this.cookieKeys.sidebarCollapsed, collapsed.toString()) }
  getSidebarCollapsed() { return this.get(this.cookieKeys.sidebarCollapsed, 'false') === 'true' }

  setJSON(name, value, options = {}) {
    try {
      return this.set(name, JSON.stringify(value), options)
    } catch (error) {
      return false
    }
  }

  getJSON(name, defaultValue = null) {
    try {
      const val = this.get(name)
      return val ? JSON.parse(val) : defaultValue
    } catch (error) {
      return defaultValue
    }
  }

  setLastActivity() {
    return this.set(this.cookieKeys.lastActivity, Date.now().toString(), { expires: 1 })
  }

  getLastActivity() {
    const val = this.get(this.cookieKeys.lastActivity)
    return val ? parseInt(val) : null
  }

  cleanup() {
    const lastActivity = this.getLastActivity()
    if (lastActivity && Date.now() - lastActivity > 24 * 60 * 60 * 1000) {
      this.remove(this.cookieKeys.sessionId)
      this.remove(this.cookieKeys.lastActivity)
    }
  }
}

export const cookieService = new CookieService()
export default cookieService
