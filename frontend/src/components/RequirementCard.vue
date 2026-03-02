<template>
  <div class="w-full bg-white p-0 flex flex-col h-[520px]">
    <div class="text-sm text-gray-500 mb-4 text-center">
      Framework: {{ requirement.framework.name }} • Req {{ requirement.control_id }}
    </div>

    <div
      class="relative flex-1 cursor-pointer [perspective:1200px] mb-6"
      @click="flipped = !flipped"
    >
      <div
        :class="[
          'relative w-full h-full transition-transform duration-700 ease-in-out [transform-style:preserve-3d]',
          flipped ? 'rotate-y-180' : '',
        ]"
      >
        <div class="absolute inset-0 bg-white rounded-xl border flex items-center justify-center p-6 backface-hidden">
          <h2 class="text-2xl font-semibold text-center">{{ requirement.title }}</h2>
        </div>

        <div class="absolute inset-0 bg-gray-50 rounded-xl border p-8 overflow-y-auto rotate-y-180 backface-hidden flex flex-col justify-start">
          <p class="text-lg loading-relaxed text-center">{{ requirement.description }}</p>
        </div>
      </div>
    </div>

    <textarea
      v-model="rationale"
      class="border rounded-xl p-4 text-sm resize-none mb-6 h-28"
      placeholder="Enter your rationale..."
    />

    <div class="flex justify-center gap-6 mt-auto">
      <button
        class="bg-red-500 text-white px-10 py-3 rounded-lg hover:bg-red-600 transition disabled:opacity-60"
        :disabled="loading"
        @click="handleReview('FAIL')"
      >
        {{ loading ? 'Submitting...' : '✕ Fail' }}
      </button>
      <button
        class="bg-green-500 text-white px-10 py-3 rounded-lg hover:bg-green-600 transition disabled:opacity-60"
        :disabled="loading"
        @click="handleReview('PASS')"
      >
        {{ loading ? 'Submitting...' : '✓ Pass' }}
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { Requirement } from '../types/requirement'
import type { ReviewStatus } from '../types/review'

const props = defineProps<{
  requirement: Requirement
  onSubmitReview: (requirementId: string, status: ReviewStatus, rationale?: string) => Promise<void>
}>()

const rationale = ref('')
const flipped = ref(false)
const loading = ref(false)

const handleReview = async (status: ReviewStatus): Promise<void> => {
  if (loading.value) {
    return
  }

  try {
    loading.value = true
    await props.onSubmitReview(props.requirement.id, status, rationale.value)
  } catch (err) {
    console.error('Review failed:', err)
  } finally {
    loading.value = false
  }
}
</script>
