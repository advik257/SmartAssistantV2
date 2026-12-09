import { useState } from 'react'
import { register, login } from '../api/client'

export default function Login({ onLogin }) {
  const [isRegister, setIsRegister] = useState(false)
  const [form, setForm] = useState({ username: '', password: '', city: '', pan: '' })
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value })

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(''); setSuccess('')
    try {
      if (isRegister) {
        await register(form)
        setSuccess('Registered! Now login.')
        setIsRegister(false)
      } else {
        const res = await login({ username: form.username, password: form.password })
        onLogin(res.data)
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed. Check backend is running on port 8000.')
    }
  }

  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center p-4">
      <div className="bg-white w-full max-w-md rounded-2xl shadow-lg p-8">
        <h1 className="text-2xl font-bold text-center mb-1">🤖 SmartAssistant Pro</h1>
        <p className="text-gray-500 text-center text-sm mb-6">{isRegister ? 'Create account' : 'Login to continue'}</p>

        {error && <div className="bg-red-50 text-red-600 text-sm p-3 rounded-lg mb-4">{error}</div>}
        {success && <div className="bg-green-50 text-green-600 text-sm p-3 rounded-lg mb-4">{success}</div>}

        <form onSubmit={handleSubmit} className="space-y-4">
          <input name="username" value={form.username} onChange={handleChange} placeholder="Username" required className="w-full border rounded-lg px-4 py-2.5 outline-none focus:ring-2 focus:ring-black" />
          <input name="password" type="password" value={form.password} onChange={handleChange} placeholder="Password" required className="w-full border rounded-lg px-4 py-2.5 outline-none focus:ring-2 focus:ring-black" />
          {isRegister && (
            <>
              <input name="city" value={form.city} onChange={handleChange} placeholder="City (e.g. Hyderabad)" required className="w-full border rounded-lg px-4 py-2.5 outline-none focus:ring-2 focus:ring-black" />
              <input name="pan" value={form.pan} onChange={handleChange} placeholder="PAN (e.g. ABCDE1234F)" maxLength={10} required className="w-full border rounded-lg px-4 py-2.5 outline-none focus:ring-2 focus:ring-black uppercase" />
              <p className="text-xs text-gray-400">Only masked PAN (XXXXX1234F) is stored.</p>
            </>
          )}
          <button className="w-full bg-black text-white py-2.5 rounded-lg font-medium hover:bg-gray-800">{isRegister ? 'Register' : 'Login'}</button>
        </form>

        <button onClick={() => setIsRegister(!isRegister)} className="w-full text-sm text-gray-600 mt-4 hover:underline">
          {isRegister ? 'Already have account? Login' : "Don't have account? Register"}
        </button>
      </div>
    </div>
  )
}