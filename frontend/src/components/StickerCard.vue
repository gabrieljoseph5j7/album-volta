<script setup>
import { computed } from 'vue'
import { getMediaUrl } from '../services/api'

const props = defineProps({
  estudiante: {
    type: Object,
    required: true,
  },
})

const emit = defineEmits(['select'])

const fotoUrl = computed(() => getMediaUrl(props.estudiante.foto))

const isCollected = computed(() => !!props.estudiante.foto)

function handleClick() {
  emit('select', props.estudiante)
}
</script>

<template>
  <div class="sticker-card" :class="{ collected: isCollected, empty: !isCollected }" @click="handleClick">
    <div class="sticker-image">
      <img v-if="fotoUrl" :src="fotoUrl" :alt="estudiante.nombre" />
      <div v-else class="sticker-placeholder">
        <svg viewBox="0 0 80 80" fill="none">
          <circle cx="40" cy="30" r="16" fill="currentColor" opacity="0.2" />
          <ellipse cx="40" cy="68" rx="24" ry="18" fill="currentColor" opacity="0.2" />
        </svg>
        <span class="sticker-number">{{ estudiante.cedula }}</span>
      </div>
    </div>
    <div class="sticker-info">
      <span class="sticker-name">{{ estudiante.apellido }}, {{ estudiante.nombre }}</span>
    </div>
  </div>
</template>

<style scoped>
.sticker-card {
  width: 150px;
  border-radius: 10px;
  overflow: hidden;
  background: linear-gradient(145deg, #ffffff, #f0f0f0);
  border: 2px solid #e0e0e0;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  transition: transform 0.2s, box-shadow 0.2s;
  cursor: pointer;
}

.sticker-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.15);
}

.sticker-card.collected {
  border-color: #ffd700;
  background: linear-gradient(145deg, #fffbe6, #fff8d0);
}

.sticker-card.empty {
  border-color: #d0d0d0;
  background: linear-gradient(145deg, #fafafa, #f0f0f0);
  opacity: 0.7;
}

.sticker-image {
  width: 100%;
  aspect-ratio: 1;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f5f5f5;
}

.sticker-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.sticker-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  width: 100%;
  height: 100%;
  color: #bbb;
}

.sticker-placeholder svg {
  width: 60px;
  height: 60px;
}

.sticker-number {
  font-size: 11px;
  font-weight: 700;
  color: #999;
  background: #e8e8e8;
  padding: 2px 8px;
  border-radius: 4px;
}

.sticker-info {
  padding: 8px 10px;
  text-align: center;
}

.sticker-name {
  font-size: 11px;
  font-weight: 600;
  color: #333;
  line-height: 1.3;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
