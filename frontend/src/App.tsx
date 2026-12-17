import { useEffect, useState } from 'react'
import { useRef } from 'react'
import { GrChat } from "react-icons/gr";
import './App.css'
type AssistantStatus = 'idle' | 'listening' | 'processing' | 'speaking' | 'error'

type AssistantEvent = {
  event: string
  status: AssistantStatus
  message: string
  transcript?: string
  response?: string
  chunk?: string
  conversation_id?: number
}

type ChatMessage = {
  id: number
  role: 'user' | 'assistant'
  content: string
  timestamp: string
}
type Conversation = {
  id: number
  title: string
  created_at?: string
  updated_at?: string
}

function App() {
  const [status, setStatus] = useState<AssistantStatus>('idle')
  const [connected, setConnected] = useState(false)
  const [transcript, setTranscript] = useState('Awaiting your next command...')
  const [response, setResponse] = useState('All systems operational. How can I help you?')
  const [activity, setActivity] = useState<string[]>(['Interface initialized'])
  const [messages, setMessages] = useState<ChatMessage[]>([])
  const [conversations, setConversations] = useState<Conversation[]>([])
  const [activeConversationId, setActiveConversationId] = useState<number | null>(null)
  const [sidebar, setSidebar] = useState(false)
  const streamingMessageId = useRef<number | null>(null)


  useEffect(() => {
    const loadConversations = async () => {
      try {
        const res = await fetch('http://localhost:8000/api/conversations')

        if (!res.ok) {
          throw new Error('Failed to load conversations')
        }

        const data: Conversation[] = await res.json()
        setConversations(data)

        if (data.length > 0) {
          const latestConversation = data[0]

          setActiveConversationId(latestConversation.id)

          const messagesRes = await fetch(
            `http://localhost:8000/api/conversations/${latestConversation.id}/messages`
          )

          if (!messagesRes.ok) {
            throw new Error('Failed to load messages')
          }

          const savedMessages: ChatMessage[] = await messagesRes.json()

          setMessages(savedMessages)
        }
      } catch (error) {
        console.error('Error loading conversation history:', error)
      }
    }

    loadConversations()
    const socket = new WebSocket('ws://localhost:8000/ws')

    socket.onopen = () => {
      setConnected(true)
      setActivity(previous => ['Connected to assistant backend', ...previous].slice(0, 6))
    }


    socket.onmessage = (message) => {
      const data: AssistantEvent = JSON.parse(message.data)

      if (data.event === 'connected') return

      setStatus(data.status)
      if (data.event === 'conversation_created' && data.conversation_id) {
        setActiveConversationId(data.conversation_id)

        setConversations(previous => {
          const exists = previous.some(
            conversation => conversation.id === data.conversation_id
          )

          if (exists) {
            return previous
          }

          return [
            {
              id: data.conversation_id!,
              title: 'Voice Conversation',
              created_at: new Date().toISOString(),
              updated_at: new Date().toISOString(),
            },
            ...previous,
          ]
        })
      }

      if (data.event === 'transcript_received' && data.transcript) {
        setTranscript(data.transcript)

        setMessages(previous => [
          ...previous,
          {
            id: Date.now(),
            role: 'user',
            content: data.transcript!,
            timestamp: new Date().toLocaleTimeString(),
          },
        ])
      }

      if (data.event === 'action_completed' && data.response) {
        setResponse(data.response)

        setMessages(previous => [
          ...previous,
          {
            id: Date.now(),
            role: 'assistant',
            content: data.response!,
            timestamp: new Date().toLocaleTimeString(),
          },
        ])
      }

      if (data.event === 'assistant_ready') {
        setResponse(data.message)
      }
      if (data.event === 'response_started') {
        const id = Date.now()

        streamingMessageId.current = id

        setMessages((prev) => [
          ...prev,
          {
            id,
            role: 'assistant',
            content: '',
            timestamp: new Date().toLocaleTimeString(),
          },
        ])
      }

      if (data.event === 'response_chunk') {
        const id = streamingMessageId.current

        if (id !== null && data.chunk) {
          setMessages((prev) =>
            prev.map((message) =>
              message.id === id
                ? {
                  ...message,
                  content: message.content + data.chunk,
                }
                : message
            )
          )
        }
        return
      }

      if (data.event === 'response_completed') {
        streamingMessageId.current = null

        if (data.response) {
          setResponse(data.response)
        }
      }

      const activityEvents = [
        'transcript_received',
        'processing',
        'action_started',
        'action_completed',
        'response_started',
        'response_completed',
        'assistant_shutdown',
        'error',
      ]

      if (activityEvents.includes(data.event)) {
        setActivity(previous => [
          data.message,
          ...previous,
        ].slice(0, 6))
      }
    }


    socket.onclose = () => {
      setConnected(false)
      setStatus('idle')
    }

    socket.onerror = () => {
      setConnected(false)
    }

    return () => {
      socket.close()
    }
  }, [])
    const selectConversation = async (conversationId: number) => {
        try {

            const activateResponse = await fetch(
                `http://localhost:8000/api/conversations/${conversationId}/activate`,
                { method: 'POST' }
            )

            if (!activateResponse.ok) {
                throw new Error('Failed to activate conversation')
            }


            const messagesResponse = await fetch(
                `http://localhost:8000/api/conversations/${conversationId}/messages`
            )

            if (!messagesResponse.ok) {
                throw new Error('Failed to load messages')
            }

            const savedMessages: ChatMessage[] = await messagesResponse.json()

            setMessages(savedMessages)
            setActiveConversationId(conversationId)
            setSidebar(false)

        } catch (error) {
            console.error('Error switching conversations:', error)
        }
    }
    const createNewConversation = async()=>{
      try{
          const newConvoResponse = await fetch('http://localhost:8000/api/conversations',
              {
                  method: 'POST',
                  headers: {
                      'Content-Type': 'application/json'
                  },
                  body: JSON.stringify({title:"New Conversation"})
              })
          if (!newConvoResponse.ok) {
              throw new Error('Failed to create new conversation')
          }
          const newConversation:Conversation = await newConvoResponse.json()
          const activateResponse = await fetch(
              `http://localhost:8000/api/conversations/${newConversation.id}/activate`,
              { method: 'POST' }
          )

          if (!activateResponse.ok) {
              throw new Error('Failed to activate new conversation')
          }

          // Update frontend state
          setConversations(previous => [newConversation, ...previous])
          setActiveConversationId(newConversation.id)
          setMessages([])
          setSidebar(false)

      } catch (error) {
          console.error('Error creating conversation:', error)
      }
    }
  const statusLabels: Record<AssistantStatus, string> = {
    idle: 'STANDING BY',
    listening: 'LISTENING',
    processing: 'PROCESSING',
    speaking: 'SPEAKING',
    error: 'SYSTEM ERROR',
  }

  return (
    <div className="app">
      <header className="topbar">
        <div className="brand">
          <div className="brand-icon">KS</div>
          <div>
            <h1>ERIN</h1>
            <span>PERSONAL AI ASSISTANT</span>
          </div>
        </div>

        <div className={`connection ${connected ? 'online' : 'offline'}`}>
          <span className="connection-dot" />
          {connected ? 'SYSTEM ONLINE' : 'SYSTEM OFFLINE'}
        </div>

        <div className="clock">LOCAL INTERFACE</div>
      </header>

      <main className="dashboard">
        <section className="main-panel">
            {sidebar && (
                <div className="convo-history">
                    <div className="convo-history-header">
                        <span className="section-label">Conversations</span>

                        <button className={"new-chat"} onClick={createNewConversation}>
                            + New Chat
                        </button>
                    </div>
                    <div className="convo-list">
                        {conversations.map((conversation) => (
                            <div
                                key={conversation.id}
                                className={`convo-card ${
                                    activeConversationId === conversation.id ? 'active' : ''
                                }`}
                                onClick={() => selectConversation(conversation.id)}
                            >
                                <span>{conversation.title}</span>
                            </div>
                        ))}
                    </div>
                </div>
            )}
            <div className={"main-panel-header"}>
                <div className="section-label">VOICE INTERFACE</div>
                <GrChat className="convo-menu" onClick={()=>{setSidebar(!sidebar)}} />

            </div>


          <div className={`orb-container orb-${status}`}>
            <div className="orb-ring ring-one" />
            <div className="orb-ring ring-two" />
            <div className="orb-ring ring-three" />
            <div className="orb">
              <div className="orb-core" />
            </div>
          </div>

          <div className="assistant-status">
            <span className="status-indicator" />
            <h2>{statusLabels[status]}</h2>
            <p>
              {status === 'listening' && 'Listening for your command'}
              {status === 'processing' && 'Processing your request'}
              {status === 'speaking' && 'Preparing your response'}
              {status === 'idle' && 'Your assistant is standing by'}
              {status === 'error' && 'Something needs attention'}
            </p>
          </div>

          <div className="voice-visualizer">
            {Array.from({ length: 30 }, (_, i) => (
              <span key={i} style={{ animationDelay: `${i * 0.04}s` }} />
            ))}
          </div>


          <div className="conversation-panel">
            <div className="conversation-header">
              <span className="section-label">
                {conversations.find(
                  conversation => conversation.id === activeConversationId
                )?.title ?? 'CONVERSATION HISTORY'}
              </span>
              <span className="message-count">
                {messages.length} MESSAGES
              </span>
            </div>

            <div className="conversation-messages">
              {messages.length === 0 ? (
                <div className="empty-conversation">
                  <span>◈</span>
                  <p>No conversations yet</p>
                  <small>Speak to JARVIS to begin</small>
                </div>
              ) : (
                messages.map((message) => (
                  <div
                    key={message.id}
                    className={`chat-message ${message.role}`}
                  >
                    <div className="message-heading">
                      <strong>
                        {message.role === 'user' ? 'YOU' : 'ERIN'}
                      </strong>
                      <span>{message.timestamp}</span>
                    </div>

                    <p>{message.content}</p>
                  </div>
                ))
              )}
            </div>
          </div>

        </section>

        <aside className="side-panel">

          <div className="panel-card">
            <span className="section-label">SYSTEM STATUS</span>
            <div className="status-row">
              <span>Voice recognition</span>
              <strong>READY</strong>
            </div>
            <div className="status-row">
              <span>AI model</span>
              <strong>OLLAMA</strong>
            </div>
            <div className="status-row">
              <span>Backend</span>
              <strong>{connected ? 'ONLINE' : 'OFFLINE'}</strong>
            </div>
          </div>

          <div className="panel-card activity-card">
            <span className="section-label">ACTIVITY LOG</span>
            {activity.map((item, index) => (
              <div className="activity-item" key={`${item}-${index}`}>
                <span className={`activity-dot ${index > 0 ? 'muted' : ''}`} />
                <div>
                  <strong>{item}</strong>
                  <p>{index === 0 ? 'Most recent event' : 'Previous event'}</p>
                </div>
              </div>
            ))}


          </div>

          <div className="panel-card">
            <span className="section-label">ASSISTANT RESPONSE</span>
            <p className="response-text">{response}</p>
          </div>
        </aside>
      </main>

      <footer>
        <span>ERIN AI INTERFACE</span>
        <span>VERSION 0.1.0 · DEVELOPMENT BUILD</span>
      </footer>
    </div>
  )
}

export default App
