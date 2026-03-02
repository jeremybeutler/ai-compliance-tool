<template>
  <div class="min-h-screen bg-gray-100 p-6 relative">
    <div class="max-w-6xl mx-auto grid grid-cols-12 gap-6">
      <ComplianceProgress :stats="stats" />

      <div class="col-span-3 bg-white rounded-xl shadow p-4">
        <EvidenceList />
      </div>

      <div class="col-span-6 bg-white rounded-xl shadow p-6 flex flex-col">
        <div v-if="loading" class="text-center p-10">Loading requirements...</div>

        <RequirementCard
          v-else-if="currentRequirement"
          :requirement="currentRequirement"
          :on-submit-review="handleSubmitReview"
        />
      </div>

      <div class="col-span-3">
        <AiAnalysisPanel :on-open-chat="() => (chatOpen = true)" />
      </div>
    </div>

    <ChatPanel v-if="chatOpen" :on-close="() => (chatOpen = false)" />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import AiAnalysisPanel from '../components/AiAnalysisPanel.vue'
import ChatPanel from '../components/ChatPanel.vue'
import ComplianceProgress from '../components/ComplianceProgress.vue'
import EvidenceList from '../components/EvidenceList.vue'
import RequirementCard from '../components/RequirementCard.vue'
import { createReview, getRequirements, getReviews } from '../lib/api'
import type { Requirement } from '../types/requirement'
import type { Review, ReviewStatus } from '../types/review'
import type { ComplianceStats } from '../types/stats'

const chatOpen = ref(false)
const requirements = ref<Requirement[]>([])
const reviews = ref<Review[]>([])
const currentIndex = ref(0)
const loading = ref(true)

const currentRequirement = computed(() => requirements.value[currentIndex.value])

const stats = computed<ComplianceStats>(() => {
  const reviewMap = new Map(reviews.value.map((review) => [review.requirement_id, review]))

  const counts: ComplianceStats = {
    passed: 0,
    failed: 0,
    notReviewed: 0,
  }

  for (const requirement of requirements.value) {
    const review = reviewMap.get(requirement.id)

    if (!review) {
      counts.notReviewed += 1
    } else if (review.status === 'PASS') {
      counts.passed += 1
    } else if (review.status === 'FAIL') {
      counts.failed += 1
    }
  }

  return counts
})

const loadData = async (): Promise<void> => {
  try {
    const [fetchedRequirements, fetchedReviews] = await Promise.all([getRequirements(), getReviews()])
    requirements.value = fetchedRequirements
    reviews.value = fetchedReviews
  } catch (err) {
    console.error('Failed to load data:', err)
  } finally {
    loading.value = false
  }
}

const handleSubmitReview = async (
  requirementId: string,
  status: ReviewStatus,
  rationale?: string,
): Promise<void> => {
  try {
    const newReview = await createReview({
      requirement_id: requirementId,
      status,
      rationale,
    })

    reviews.value = [...reviews.value, newReview]

    if (currentIndex.value < requirements.value.length - 1) {
      currentIndex.value += 1
    }
  } catch (err) {
    console.error('Failed to submit review', err)
    throw err
  }
}

onMounted(() => {
  void loadData()
})
</script>
