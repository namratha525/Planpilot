import { useState, useEffect } from 'react'
import { auth, loginWithGoogle } from './services/firebase'
import { onAuthStateChanged } from 'firebase/auth'
import Navbar from './components/Navbar'
import Chat from './components/Chat'
import Dashboard from './components/Dashboard'
import CalendarView from './components/CalendarView'
import { Zap } from 'lucide-react'

export default function App() {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)
  const [currentPage, setCurrentPage] = useState('chat')

  useEffect(() => {
    return onAuthStateChanged(auth, (u) => {
      setUser(u)
      setLoading(false)
    })
  }, [])

  if (loading) return <div className="h-screen flex items-center justify-center"><span className="animate-pulse text-lg">Loading...</span></div>

  if (!user) {
    return (
      <div className="h-screen flex flex-col items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100">
        <Zap size={64} className="text-yellow-500 mb-4" />
        <h1 className="text-4xl font-bold mb-2">Last-Minute Life Saver</h1>
        <p className="text-gray-600 mb-8 text-center max-w-md">Your AI productivity agent that plans, prioritizes, and keeps you on track.</p>
        <button onClick={loginWithGoogle} className="bg-blue-600 text-white px-8 py-3 rounded-xl text-lg font-medium hover:bg-blue-700 shadow-lg">
          Sign in with Google
        </button>
      </div>
    )
  }

  return (
    <div className="h-screen flex flex-col">
      <Navbar user={user} currentPage={currentPage} setCurrentPage={setCurrentPage} />
      {currentPage === 'chat' && <Chat userId={user.uid} />}
      {currentPage === 'dashboard' && <Dashboard userId={user.uid} />}
      {currentPage === 'calendar' && <CalendarView userId={user.uid} />}
    </div>
  )
}
