import { defineStore } from 'pinia'
import { sendMessage, getConversations, getMessages } from '@/api/chat'

export const useChatStore = defineStore('chat', {
  state: () => ({
    conversations: [],
    currentConversationId: null,
    messages: [],
    loading: false
  }),
  
  actions: {
    async sendMessage(message, conversationId = null) {
      this.loading = true
      try {
        const res = await sendMessage({ message, conversation_id: conversationId })
        
        this.messages.push({
          id: res.id,
          conversation_id: res.conversation_id,
          message_type: 'assistant',
          content: res.content,
          created_at: res.created_at
        })
        
        this.currentConversationId = res.conversation_id
        
        await this.fetchConversations()
        return res
      } catch (error) {
        throw error
      } finally {
        this.loading = false
      }
    },
    
    async fetchConversations() {
      try {
        const res = await getConversations()
        this.conversations = res
        return res
      } catch (error) {
        throw error
      }
    },
    
    async fetchMessages(conversationId) {
      try {
        const res = await getMessages(conversationId)
        this.messages = res
        this.currentConversationId = conversationId
        return res
      } catch (error) {
        throw error
      }
    },
    
    addUserMessage(message) {
      this.messages.push({
        message_type: 'user',
        content: message,
        created_at: new Date().toISOString()
      })
    },
    
    clearMessages() {
      this.messages = []
      this.currentConversationId = null
    }
  }
})
