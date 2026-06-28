import { useState, useEffect } from 'react'
import { Calendar, Clock } from 'lucide-react'
import { getTasks } from '../services/api'

export default function CalendarView({ userId }) {
  const [tasks, setTasks] = useState([])

  useEffect(() => {
    getTasks(userId).then(setTasks).catch(console.error)
  }, [userId])

  const today = new Date()
  const days = Array.from({ length: 7 }, (_, i) => {
    const d = new Date(today)
    d.setDate(today.getDate() + i)
    return d
  })

  const getTasksForDay = (date) => {
    return tasks.filter(t => {
      if (!t.deadline) return false
      const taskDate = new Date(t.deadline)
      return taskDate.toDateString() === date.toDateString()
    })
  }

  const getPriorityBg = (p) => {
    if (p === 'high') return 'bg-red-100 border-red-300'
    if (p === 'medium') return 'bg-yellow-100 border-yellow-300'
    return 'bg-green-100 border-green-300'
  }

  return (
    <div className="max-w-4xl mx-auto p-6">
      <div className="flex items-center gap-2 mb-6">
        <Calendar className="text-blue-600" />
        <h1 className="text-2xl font-bold">This Week</h1>
      </div>

      <div className="grid gap-4">
        {days.map(day => {
          const dayTasks = getTasksForDay(day)
          const isToday = day.toDateString() === today.toDateString()
          return (
            <div key={day.toISOString()} className={`rounded-xl border p-4 ${isToday ? 'bg-blue-50 border-blue-200' : 'bg-white'}`}>
              <div className="flex items-center gap-2 mb-2">
                <span className={`text-sm font-semibold ${isToday ? 'text-blue-700' : 'text-gray-700'}`}>
                  {day.toLocaleDateString('en-US', { weekday: 'long', month: 'short', day: 'numeric' })}
                </span>
                {isToday && <span className="text-xs bg-blue-600 text-white px-2 py-0.5 rounded-full">Today</span>}
              </div>
              {dayTasks.length === 0 ? (
                <p className="text-sm text-gray-400">No tasks scheduled</p>
              ) : (
                <div className="space-y-2">
                  {dayTasks.map(task => (
                    <div key={task.id} className={`flex items-center gap-2 px-3 py-2 rounded-lg border ${getPriorityBg(task.priority)}`}>
                      <Clock size={14} />
                      <span className="text-sm font-medium">{task.title}</span>
                      {task.duration_min && <span className="text-xs text-gray-600 ml-auto">{task.duration_min} min</span>}
                    </div>
                  ))}
                </div>
              )}
            </div>
          )
        })}
      </div>
    </div>
  )
}
