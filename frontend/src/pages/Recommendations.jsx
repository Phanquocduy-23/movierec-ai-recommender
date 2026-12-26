import { useRequest } from '../useRequest'
import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchAllRatings } from '../profileBackup'
import { api } from '../api'
import { useAuth } from '../auth'
import { ArchivalTag, cleanTitle, Empty, ErrorBox, Icon, Loading, METHOD_LABEL, MovieCard, Poster, Stars } from '../components/ui'

const OPTIONS = [
  { v: 'auto', label: 'Tự động điều phối', desc: 'Tự động chọn SVD hoặc Item-based KNN tùy trạng thái hồ sơ' },
  { v: 'svd', label: 'Phân rã ma trận SVD', desc: 'Biased SVD dùng SciPy để phân rã ma trận sau khi hiệu chỉnh độ lệch người dùng và phim' },
  { v: 'item_knn', label: 'Item-based KNN', desc: 'Lọc cộng tác theo độ tương đồng Adjusted Cosine giữa các phim' },
  { v: 'popular', label: 'Độ phổ biến (Baseline)', desc: 'Xếp hạng Trọng số Bayes kiểu IMDb (không cá nhân hóa)' },
]

const SOURCE_CODE = { svd: 'SVD', item_knn: 'KNN', popular: 'WR' }

