import assert from 'node:assert/strict'
import test from 'node:test'
import { createBackup, fetchAllRatings, prepareRestore, restoreBackup } from '../src/profileBackup.js'

test('export and restore all pages, watchlist notes and comments', async () => {
  const rows = Array.from({ length: 401 }, (_, i) => ({ movie_id: i + 1, score: 4.5, comment: 'Hay' }))
  const pages = []
  const ratings = await fetchAllRatings(async path => {
    const page = Number(new URL(path, 'http://localhost').searchParams.get('page'))
    pages.push(page)
    return { total: rows.length, items: rows.slice(200 * (page - 1), 200 * page) }
  })
  assert.deepEqual(pages, [1, 2, 3])
  const watch = rows.slice(0, 101).map(r => ({ movie_id: r.movie_id, note: 'Cuối tuần' }))
  const data = createBackup('viewer', ratings, watch, [])
  const result = await restoreBackup(prepareRestore(data), async (path, { body, method }) => {
    if (method === 'PUT') assert.deepEqual(body, { score: 4.5, comment: 'Hay' })
    else assert.deepEqual(body, { note: 'Cuối tuần' })
    return { movie_id: Number(path.split('/').pop()) }
  })
  assert.deepEqual(result.saved, { ratings: 401, watchlist: 101, recent: 0 })
  assert.deepEqual(result.failed, [])
})

test('interrupted or inconsistent pages cannot produce a partial export', async () => {
  for (const next of [{ items: [], total: 2 }, { items: [{ movie_id: 1 }], total: 2 }, { items: [], total: 1 }]) {
    let page = 0
    await assert.rejects(fetchAllRatings(async () => ++page === 1 ? { items: [{ movie_id: 1 }], total: 2 } : next))
  }
  await assert.rejects(fetchAllRatings(async () => { throw new Error('offline') }), /offline/)
})

test('legacy IDs, invalid entries, duplicates, rejected writes and missing acknowledgements', async () => {
  const plan = prepareRestore({
    ratings: [{ movie_id: 1, score: 0.5 }, { movie_id: 1, score: 5 }, null, { movie_id: 2, score: 3.2 },
      { movie_id: 3, score: 5 }, { movie_id: 4, score: 1 }],
    watchlist_ids: [1, 3, 3, 'bad', 2],
  })
  const result = await restoreBackup(plan, async (path, { body }) => {
    if (path.startsWith('/api/watchlist')) assert.deepEqual(body, {})
    const movie_id = Number(path.split('/').pop())
    if (movie_id === 3) throw new Error('404')
    if (movie_id === 4) return null
    return { movie_id }
  })
  assert.deepEqual(result.saved, { ratings: 1, watchlist: 2, recent: 0 })
  assert.equal(result.failed.length, 3)
  assert.equal(result.skipped.length, 5)
})

test('reject unrelated or malformed files before any write', () => {
  for (const invalid of [null, 4, {}, [], { ratings: {} }, { ratings: [], watchlist_ids: 'invalid' }]) {
    assert.throws(() => prepareRestore(invalid))
  }
})

test('recent history only stores verified film details and counts storage failures', async () => {
  const plan = prepareRestore({ recently_viewed: Array.from({ length: 14 }, (_, i) => ({ id: i + 1, title: 'Fake' })) })
  const api = async () => ({ title: 'Real' })
  const ok = await restoreBackup(plan, api, movies => assert.ok(movies.every(m => m.title === 'Real')))
  assert.equal(ok.saved.recent, 12)
  assert.equal(ok.skipped.length, 2)
  const blocked = await restoreBackup(plan, api, () => { throw new Error('quota') })
  assert.equal(blocked.failed.length, 12)
  assert.equal(blocked.saved.recent, 0)
})
