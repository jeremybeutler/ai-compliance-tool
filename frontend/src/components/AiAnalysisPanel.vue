<template>
  <div class="bg-white rounded-xl shadow p-4 space-y-4">
    <h2 class="font-semibold text-lg">AI Analysis</h2>

    <div class="bg-yellow-100 p-3 rounded-lg text-sm">
      <div><strong>Status:</strong> Partially Met</div>
      <div><strong>Confidence:</strong> Medium</div>
    </div>

    <div class="text-sm space-y-1">
      <h3 class="font-semibold">Summary</h3>
      <p>
        Multi-factor authentication is enforced, but there is no formal
        device authorization policy.
      </p>
    </div>

    <div class="text-sm">
      <h3 class="font-semibold">Why?</h3>
      <ul class="space-y-1">
        <li>✅ MFA enforced</li>
        <li>❌ No documented device authorization policy</li>
      </ul>
    </div>

    <div class="space-y-2">
      <button class="w-full border rounded-lg py-2 text-sm hover:bg-gray-50">
        What evidence is missing?
      </button>
      <button class="w-full border rounded-lg py-2 text-sm hover:bg-gray-50">
        What assumptions are you making?
      </button>
    </div>

    <div v-if="onOpenChat" class="pt-2">
      <button
        class="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition"
        @click="onOpenChat()"
      >
        💬 Open Full AI Chat
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  onOpenChat?: () => void
}>()
</script>
