import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { api } from '../../api'
import { BarChart, cleanTitle, ErrorBox, Loading, METHOD_LABEL } from '../../components/ui'

const LABELS = {
  users: 'Tài khoản web', movies: 'Phim', genres: 'Thể loại', web_ratings: 'Đánh giá từ web',
  dataset_ratings: 'Đánh giá MovieLens', watchlist_items: 'Mục muốn xem', recommendation_requests: 'Lượt lấy gợi ý',
  users_with_ratings: 'Người dùng đã chấm',
}

const number = value => value.toLocaleString('vi-VN')
const percent = value => value.toLocaleString('vi-VN', { maximumFractionDigits: 2 }) + '%'
const method = id => ({ auto: 'Tự động', svd: 'SVD', popular: 'Phổ biến', item_knn: 'Item KNN' }[id] || id)

function GenreRanking({ movies, minimum }) {
  const [choice, setChoice] = useState(null)
  const genres = new Map(movies.map(m => [m.genre_id, m.genre]))
  const selected = genres.has(choice) ? choice : movies[0]?.genre_id
  return (
    <section className="card insight">
      <div className="insight-head">
        <h3>Top 3 phim theo thể loại</h3>
        {genres.size > 0 && (
          <select aria-label="Thể loại phim xếp hạng" value={selected}
            onChange={e => setChoice(Number(e.target.value))}>
            {[...genres].map(([id, genre]) => <option key={id} value={id}>{genre}</option>)}
          </select>
        )}
      </div>
      <p>Điểm trung bình từ MovieLens và web · Tối thiểu {minimum} lượt chấm</p>
      {!movies.length && <p>Chưa có phim đủ lượt chấm.</p>}
      <ol className="genre-ranking">
        {movies.filter(m => m.genre_id === selected).map(m => (
          <li key={m.id}>
            <span className="rank mono">{String(m.rank).padStart(2, '0')}</span>
            <div>
              <Link to={`/movies/${m.id}`}>{cleanTitle(m.title)}</Link>
              <div className="muted small">{m.year && <>{m.year} · </>}{number(m.rating_count)} lượt chấm</div>
            </div>
            <span className="mono">{m.rating_avg.toLocaleString('vi-VN', { minimumFractionDigits: 3 })}</span>
          </li>
        ))}
      </ol>
    </section>
  )
}

function FallbackStats({ summary }) {
  const { count, fallback, fallback_rate_pct: rate, by_route: routes } = summary
  return (
    <section className="card insight">
      <div className="insight-head">
        <h3>Tỷ lệ dự phòng AI</h3>
        {rate !== null && <span className="stat-value">{percent(rate)}</span>}
      </div>
      {count === 0 ? <p>Chưa có dữ liệu. Hãy mở Gợi ý AI rồi làm mới trang.</p> : (
        <>
          <p>{number(fallback)} / {number(count)} lượt gợi ý đã dùng dự phòng · Toàn bộ nhật ký</p>
          <div className="table-scroll" tabIndex={0}><table className="table compact routes">
            <thead><tr><th>Yêu cầu → Phục vụ</th><th>Dự phòng / Lượt</th><th>Tỷ lệ</th></tr></thead>
            <tbody>
              {routes.map(r => (
                <tr key={r.requested_method + '/' + r.served_method}>
                  <td>{method(r.requested_method)} → {method(r.served_method)}</td>
                  <td className="mono">{number(r.fallback)} / {number(r.count)}</td>
                  <td className="mono">{percent(r.fallback_rate_pct)}</td>
                </tr>
              ))}
            </tbody>
          </table></div>
          <p>Mỗi yêu cầu tính một lượt. Tỷ lệ này không đo sai số dự đoán.</p>
        </>
      )}
    </section>
  )
}

