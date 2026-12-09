import { useState } from 'react'
import { chat } from '../api/client'

export default function Chat({ user, onLogout }) {
  const [messages, setMessages] = useState([
    { role: 'assistant', text: `Hi ${user.username}! Ask me: What is my PAN? / Tell about Hyderabad / Weather in Hyderabad`, agent: 'System' }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)

  const send = async (e) => {
    e.preventDefault()
    if (!input.trim()) return
    const q = input
    setInput('')
    setMessages(prev => [...prev, { role: 'user', text: q }])
    setLoading(true)
    try {
      const res = await chat({ username: user.username, question: q })
      setMessages(prev => [...prev, { role: 'assistant', text: res.data.answer, agent: res.data.agent_used }])
    } catch (err) {
      setMessages(prev => [...prev, { role: 'assistant', text: 'Backend error. Is FastAPI running on port 8000?', agent: 'Error' }])
    }
    setLoading(false)
  }

  const quick = (q) => { setInput(q); }

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col">
      {/* Header */}
      <div className="bg-white border-b px-6 py-4 flex justify-between items-center">
        <div>
          <h1 className="font-bold text-lg">🤖 SmartAssistant Pro</h1>
          <p className="text-xs text-gray-500">{user.username} | {user.city} | PAN: {user.pan_masked}</p>
        </div>
        <button onClick={onLogout} className="text-sm bg-red-50 text-red-600 px-4 py-2 rounded-lg">Logout</button>
      </div>

      {/* Quick buttons */}
      <div className="px-6 pt-4 flex gap-2 flex-wrap">
        <button onClick={() => quick('What is my PAN?')} className="text-xs bg-white border px-3 py-1.5 rounded-full">What is my PAN?</button>
        <button onClick={() => quick('Tell about Hyderabad')} className="text-xs bg-white border px-3 py-1.5 rounded-full">Tell about Hyderabad</button>
        <button onClick={() => quick('Weather in Hyderabad')} className="text-xs bg-white border px-3 py-1.5 rounded-full">Weather in Hyderabad</button>
        <button onClick={() => quick('Latest AI news')} className="text-xs bg-white border px-3 py-1.5 rounded-full">Latest AI news</button>
      </div>

      {/* Messages */}
      <div className="flex-1 px-6 py-4 space-y-4 overflow-y-auto max-w-3xl w-full mx-auto">
        {messages.map((m, i) => (
          <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-[80%] px-4 py-3 rounded-2xl text-sm whitespace-pre-wrap ${m.role === 'user' ? 'bg-black text-white' : 'bg-white border'}`}>
              {m.agent && m.role === 'assistant' && <div className="text- font-semibold text-blue-600 mb-1">{m.agent}</div>}
              {m.text}
            </div>
          </div>
        ))}
        {loading && <div className="text-sm text-gray-500">Thinking... routing to best agent...</div>}
      </div>

      {/* Input */}
      <form onSubmit={send} className="bg-white border-t p-4">
        <div className="max-w-3xl mx-auto flex gap-2">
          <input value={input} onChange={(e) => setInput(e.target.value)} placeholder="Ask anything..." className="flex-1 border rounded-full px-5 py-3 outline-none focus:ring-2 focus:ring-black" />
          <button className="bg-black text-white px-6 rounded-full">Send</button>
        </div>
      </form>
    </div>
  )
}