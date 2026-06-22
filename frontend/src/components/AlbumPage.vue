<script setup>
import { ref, onMounted, computed } from 'vue'
import { getCursos } from '../services/api'
import StickerCard from './StickerCard.vue'
import StudentModal from './StudentModal.vue'

const cursos = ref([])
const loading = ref(true)
const error = ref(null)
const activePage = ref(0)

onMounted(async () => {
  try {
    const res = await getCursos()
    cursos.value = res.data
  } catch (e) {
    error.value = 'Error al cargar el álbum. ¿Está el servidor corriendo?'
  } finally {
    loading.value = false
  }
})

const totalEstudiantes = computed(() =>
  cursos.value.reduce((sum, c) => sum + (c.estudiantes?.length || 0), 0)
)

const collectedCount = computed(() =>
  cursos.value.reduce((sum, c) => sum + (c.estudiantes?.filter(e => e.foto)?.length || 0), 0)
)

const currentCurso = computed(() => cursos.value[activePage.value])
const selectedEstudiante = ref(null)

function goToPage(index) {
  activePage.value = index
}

function selectEstudiante(est) {
  selectedEstudiante.value = est
}

function closeModal() {
  selectedEstudiante.value = null
}
</script>

<template>
  <div class="album">
    <header class="album-header">
      <div class="album-title-row">
        <h1 class="album-title">Álbum Escolar 2026</h1>
        <div class="album-progress">
          <div class="progress-bar">
            <div
              class="progress-fill"
              :style="{ width: totalEstudiantes ? (collectedCount / totalEstudiantes) * 100 + '%' : '0%' }"
            ></div>
          </div>
          <span class="progress-text">{{ collectedCount }} / {{ totalEstudiantes }}</span>
        </div>
      </div>
      <nav class="page-tabs">
        <button
          v-for="(curso, i) in cursos"
          :key="curso.id"
          class="page-tab"
          :class="{ active: i === activePage }"
          @click="goToPage(i)"
        >
          {{ curso.nombre }}
        </button>
      </nav>
    </header>

    <div v-if="loading" class="album-loading">
      <div class="spinner"></div>
      <p>Cargando álbum...</p>
    </div>

    <div v-else-if="error" class="album-error">
      <p>{{ error }}</p>
      <button class="retry-btn" @click="window.location.reload()">Reintentar</button>
    </div>

    <div v-else-if="cursos.length === 0" class="album-empty">
      <p>No hay cursos disponibles. Agrega algunos desde el panel de administración.</p>
    </div>

    <div v-else class="album-content">
      <div class="course-header">
        <h2 class="course-title">{{ currentCurso.nombre }}</h2>
        <span class="course-year">{{ currentCurso.anio }}</span>
        <p v-if="currentCurso.descripcion" class="course-desc">{{ currentCurso.descripcion }}</p>
      </div>

      <div class="stickers-grid">
        <StickerCard
          v-for="estudiante in currentCurso.estudiantes"
          :key="estudiante.cedula"
          :estudiante="estudiante"
          @select="selectEstudiante"
        />
      </div>
    </div>

    <StudentModal
      v-if="selectedEstudiante"
      :estudiante="selectedEstudiante"
      @close="closeModal"
    />
  </div>
</template>

<style scoped>
.album {
  max-width: 1100px;
  margin: 0 auto;
  padding: 20px;
  min-height: 100vh;
}

.album-header {
  background: linear-gradient(135deg, #1a237e, #283593);
  border-radius: 16px;
  padding: 24px 32px;
  margin-bottom: 24px;
  box-shadow: 0 4px 20px rgba(26, 35, 126, 0.3);
}

.album-title-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}

.album-title {
  font-size: 28px;
  font-weight: 800;
  color: #ffd700;
  margin: 0;
  letter-spacing: -0.5px;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
}

.album-progress {
  display: flex;
  align-items: center;
  gap: 12px;
}

.progress-bar {
  width: 180px;
  height: 12px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 6px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #ffd700, #ffeb3b);
  border-radius: 6px;
  transition: width 0.5s ease;
}

.progress-text {
  color: #fff;
  font-size: 14px;
  font-weight: 600;
  white-space: nowrap;
}

.page-tabs {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.page-tab {
  padding: 8px 16px;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 20px;
  background: transparent;
  color: #fff;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
}

.page-tab:hover {
  background: rgba(255, 255, 255, 0.1);
}

.page-tab.active {
  background: #ffd700;
  color: #1a237e;
  border-color: #ffd700;
  font-weight: 700;
}

.album-loading,
.album-error,
.album-empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 80px 20px;
  color: #666;
}

.spinner {
  width: 48px;
  height: 48px;
  border: 4px solid #e0e0e0;
  border-top-color: #1a237e;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin-bottom: 16px;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.retry-btn {
  margin-top: 12px;
  padding: 10px 24px;
  background: #1a237e;
  color: #fff;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
}

.course-header {
  text-align: center;
  margin-bottom: 24px;
  padding: 20px;
  background: linear-gradient(135deg, #e8eaf6, #c5cae9);
  border-radius: 12px;
}

.course-title {
  font-size: 24px;
  font-weight: 700;
  color: #1a237e;
  margin: 0 0 4px;
}

.course-year {
  font-size: 14px;
  color: #5c6bc0;
  font-weight: 600;
}

.course-desc {
  margin-top: 8px;
  font-size: 14px;
  color: #555;
}

.stickers-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  justify-content: center;
}
</style>
