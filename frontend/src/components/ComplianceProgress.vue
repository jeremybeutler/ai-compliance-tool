<template>
  <div class="col-span-12 bg-white rounded-xl shadow p-6">
    <h2 class="font-semibold">Overall Compliance Progress</h2>
    <ul class="flex justify-center gap-4 text-sm mt-2">
      <li>✅ Passed: {{ stats.passed }}</li>
      <li>❌ Failed: {{ stats.failed }}</li>
      <li>❓ Not Reviewed: {{ stats.notReviewed }}</li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import type { ComplianceStats } from '../types/stats'

defineProps<{
  stats: ComplianceStats
}>()
</script>