export default function Dashboard() {
  const [s, setS] = useState(null)
  const [logs, setLogs] = useState([])
  const [reviews, setReviews] = useState([])
  const [msg, setMsg] = useState('')
  const [error, setError] = useState('')

  const loadAll = () => {
    api('/api/admin/stats').then(setS).catch(e => setError(e.message))
    api('/api/admin/recommendation-logs?limit=15').then(setLogs).catch(() => {})
    api('/api/admin/recent-reviews?limit=15').then(setReviews).catch(() => {})
  }

  useEffect(() => { loadAll() }, [])

  const downloadReport = async () => {
    const res = await api('/api/admin/report/movies.csv', { raw: true })
    const url = URL.createObjectURL(await res.blob())
    Object.assign(document.createElement('a'), { href: url, download: 'movies_report.csv' }).click()
    URL.revokeObjectURL(url)
  }

  const clearReviewComment = async (ratingId) => {
    if (!confirm('Xóa nội dung bình luận này (vẫn giữ điểm đánh giá)?')) return
    try {
      await api(`/api/admin/reviews/${ratingId}/comment`, { method: 'DELETE' })
      setMsg('Đã ẩn/xóa nội dung bình luận thành công.')
      loadAll()
    } catch (e) { setError(e.message) }
  }

  if (error) return <ErrorBox error={error} />
  if (!s) return <Loading />
  return (
    <div>
      <div className="section-head">
        <h1>Tổng quan Hệ thống & Giám sát AI</h1>
        <div className="row-actions">
          <button className="btn ghost sm" onClick={loadAll}>Làm mới</button>
          <button className="btn sm" onClick={downloadReport}>Xuất báo cáo phim (CSV)</button>
        </div>
      </div>

      {msg && <div className="alert ok">{msg}</div>}

      <div className="stat-grid">
        {Object.entries(s.counts).map(([k, v]) => (
          <div key={k} className="stat card">
            <div className="stat-value">{v.toLocaleString('vi-VN')}</div>
            <div className="muted">{LABELS[k] || k}</div>
          </div>
        ))}
      </div>

      <div className="card" style={{ marginBottom: 16 }}>
        <b>Mô hình AI đang hoạt động (Active Model):</b>{' '}
        {s.active_model ? (
          <>
            <code>{s.active_model.version}</code> · Huấn luyện trên{' '}
            <b>{s.active_model.n_ratings.toLocaleString('vi-VN')}</b> đánh giá ·{' '}
            <b>{s.active_model.n_users}</b> người dùng · <b>{s.active_model.n_items.toLocaleString('vi-VN')}</b> bộ phim
          </>
        ) : (
          <span className="muted">Chưa phát hành mô hình nào</span>
        )}
      </div>

      <div className="two-col" style={{ marginBottom: 16 }}>
        <GenreRanking movies={s.top_movies_by_genre} minimum={s.min_ratings} />
        <FallbackStats summary={s.fallback_summary} />
      </div>

      <div className="two-col" style={{ marginBottom: 16 }}>
        <div className="card">
          <h3>Phân bố điểm (MovieLens + Web)</h3>
          <BarChart data={s.rating_distribution} labelKey="score" valueKey="count" format={v => v.toLocaleString()} />
        </div>
        <div className="card">
          <h3>Số đánh giá theo thể loại</h3>
          <BarChart data={s.genres.slice(0, 12)} labelKey="genre" valueKey="ratings" format={v => v.toLocaleString()} />
        </div>
        <div className="card">
          <h3>Thống kê Nhánh Thuật toán đã phục vụ</h3>
          {s.recommendation_methods.length === 0 ? <p className="muted">Chưa có lượt gợi ý</p> : (
            <div className="table-scroll" tabIndex={0}><table className="table">
              <thead><tr><th>Phương pháp</th><th>Số lượt phục vụ</th><th>Lượt dự phòng (Fallback)</th></tr></thead>
              <tbody>
                {s.recommendation_methods.map(m => (
                  <tr key={m.method}>
                    <td><b>{METHOD_LABEL[m.method] || m.method}</b></td>
                    <td className="mono">{m.count}</td>
                    <td className="mono">{m.fallback}</td>
                  </tr>
                ))}
              </tbody>
            </table></div>
          )}
        </div>
        <div className="card">
          <h3>Top 10 phim điểm cao (≥ {s.min_ratings} lượt)</h3>
          <ol className="top-list">
            {s.top_movies.map(m => (
              <li key={m.id}>
                <Link to={`/movies/${m.id}`}>{cleanTitle(m.title)}</Link>{' '}
                <span className="muted mono">★ {m.rating_avg} ({m.rating_count})</span>
              </li>
            ))}
          </ol>
        </div>
      </div>

      <div className="two-col">
        <div className="card">
          <h3>Nhật ký Phục vụ Gợi ý Thời gian thực (Live AI Telemetry)</h3>
          {logs.length === 0 ? <p className="muted">Chưa có nhật ký gợi ý</p> : (
            <div className="table-scroll" tabIndex={0}><table className="table">
              <thead>
                <tr>
                  <th>Người dùng</th>
                  <th>Yêu cầu</th>
                  <th>Phục vụ</th>
                  <th>Thời gian</th>
                </tr>
              </thead>
              <tbody>
                {logs.map(lg => (
                  <tr key={lg.id}>
                    <td><b>{lg.username}</b></td>
                    <td><code>{lg.requested_method}</code></td>
                    <td>
                      <span className={`tag ${lg.fallback ? 'warn' : 'ok'}`}>
                        {lg.served_method}{lg.fallback ? ' (FB)' : ''}
                      </span>
                    </td>
                    <td className="muted small mono">
                      {new Date(lg.created_at + 'Z').toLocaleTimeString('vi-VN')}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table></div>
          )}
        </div>

        <div className="card">
          <h3>Kiểm duyệt Bình luận Cộng đồng Mới nhất ({reviews.length})</h3>
          {reviews.length === 0 ? <p className="muted">Chưa có bình luận văn bản nào</p> : (
            <div className="list">
              {reviews.slice(0, 8).map(rv => (
                <div key={rv.id} className="list-row" style={{ padding: '8px 10px' }}>
                  <div className="grow">
                    <div>
                      <b>@{rv.username}</b> · <Link to={`/movies/${rv.movie_id}`}>{cleanTitle(rv.movie_title)}</Link>{' '}
                      <span className="mono" style={{ color: 'var(--star)', fontWeight: 600 }}>★ {rv.score}</span>
                    </div>
                    <div className="small" style={{ color: 'var(--text-secondary)', marginTop: 2 }}>“{rv.comment}”</div>
                  </div>
                  <button className="btn ghost sm" onClick={() => clearReviewComment(rv.id)}>
                    Xóa BL
                  </button>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
