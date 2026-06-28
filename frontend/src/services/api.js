const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8080/api'

async function request(path, options = {}) {
  const res = await fetch(`${API_URL}${path}`, {
    headers: { 'Content-Type': 'application/json', ...options.headers },
    ...options,
  })
  if (!res.ok) throw new Error(await res.text())
  return res.json()
}

export const sendChat = (message, user_id) =>
  request('/chat', { method: 'POST', body: JSON.stringify({ message, user_id }) })

export const getTasks = (user_id) => request(`/tasks/${user_id}`)

export const createTask = (user_id, task) =>
  request(`/tasks/${user_id}`, { method: 'POST', body: JSON.stringify(task) })

export const updateTask = (user_id, task_id, updates) =>
  request(`/tasks/${user_id}/${task_id}`, { method: 'PUT', body: JSON.stringify(updates) })

export const deleteTask = (user_id, task_id) =>
  request(`/tasks/${user_id}/${task_id}`, { method: 'DELETE' })
