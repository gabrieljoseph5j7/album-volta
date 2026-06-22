<script setup>
import { computed, onMounted, ref } from 'vue'
import { getMediaUrl } from '../services/api'

const props = defineProps({
  estudiante: { type: Object, required: true },
})

const emit = defineEmits(['close'])

const visible = ref(false)
const fotoUrl = computed(() => getMediaUrl(props.estudiante.foto))
const ficha = computed(() => props.estudiante.ficha)

const tipoViviendaMap = {
  propia: 'Propia',
  alquilada: 'Alquilada',
  prestada: 'Prestada',
  otro: 'Otro',
}

onMounted(() => {
  requestAnimationFrame(() => {
    visible.value = true
  })
})

function close() {
  visible.value = false
  setTimeout(() => emit('close'), 300)
}

function formatFecha(dateStr) {
  if (!dateStr) return '—'
  const [y, m, d] = dateStr.split('-')
  return `${d}/${m}/${y}`
}
</script>

<template>
  <Teleport to="body">
    <div class="modal-backdrop" :class="{ visible }" @click.self="close">
      <div class="genie-lamp"></div>

      <div class="modal-container" :class="{ visible }">
        <button class="close-btn" @click="close">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
            <path d="M18 6L6 18M6 6l12 12" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" />
          </svg>
        </button>

        <div class="modal-body">
          <div class="student-photo-section">
            <div class="photo-frame" :class="{ hasphoto: !!fotoUrl }">
              <img v-if="fotoUrl" :src="fotoUrl" :alt="estudiante.nombre" />
              <div v-else class="photo-placeholder">
                <svg viewBox="0 0 100 100" fill="none">
                  <circle cx="50" cy="38" r="22" fill="currentColor" opacity="0.15" />
                  <ellipse cx="50" cy="85" rx="32" ry="24" fill="currentColor" opacity="0.15" />
                </svg>
                <span>Sin foto</span>
              </div>
            </div>
            <h2 class="student-name">{{ estudiante.apellido }}, {{ estudiante.nombre }}</h2>
            <div class="student-meta">
              <span class="meta-badge">C.I. {{ estudiante.cedula }}</span>
              <span class="meta-badge">{{ formatFecha(estudiante.fecha_nacimiento) }}</span>
            </div>
          </div>

          <div class="ficha-section">
            <h3 class="ficha-title">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="4" width="18" height="16" rx="2" />
                <path d="M8 2v4M16 2v4M3 10h18" />
              </svg>
              Ficha Socioeconómica
            </h3>

            <div v-if="ficha" class="ficha-grid">
              <div class="ficha-item">
                <span class="ficha-label">Dirección</span>
                <span class="ficha-value">{{ ficha.direccion || '—' }}</span>
              </div>
              <div class="ficha-item">
                <span class="ficha-label">Teléfono de contacto</span>
                <span class="ficha-value">{{ ficha.telefono_contacto || '—' }}</span>
              </div>
              <div class="ficha-item">
                <span class="ficha-label">Nombre del padre</span>
                <span class="ficha-value">{{ ficha.nombre_padre || '—' }}</span>
              </div>
              <div class="ficha-item">
                <span class="ficha-label">Nombre de la madre</span>
                <span class="ficha-value">{{ ficha.nombre_madre || '—' }}</span>
              </div>
              <div class="ficha-item">
                <span class="ficha-label">Ingreso familiar</span>
                <span class="ficha-value">{{ ficha.ingreso_familiar ? 'Gs. ' + Number(ficha.ingreso_familiar).toLocaleString() : '—' }}</span>
              </div>
              <div class="ficha-item">
                <span class="ficha-label">Tipo de vivienda</span>
                <span class="ficha-value">{{ tipoViviendaMap[ficha.tipo_vivienda] || ficha.tipo_vivienda || '—' }}</span>
              </div>
              <div class="ficha-item">
                <span class="ficha-label">N° de hermanos</span>
                <span class="ficha-value">{{ ficha.numero_hermanos ?? '—' }}</span>
              </div>
              <div class="ficha-item">
                <span class="ficha-label">Seguro médico</span>
                <span class="ficha-value" :class="{ yes: ficha.seguro_medico }">{{ ficha.seguro_medico ? 'Sí' : 'No' }}</span>
              </div>
              <div v-if="ficha.observaciones" class="ficha-item full">
                <span class="ficha-label">Observaciones</span>
                <span class="ficha-value">{{ ficha.observaciones }}</span>
              </div>
            </div>

            <div v-else class="no-ficha">
              <p>No hay ficha socioeconómica registrada para este estudiante.</p>
            </div>
          </div>
        </div>

        <div class="sparkle s1"></div>
        <div class="sparkle s2"></div>
        <div class="sparkle s3"></div>
        <div class="sparkle s4"></div>
        <div class="sparkle s5"></div>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0);
  transition: background 0.4s ease;
  padding: 20px;
}

.modal-backdrop.visible {
  background: rgba(0, 0, 0, 0.6);
}

/* Genie lamp glow */
.genie-lamp {
  position: fixed;
  width: 120px;
  height: 120px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 215, 0, 0.3), transparent 70%);
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.5s ease;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
}

.modal-backdrop.visible .genie-lamp {
  opacity: 1;
  animation: lampPulse 2s ease-in-out infinite;
}

@keyframes lampPulse {
  0%, 100% { transform: translate(-50%, -50%) scale(1); opacity: 0.3; }
  50% { transform: translate(-50%, -50%) scale(1.5); opacity: 0.6; }
}

