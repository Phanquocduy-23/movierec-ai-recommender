import { useEffect, useState } from 'react'
import { api } from './api'

// A result is only valid for its exact query, user and refresh generation.
export function useRequest(path, scope = '') {
  const [round, setRound] = useState(0)
  const [result, setResult] = useState({})
  const key = JSON.stringify([path, scope, round])
  useEffect(() => {
    if (!path) return
    const controller = new AbortController()
    const { signal } = controller
    const requests = JSON.parse(key)[0]
    const read = url => api(url, { signal })
    const job = Array.isArray(requests) ? Promise.all(requests.map(read)) : read(requests)
    job.then(data => {
      if (!signal.aborted) setResult({ key, data })
    }).catch(e => {
      if (!signal.aborted) setResult({ key, error: e.message })
    })
    return () => controller.abort()
  }, [key]) // path and scope are serialized in key
  const current = result.key === key ? result : {}
  return { data: current.data, error: current.error, retry: () => setRound(n => n + 1) }
}
