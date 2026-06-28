import { useState, useRef, useEffect } from 'react'
import { Send, Bot, User } from 'lucide-react'
import { sendChat } from '../services/api'
import ReactMarkdown from 'react-markdown'

export default function Chat({ userId }) {
  const [messages, setMessages] = useState([
    { role: 'bot', text: "Hey! I'm your Last-Minute Life Saver 🚀\n\nTell me what you need to accomplish and I'll help you plan, prioritize, and stay on track.\n\nTry: *\"I have a research paper due Friday\"*" }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const bottomRef = useRef(null)

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages])

  const handleSend = async () => {
    if (!input.trim() || loading) return
    const userMsg = input.trim()
    setInput('')
    setMessages(prev => [...prev, { role: 'user', text: userMsg }])
    setLoading(true)

    try {
      const data = await sendChat(userMsg, userId)
      setMessages(prev => [...prev, { role: 'bot', text: data.reply }])
    } catch (err) {
      setMessages(prev => [...prev, { role: 'bot', text: 'Sorry, something went wrong. Try again!' }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex flex-col h-[calc(100vh-64px)]">
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((msg, i) => (
          <div key={i} className={`flex gap-3 ${msg.role === 'user' ? 'justify-end' : ''}`}>
            {msg.role === 'bot' && <div className="w-8 h-8 rounded-full bg-blue-100 flex items-center justify-center shrink-0"><Bot size={16} className="text-blue-600" /></div>}
            <div className={`max-w-[70%] px-4 py-3 rounded-2xl text-sm ${
              msg.role === 'user' ? 'bg-blue-600 text-white' : 'bg-white border shadow-sm'
            }`}>
              {msg.role === 'bot' ? <ReactMarkdown className="prose prose-sm">{msg.text}</ReactMarkdown> : msg.text}
            </div>
            {msg.role === 'user' && <div className="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center shrink-0"><User size={16} /></div>}
          </div>
        ))}
        {loading && (
          <div className="flex gap-3">
            <div className="w-8 h-8 rounded-full bg-blue-100 flex items-center justify-center"><Bot size={16} className="text-blue-600" /></div>
            <div className="bg-white border shadow-sm px-4 py-3 rounded-2xl"><span className="animate-pulse">Thinking...</span></div>
          </div>
        )}
        <div ref={bottomRef} />
      </div>
      <div className="border-t p-4 bg-white">
        <div className="flex gap-2 max-w-3xl mx-auto">
          <input
            value={input}
            onChange={e => setInput(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && handleSend()}
            placeholder="Tell me what you need to get done..."
            className="flex-1 border rounded-xl px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-400"
          />
          <button onClick={handleSend} disabled={loading} className="bg-blue-600 text-white p-3 rounded-xl hover:bg-blue-700 disabled:opacity-50" aria-label="Send message">
            <Send size={20} />
          </button>
        </div>
      </div>
    </div>
  )
}
