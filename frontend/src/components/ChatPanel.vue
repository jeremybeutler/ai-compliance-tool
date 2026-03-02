<template>
  <div>
    <div class="fixed inset-0 bg-black/20 z-40" @click="onClose" />

    <div class="fixed right-0 top-0 h-full w-[420px] bg-white shadow-2xl z-50 flex flex-col">
      <div class="p-4 border-b flex justify-between items-center">
        <h2 class="font-semibold">AI Chat</h2>
        <button class="text-gray-500 hover:text-black" @click="onClose">✕</button>
      </div>

      <div class="flex-1 overflow-y-auto p-4 space-y-3">
        <div
          v-for="(msg, idx) in messages"
          :key="idx"
          :class="[
            'p-3 rounded-xl text-sm max-w-[85%]',
            msg.role === 'user' ? 'bg-blue-500 text-white ml-auto' : 'bg-gray-100 text-gray-800',
          ]"
        >
          {{ msg.content }}
        </div>
      </div>

      <div class="p-4 border-t flex gap-2">
        <input
          v-model="input"
          class="flex-1 border rounded-lg px-3 py-2 text-sm"
          placeholder="Ask about missing evidence, assumptions, controls..."
          @keydown.enter="sendMessage"
        />
        <button class="bg-green-500 text-white px-4 rounded-lg hover:bg-green-600" @click="sendMessage">
          Send
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface Message {
  role: 'assistant' | 'user'
  content: string
}

defineProps<{
  onClose: () => void
}>()

const messages = ref<Message[]>([
  {
    role: 'assistant',
    content: 'Ask me anything about this requirement or its evidence.',
  },
])

const input = ref('')

const sendMessage = (): void => {
  if (!input.value.trim()) {
    return
  }

  messages.value = [
    ...messages.value,
    { role: 'user', content: input.value },
    { role: 'assistant', content: '(AI response placeholder)' },
  ]

  input.value = ''
}
</script>
