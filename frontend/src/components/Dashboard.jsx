import { useState, useEffect } from 'react'
import { CheckCircle, Circle, Trash2, Clock, AlertTriangle } from 'lucide-react'
import { getTasks, updateTask, deleteTask } from '../services/api'

export default function Dashboard({ userId }) {
  const [tasks, setTasks] = useState([])
  const [loading, setLoading] = useState(true)

  const fetchTasks = async () => {
    try {
      const data = await getTasks(userId)
      setTasks(data)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { fetchTasks() }, [userId])

  const toggleTask = async (task) => {
    const newStatus = task.status === 'completed' ? 'pending' : 'completed'
    await updateTask(userId, task.id, { status: newStatus })
    fetchTasks()
  }

  const removeTask = async (taskId) => {
    await deleteTask(userId, taskId)
    fetchTasks()
  }

  const pending = tasks.filter(t => t.status !== 'completed')
  const completed = tasks.filter(t => t.status === 'completed')

  const getPriorityColor = (p) => {
    if (p === 'high') return 'text-red-500'
    if (p === 'medium') return 'text-yellow-500'
    return 'text-green-500'
  }

  if (loading) return <div className="flex items-center justify-center h-64"><span className="animate-pulse text-gray-500">Loading tasks...</span></div>

  return (
    <div className="max-w-3xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-6">Your Tasks</h1>

      {tasks.length === 0 && (
        <div className="text-center py-12 text-gray-500">
          <Clock size={48} className="mx-auto mb-4 opacity-50" />
          <p>No tasks yet! Go to Chat and tell the AI what you need to accomplish.</p>
        </div>
      )}

      {pending.length > 0 && (
        <div className="mb-8">
          <h2 className="text-sm font-semibold text-gray-500 uppercase mb-3">Pending ({pending.length})</h2>
          <div className="space-y-2">
            {pending.map(task => (
              <div key={task.id} className="flex items-center gap-3 bg-white p-4 rounded-xl border shadow-sm">
                <button onClick={() => toggleTask(task)} aria-label="Complete task"><Circle size={20} className="text-gray-400 hover:text-blue-500" /></button>
                <div className="flex-1">
                  <p className="font-medium">{task.title}</p>
                  <div className="flex gap-3 text-xs text-gray-500 mt-1">
                    {task.priority && <span className={getPriorityColor(task.priority)}>● {task.priority}</span>}
                    {task.duration_min && <span>{task.duration_min} min</span>}
                    {task.deadline && <span>Due: {new Date(task.deadline).toLocaleDateString()}</span>}
                  </div>
                </div>
                <button onClick={() => removeTask(task.id)} className="text-gray-400 hover:text-red-500" aria-label="Delete task"><Trash2 size={16} /></button>
              </div>
            ))}
          </div>
        </div>
      )}

      {completed.length > 0 && (
        <div>
          <h2 className="text-sm font-semibold text-gray-500 uppercase mb-3">Completed ({completed.length})</h2>
          <div className="space-y-2">
            {completed.map(task => (
              <div key={task.id} className="flex items-center gap-3 bg-gray-50 p-4 rounded-xl border opacity-60">
                <button onClick={() => toggleTask(task)} aria-label="Undo complete"><CheckCircle size={20} className="text-green-500" /></button>
                <p className="flex-1 line-through text-gray-500">{task.title}</p>
                <button onClick={() => removeTask(task.id)} className="text-gray-400 hover:text-red-500" aria-label="Delete task"><Trash2 size={16} /></button>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}
