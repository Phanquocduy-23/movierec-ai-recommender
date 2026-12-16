// API giới hạn 200 mục mỗi trang. Không xuất bản sao dở dang nếu dữ liệu đã thay đổi.
export async function fetchAllRatings(api) {
  const items = []
  let total
  for (let page = 1; ; page++) {
    const data = await api(`/api/ratings/me?size=200&page=${page}`)
    total ??= data.total
    if (!Number.isSafeInteger(total) || total < 0 || data.total !== total || !Array.isArray(data.items) ||
        (data.items.length === 0 && items.length < total)) {
      throw new Error('Không tải đủ lịch sử đánh giá. Vui lòng thử lại.')
    }
    items.push(...data.items)
    if (items.length >= total) break
  }
  if (items.length !== total || new Set(items.map(r => r.movie_id)).size !== total) {
    throw new Error('Lịch sử đánh giá đã thay đổi trong khi tải. Vui lòng thử lại.')
  }
  return { items, total }
}

export function createBackup(username, ratings, watchlist, recent) {
  return {
    exported_at: new Date().toISOString(),
    username,
    ratings: ratings.items.map(({ movie_id, score, comment }) => ({ movie_id, score, comment })),
    watchlist: watchlist.map(({ movie_id, note }) => ({ movie_id, note })),
    watchlist_ids: watchlist.map(w => w.movie_id), // Tương thích với phiên bản cũ
    recently_viewed: recent,
  }
}

const validId = id => Number.isSafeInteger(id) && id > 0 && id <= 2147483647
const validText = (s, max) => s == null || (typeof s === 'string' && Array.from(s).length <= max)

export function prepareRestore(data) {
  const fields = ['ratings', 'watchlist', 'watchlist_ids', 'recently_viewed']
  if (!data || typeof data !== 'object' || !fields.some(k => k in data) ||
      fields.some(k => k in data && !Array.isArray(data[k]))) {
    throw new Error('Tệp không đúng định dạng sao lưu của MovieRec.')
  }
  const jobs = []
  const skipped = []
  function collect(rows, kind, label, validate, limit = Infinity) {
    const seen = new Set()
    rows.forEach((row, i) => {
      const id = kind === 'recent' ? row?.id : row?.movie_id
      const key = `${label} #${i + 1}`
      if (!validId(id) || !validate(row)) skipped.push(`${key} có dữ liệu không hợp lệ`)
      else if (seen.has(id)) skipped.push(`${key} trùng mã phim ${id}`)
      else if (seen.size >= limit) skipped.push(`${key} vượt giới hạn ${limit} phim gần đây`)
      else {
        seen.add(id)
        jobs.push({ kind, id, row, label })
      }
    })
  }
  collect(data.ratings || [], 'ratings', 'Đánh giá', r =>
    typeof r.score === 'number' && Number.isInteger(r.score * 2) && r.score >= 0.5 && r.score <= 5 && validText(r.comment, 1500))
  const watchlist = data.watchlist ?? (data.watchlist_ids || []).map(movie_id => ({ movie_id }))
  collect(watchlist, 'watchlist', 'Muốn xem', r => validText(r.note, 300))
  collect(data.recently_viewed || [], 'recent', 'Xem gần đây', () => true, 12)
  return { jobs, skipped }
}

export async function restoreBackup(plan, api, saveRecent, onProgress = () => {}) {
  const saved = { ratings: 0, watchlist: 0, recent: 0 }
  const failed = []
  const recent = []
  const { jobs, skipped } = plan
  for (const [index, { kind, id, row, label }] of jobs.entries()) {
    try {
      if (kind === 'recent') {
        // Dùng thông tin phim do máy chủ xác nhận, không tin URL hoặc tiêu đề trong tệp.
        const { title, year, poster_url, rating_avg, rating_count, genres } = await api(`/api/movies/${id}`)
        recent.push({ id, title, year, poster_url, rating_avg, rating_count, genres })
      } else {
        const rating = kind === 'ratings'
        const body = rating ? { score: row.score } : {}
        if (rating && 'comment' in row) body.comment = row.comment ?? ''
        if (!rating && 'note' in row) body.note = row.note ?? ''
        const result = await api(`/api/${kind}/${id}`, { method: rating ? 'PUT' : 'POST', body })
        if (result?.movie_id !== id) throw new Error('Thiếu xác nhận từ máy chủ')
        saved[kind]++
      }
    } catch (err) {
      failed.push(`${label} · phim ${id} — ${err.message}`)
    }
    onProgress(index + 1, jobs.length)
  }
  if (recent.length) {
    try {
      saveRecent(recent)
      saved.recent = recent.length
    } catch (err) {
      for (const m of recent) failed.push(`Xem gần đây · phim ${m.id} — ${err.message}`)
    }
  }
  return { saved, failed, skipped }
}