export default function Recommendations() {
  const { user } = useAuth()
  const [method, setMethod] = useState('auto')
  const [limit, setLimit] = useState(20)
  const [genreFilter, setGenreFilter] = useState('')
  const [compareMode, setCompareMode] = useState(false)
  const { data, error: loadError, retry: loadRecs } = useRequest(
    `/api/recommendations?method=${method}&n=${limit}`, user?.id)
  const { data: results, error: compareError, retry: loadComparison } = useRequest(
    compareMode ? ['svd', 'item_knn', 'popular'].map(m => `/api/recommendations?method=${m}&n=10`) : null, user?.id)
  const compareData = useMemo(() => results && ({
    svd: results[0], knn: results[1], pop: results[2],
  }), [results])
  const [myRatings, setMyRatings] = useState(null)
  const [genres, setGenres] = useState([])
  const [pickGenreId, setPickGenreId] = useState('')
  const [quickMovies, setQuickMovies] = useState([])
  const [showQuickRate, setShowQuickRate] = useState(false)
  const [quickMsg, setQuickMsg] = useState('')
  const [error, setError] = useState('')

  const loadMyRatings = () => {
    if (!user) { setMyRatings(null); return }
    fetchAllRatings(api).then(r => {
      setMyRatings(r)
      if ((r.total || 0) < 5) setShowQuickRate(true)
    }).catch(() => {})
  }

  useEffect(() => {
    setGenreFilter('')
    setError('')
  }, [method, limit, user?.id])

  useEffect(() => {
    loadMyRatings()
    api('/api/genres').then(gs => {
      setGenres(gs)
      if (gs.length > 0 && !pickGenreId) setPickGenreId(String(gs[0].id))
    }).catch(() => {})
  }, [user]) // eslint-disable-line

  useEffect(() => {
    if (!user || !showQuickRate) return
    const q = pickGenreId ? `?genre_id=${pickGenreId}&sort=popular&size=12` : `?sort=popular&size=12`
    api(`/api/movies${q}`).then(res => setQuickMovies(res.items || [])).catch(() => {})
  }, [user, showQuickRate, pickGenreId])

  const ratedIds = useMemo(() => {
    return new Set((myRatings?.items || []).map(r => r.movie_id))
  }, [myRatings])

  const unratedQuickMovies = useMemo(() => {
    return quickMovies.filter(m => !ratedIds.has(m.id)).slice(0, 6)
  }, [quickMovies, ratedIds])

  const quickRateMovie = async (movie, score) => {
    try {
      await api(`/api/ratings/${movie.id}`, { method: 'PUT', body: { score } })
      setQuickMsg(`Đã chấm ${score} cho "${cleanTitle(movie.title)}" — Danh sách gợi ý đã cập nhật`)
      setError('')
      setGenreFilter('')
      loadMyRatings()
      loadRecs()
      if (compareMode) loadComparison()
    } catch (e) {
      setError(e.message)
    }
  }

  const taste = useMemo(() => {
    const items = myRatings?.items || []
    if (!items.length) return null
    const avg = items.reduce((s, r) => s + r.score, 0) / items.length
    const gCount = {}
    items.filter(r => r.score >= 3.5).forEach(r => {
      (r.movie?.genres || []).forEach(g => { gCount[g.name] = (gCount[g.name] || 0) + 1 })
    })
    const topGenres = Object.entries(gCount).sort((a, b) => b[1] - a[1]).slice(0, 5)
    return { total: myRatings.total, avg: avg.toFixed(2), topGenres }
  }, [myRatings])

  const compareStats = useMemo(() => {
    if (!compareData) return null
    const svdIds = new Set((compareData.svd.items.filter(it => it.source === 'svd')).map(i => i.movie.id))
    const knnIds = new Set((compareData.knn.items.filter(it => it.source === 'item_knn')).map(i => i.movie.id))
    const popIds = new Set((compareData.pop?.items || []).map(i => i.movie.id))
    const consensusIds = new Set([...svdIds].filter(x => knnIds.has(x)))
    const svdPopOverlap = [...svdIds].filter(x => popIds.has(x)).length
    const countGenres = (items) => {
      const s = new Set()
      ;(items || []).forEach(it => (it.movie.genres || []).forEach(g => s.add(g.name)))
      return s.size
    }
    return {
      svdCount: svdIds.size,
      knnCount: knnIds.size,
      consensusIds,
      consensusCount: consensusIds.size,
      svdPopOverlap,
      svdGenres: countGenres(compareData.svd?.items),
      knnGenres: countGenres(compareData.knn?.items),
      popGenres: countGenres(compareData.pop?.items),
    }
  }, [compareData])

  const availableGenres = useMemo(() => {
    const set = new Set()
    ;(data?.items || []).forEach(it => (it.movie.genres || []).forEach(g => set.add(g.name)))
    return Array.from(set).sort()
  }, [data])

  const activeGenre = availableGenres.includes(genreFilter) ? genreFilter : ''
  const filteredItems = useMemo(() => {
    if (!data?.items) return []
    if (!activeGenre) return data.items
    return data.items.filter(it => (it.movie.genres || []).some(g => g.name === activeGenre))
  }, [data, activeGenre])

  const exportRecsCsv = () => {
    if (!filteredItems.length) return
    const header = ['Hang', 'Movie ID', 'Ten Phim', 'Nam', 'The Loai', 'Thuat Toan Phuc Vu', 'Diem Du Doan AI', 'Ly Do Goi Y']
    const esc = v => `"${String(v ?? '').replace(/"/g, '""')}"`
    const rows = filteredItems.map((it, i) => [
      i + 1,
      it.movie.id,
      cleanTitle(it.movie.title),
      it.movie.year || '',
      (it.movie.genres || []).map(g => g.name).join(' | '),
      it.source,
      it.predicted_score?.toFixed(3) || '',
      it.explanation,
    ].map(esc).join(','))
    const csv = '\uFEFF' + [header.join(','), ...rows].join('\n')
    const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' })
    const url = URL.createObjectURL(blob)
    Object.assign(document.createElement('a'), {
      href: url,
      download: `goi_y_ai_${data?.served_method || 'movierec'}.csv`,
    }).click()
    URL.revokeObjectURL(url)
  }

  return (
    <div>
      <div className="section-head">
        <div>
          <h1>Gợi ý phim cá nhân hóa</h1>
          <p className="muted small" style={{ margin: '4px 0 0' }}>
            Đối sánh trực tiếp 3 phương pháp gợi ý: <b>SVD</b>, <b>Item-based KNN</b> và <b>Độ phổ biến (Baseline)</b>
          </p>
        </div>
        <div className="row-actions">
          <button
            type="button"
            className="btn ghost sm"
            onClick={exportRecsCsv}
            disabled={compareMode || !filteredItems.length}
          >
            <Icon name="download" size={14} /> Xuất gợi ý (CSV)
          </button>
          {user && (
            <>
              <button
                type="button"
                className={`btn sm ${compareMode ? '' : 'ghost'}`}
                onClick={() => setCompareMode(v => !v)}
              >
                <Icon name="sliders" size={14} />
                <span>{compareMode ? 'Đang bật: Đối sánh 3 mô hình' : 'Đối sánh 3 mô hình'}</span>
              </button>
              <button
                type="button"
                className={`btn sm ${showQuickRate ? '' : 'ghost'}`}
                onClick={() => setShowQuickRate(v => !v)}
              >
                {showQuickRate ? 'Ẩn chấm nhanh' : 'Chấm nhanh theo thể loại'}
              </button>
            </>
          )}
          {!compareMode && (
            <select value={limit} onChange={e => setLimit(Number(e.target.value))}>
              <option value={10}>Top 10 phim</option>
              <option value={20}>Top 20 phim</option>
              <option value={30}>Top 30 phim</option>
            </select>
          )}
        </div>
      </div>

      {user && taste && (
        <div className="card taste-card" style={{ marginBottom: 16 }}>
          <div>
            <div className="muted small">Hồ sơ sở thích của <b>@{user.username}</b></div>
            <div style={{ marginTop: 4 }}>
              Đã chấm: <span className="mono">{taste.total}</span> phim · Điểm trung bình: <span className="mono" style={{ color: 'var(--accent)', fontWeight: 500 }}>{taste.avg}</span>
            </div>
          </div>
          <div>
            <div className="muted small" style={{ marginBottom: 6 }}>Thể loại đánh giá cao (điểm ≥ 3.5):</div>
            <div className="chips" style={{ marginBottom: 0 }}>
              {taste.topGenres.map(([g, c]) => (
                <ArchivalTag key={g}>{g} · {c}</ArchivalTag>
              ))}
            </div>
          </div>
          <Link to="/my-ratings" className="btn ghost sm">Quản lý điểm đã chấm</Link>
        </div>
      )}

      {user && showQuickRate && (
        <div className="card" style={{ marginBottom: 20, borderColor: 'var(--border-strong)' }}>
          <div className="row-actions" style={{ justifyContent: 'space-between', marginBottom: 12 }}>
            <div>
              <h3 style={{ margin: 0 }}>Chấm điểm nhanh khởi tạo hồ sơ (Cold-Start Onboarding)</h3>
              <p className="muted small" style={{ margin: '4px 0 0' }}>
                Chọn thể loại và chấm nhanh các bộ phim bạn đã xem để mô hình Item-based KNN cập nhật danh sách gợi ý ngay lập tức
              </p>
            </div>
            <ArchivalTag dot>Đã chấm: {myRatings?.total || 0} phim</ArchivalTag>
          </div>

          <div className="chips" style={{ marginBottom: 12 }}>
            {genres.slice(0, 12).map(g => (
              <button
                key={g.id}
                type="button"
                className={`chip ${String(pickGenreId) === String(g.id) ? 'active' : ''}`}
                onClick={() => setPickGenreId(String(g.id))}
              >
                {g.name}
              </button>
            ))}
          </div>

          {quickMsg && <div className="alert ok" style={{ marginBottom: 12 }}>{quickMsg}</div>}

          <div className="movie-grid">
            {unratedQuickMovies.map(m => (
              <div key={m.id} className="movie-card" style={{ paddingBottom: 8 }}>
                <Link to={`/movies/${m.id}`} className="poster-wrap">
                  <Poster movie={m} />
                </Link>
                <div className="movie-card-body">
                  <Link to={`/movies/${m.id}`} className="movie-title">{cleanTitle(m.title)}</Link>
                  <div className="movie-meta">
                    <span>{m.year || '—'}</span>
                    <span>{m.rating_avg ?? '—'}</span>
                  </div>
                  <div className="row-actions" style={{ marginTop: 8, gap: 4 }}>
                    <button type="button" className="btn sm" onClick={() => quickRateMovie(m, 5.0)}>5.0</button>
                    <button type="button" className="btn ghost sm" onClick={() => quickRateMovie(m, 4.0)}>4.0</button>
                    <button type="button" className="btn ghost sm" onClick={() => quickRateMovie(m, 3.0)}>3.0</button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {compareMode ? (
        <div>
          {compareError ? <><ErrorBox error={compareError} /><button className="btn ghost" onClick={loadComparison}>Thử lại</button></> : !compareData ? <Loading /> : (
            <>
              <div className="card" style={{ marginBottom: 16 }}>
                <div className="row-actions" style={{ justifyContent: 'space-between', flexWrap: 'wrap', gap: 12 }}>
                  <div>
                    <h3 style={{ margin: 0 }}>Phân tích đối sánh trực tiếp 3 mô hình (Top-10)</h3>
                    <p className="muted small" style={{ margin: '4px 0 0' }}>
                      So sánh danh sách Top-10 phim được sinh ra cùng lúc cho tài khoản <b>@{user?.username}</b>
                    </p>
                  </div>
                  <div className="row-actions" style={{ gap: 8 }}>
                    {compareStats.svdCount && compareStats.knnCount ? (
                      <>
                        <ArchivalTag dot>Trùng giữa SVD và KNN: {compareStats.consensusCount} phim</ArchivalTag>
                        <ArchivalTag>SVD ngoài danh sách phổ biến: {compareStats.svdCount - compareStats.svdPopOverlap}/{compareStats.svdCount}</ArchivalTag>
                      </>
                    ) : <span className="muted small">Chưa đủ kết quả riêng của SVD và KNN để đối chiếu.</span>}
                  </div>
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 310px), 1fr))', gap: 16 }}>
                {[
                  {
                    key: 'svd',
                    title: '1. Phân rã ma trận SVD',
                    sub: `${compareStats.svdGenres} thể loại · Phục vụ: ${METHOD_LABEL[compareData.svd.served_method]}`,
                    res: compareData.svd,
                    isPrimary: true,
                  },
                  {
                    key: 'knn',
                    title: '2. Item-based KNN (Adjusted Cosine)',
                    sub: `${compareStats.knnGenres} thể loại · Phục vụ: ${METHOD_LABEL[compareData.knn.served_method]}`,
                    res: compareData.knn,
                    isPrimary: false,
                  },
                  {
                    key: 'pop',
                    title: '3. Độ phổ biến (Bayesian Baseline)',
                    sub: `${compareStats.popGenres} thể loại · Không cá nhân hóa`,
                    res: compareData.pop,
                    isPrimary: false,
                  },
                ].map(col => (
                  <div
                    key={col.key}
                    className="card"
                    style={{ borderTop: `2px solid ${col.isPrimary ? 'var(--accent)' : 'var(--border-strong)'}` }}
                  >
                    <h3 style={{ margin: '0 0 4px' }}>{col.title}</h3>
                    <div className="muted small" style={{ marginBottom: 12 }}>{col.sub}</div>
                    <div className="list">
                      {col.res.items.map((it, idx) => {
                        const isConsensus = col.key !== 'pop' && compareStats.consensusIds.has(it.movie.id)
                        return (
                          <div key={it.movie.id} className="list-row" style={{ padding: '8px 12px' }}>
                            <span className="mono muted" style={{ width: 24 }}>#{idx + 1}</span>
                            <Link to={`/movies/${it.movie.id}`}><Poster movie={it.movie} size="sm" /></Link>
                            <div className="grow">
                              <Link to={`/movies/${it.movie.id}`} className="movie-title" style={{ minHeight: 'auto' }}>
                                {cleanTitle(it.movie.title)}
                              </Link>
                              <div className="muted small">
                                <span className="mono">{it.movie.year || '—'}</span> · <Stars value={it.movie.rating_avg} />
                              </div>
                              <div className="row-actions" style={{ marginTop: 4, gap: 6 }}>
                                <ArchivalTag dot={col.isPrimary}>
                                  {SOURCE_CODE[it.source]} · {it.predicted_score?.toFixed(2)}
                                </ArchivalTag>
                                {isConsensus && <span className="tag ok">Đồng thuận</span>}
                              </div>
                              <div className="muted small" style={{ marginTop: 4 }}>{it.explanation}</div>
                            </div>
                          </div>
                        )
                      })}
                    </div>
                  </div>
                ))}
              </div>
            </>
          )}
        </div>
      ) : (
        <>
          {user && (
            <div className="method-cards">
              {OPTIONS.map(o => (
                <button
                  key={o.v}
                  type="button"
                  className={`method-card ${method === o.v ? 'active' : ''}`}
                  onClick={() => setMethod(o.v)}
                >
                  <div className="method-card-title">{o.label}</div>
                  <div className="muted small">{o.desc}</div>
                </button>
              ))}
            </div>
          )}

          <ErrorBox error={loadError || error} />
          {loadError ? <button className="btn ghost" onClick={loadRecs}>Thử lại</button> : !data ? <Loading /> : (
            <>
              <div className={`alert ${data.fallback ? 'warn' : 'info'}`}>
                <div className="row-actions" style={{ justifyContent: 'space-between' }}>
                  <div className="row-actions">
                    <ArchivalTag dot>{METHOD_LABEL[data.served_method]}</ArchivalTag>
                    {data.model_version && <code>{data.model_version}</code>}
                    {data.fallback && <span className="tag warn">Dự phòng</span>}
                  </div>
                  {availableGenres.length > 0 && (
                    <select value={activeGenre} onChange={e => setGenreFilter(e.target.value)}>
                      <option value="">Lọc thể loại trong danh sách ({data.items.length})</option>
                      {availableGenres.map(g => <option key={g} value={g}>{g}</option>)}
                    </select>
                  )}
                </div>
                <div style={{ marginTop: 8 }}>{data.reason}</div>
                {!user && (
                  <div style={{ marginTop: 8 }}>
                    <Link to="/login"><b>Đăng nhập</b></Link> và chấm điểm phim để nhận gợi ý cá nhân hóa theo hồ sơ của riêng bạn.
                  </div>
                )}
              </div>

              {filteredItems.length === 0 ? <Empty>Chưa có gợi ý phù hợp</Empty> : (
                <div className="movie-grid">
                  {filteredItems.map((it, idx) => (
                    <MovieCard
                      key={it.movie.id}
                      movie={it.movie}
                      badge={`#${idx + 1}`}
                      extra={
                        <>
                          <div className="pred">
                            {SOURCE_CODE[it.source] || 'AI'} · {it.predicted_score?.toFixed(2)}
                          </div>
                          <div className="because">{it.explanation}</div>
                        </>
                      }
                    />
                  ))}
                </div>
              )}
            </>
          )}
        </>
      )}
    </div>
  )
}
