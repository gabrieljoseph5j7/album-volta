import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
})

export function getCursos() {
  return api.get('/cursos/')
}

export function getEstudiantes() {
  return api.get('/estudiantes/')
}

export function getMediaUrl(path) {
  if (!path) return null
  if (path.startsWith('http')) return path
  return `${window.location.origin}${path}`
}