/* Aladdin genie reveal animation */
.modal-container {
  position: relative;
  background: linear-gradient(160deg, #fffcf0, #fff8e1, #fff3cd);
  border-radius: 20px;
  max-width: 680px;
  width: 100%;
  max-height: 85vh;
  overflow-y: auto;
  box-shadow:
    0 20px 60px rgba(0, 0, 0, 0.3),
    0 0 40px rgba(255, 215, 0, 0.15),
    inset 0 1px 0 rgba(255, 255, 255, 0.6);
  border: 2px solid rgba(255, 215, 0, 0.3);
  transform-origin: center bottom;
  transform: scale(0.3) translateY(60px) rotateX(15deg);
  opacity: 0;
  transition: none;
}

.modal-container.visible {
  animation: genieReveal 0.7s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
}

@keyframes genieReveal {
  0% {
    transform: scale(0.2) translateY(80px) rotateX(25deg);
    opacity: 0;
    filter: blur(8px);
  }
  40% {
    transform: scale(1.08) translateY(-10px) rotateX(0deg);
    opacity: 1;
    filter: blur(0);
  }
  70% {
    transform: scale(0.97) translateY(4px);
  }
  85% {
    transform: scale(1.02) translateY(-2px);
  }
  100% {
    transform: scale(1) translateY(0);
    opacity: 1;
  }
}

/* Sparkles / magic dust */
.sparkle {
  position: absolute;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  pointer-events: none;
  opacity: 0;
}

.modal-container.visible .sparkle {
  animation: sparkleBurst 1s ease-out forwards;
}

.sparkle.s1 { background: #ffd700; top: 10%; left: 5%; animation-delay: 0.1s; }
.sparkle.s2 { background: #ff6b35; top: 20%; right: 8%; animation-delay: 0.2s; width: 6px; height: 6px; }
.sparkle.s3 { background: #ffd700; bottom: 30%; left: 3%; animation-delay: 0.15s; width: 5px; height: 5px; }
.sparkle.s4 { background: #ffaa00; bottom: 15%; right: 5%; animation-delay: 0.25s; width: 10px; height: 10px; }
.sparkle.s5 { background: #ffd700; top: 50%; left: 50%; animation-delay: 0.05s; width: 12px; height: 12px; }

@keyframes sparkleBurst {
  0% {
    transform: scale(0) translate(0, 0);
    opacity: 1;
  }
  50% {
    opacity: 1;
  }
  100% {
    transform: scale(0) translate(var(--dx, 40px), var(--dy, -40px));
    opacity: 0;
  }
}

.sparkle.s1 { --dx: -30px; --dy: -50px; }
.sparkle.s2 { --dx: 40px; --dy: -30px; }
.sparkle.s3 { --dx: -20px; --dy: 40px; }
.sparkle.s4 { --dx: 30px; --dy: 50px; }
.sparkle.s5 { --dx: 0px; --dy: -60px; }

.close-btn {
  position: sticky;
  top: 12px;
  float: right;
  margin-right: 12px;
  z-index: 10;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  border: none;
  background: rgba(0, 0, 0, 0.08);
  color: #666;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s;
}

.close-btn:hover {
  background: rgba(0, 0, 0, 0.15);
  color: #333;
  transform: rotate(90deg);
}

.modal-body {
  padding: 32px;
  display: flex;
  gap: 28px;
}

/* Student photo */
.student-photo-section {
  flex-shrink: 0;
  width: 220px;
  text-align: center;
}

.photo-frame {
  width: 200px;
  height: 200px;
  border-radius: 16px;
  overflow: hidden;
  margin: 0 auto 16px;
  border: 3px solid #e0e0e0;
  background: #f5f5f5;
}

.photo-frame.hasphoto {
  border-color: #ffd700;
  box-shadow: 0 4px 16px rgba(255, 215, 0, 0.3);
}

.photo-frame img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.photo-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #bbb;
  gap: 8px;
  font-size: 13px;
}

.photo-placeholder svg {
  width: 80px;
  height: 80px;
}

.student-name {
  font-size: 18px;
  font-weight: 700;
  color: #1a237e;
  margin: 0 0 8px;
  line-height: 1.3;
}

.student-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  justify-content: center;
}

.meta-badge {
  display: inline-block;
  padding: 4px 10px;
  background: #e8eaf6;
  color: #3949ab;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 600;
}

/* Ficha section */
.ficha-section {
  flex: 1;
  min-width: 0;
}

.ficha-title {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 16px;
  font-weight: 700;
  color: #1a237e;
  margin: 0 0 16px;
  padding-bottom: 12px;
  border-bottom: 2px solid rgba(255, 215, 0, 0.4);
}

.ficha-grid {
  display: grid;
  gap: 12px;
}

.ficha-item {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.ficha-item.full {
  grid-column: 1 / -1;
}

.ficha-label {
  font-size: 11px;
  font-weight: 600;
  color: #999;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.ficha-value {
  font-size: 14px;
  color: #333;
  font-weight: 500;
}

.ficha-value.yes {
  color: #2e7d32;
  font-weight: 700;
}

.no-ficha {
  padding: 20px;
  text-align: center;
  color: #999;
  font-size: 14px;
}

/* Scrollbar */
.modal-container::-webkit-scrollbar {
  width: 6px;
}

.modal-container::-webkit-scrollbar-track {
  background: transparent;
}

.modal-container::-webkit-scrollbar-thumb {
  background: rgba(255, 215, 0, 0.3);
  border-radius: 3px;
}

@media (max-width: 640px) {
  .modal-body {
    flex-direction: column;
    padding: 20px;
  }

  .student-photo-section {
    width: 100%;
  }

  .photo-frame {
    width: 160px;
    height: 160px;
  }
}
</style>
