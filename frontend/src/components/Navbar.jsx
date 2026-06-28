import { LogOut, Zap } from 'lucide-react'
import { logout } from '../services/firebase'

export default function Navbar({ user, currentPage, setCurrentPage }) {
  const pages = ['chat', 'dashboard', 'calendar']

  return (
    <nav className="bg-white shadow-sm border-b px-6 py-3 flex items-center justify-between">
      <div className="flex items-center gap-2">
        <Zap className="text-yellow-500" size={24} />
        <span className="font-bold text-lg">Life Saver</span>
      </div>
      <div className="flex gap-1">
        {pages.map(page => (
          <button
            key={page}
            onClick={() => setCurrentPage(page)}
            className={`px-4 py-2 rounded-lg capitalize text-sm font-medium transition ${
              currentPage === page ? 'bg-blue-100 text-blue-700' : 'text-gray-600 hover:bg-gray-100'
            }`}
          >
            {page}
          </button>
        ))}
      </div>
      <div className="flex items-center gap-3">
        <span className="text-sm text-gray-600">{user?.displayName}</span>
        <button onClick={logout} className="text-gray-500 hover:text-red-500" aria-label="Sign out">
          <LogOut size={20} />
        </button>
      </div>
    </nav>
  )
}
