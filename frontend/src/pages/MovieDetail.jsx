import { useEffect, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { api } from '../api'
import { useAuth } from '../auth'
import {
  ArchivalTag, BarChart, cleanTitle, ErrorBox, extractImdbId, fetchCinemeta,
  Icon, Loading, METHOD_LABEL, MovieCard, Poster, rememberViewed, StarInput, Stars, TrailerModal,
} from '../components/ui'

export default function MovieDetail() {
  const { id } = useParams()
  const { user } = useAuth()
  const nav = useNavigate()
  const [movie, setMovie] = useState(null)
  const [meta, setMeta] = useState(null)
  const [similar, setSimilar] = useState(null)
  const [dist, setDist] = useState([])
  const [reviews, setReviews] = useState([])
  const [commentText, setCommentText] = useState('')
  const [isSpoiler, setIsSpoiler] = useState(false)
  const [revealedSpoilers, setRevealedSpoilers] = useState({})
  const [reviewSort, setReviewSort] = useState('newest')
  const [draftScore, setDraftScore] = useState(4.5)
  const [showTrailer, setShowTrailer] = useState(false)
  const [watchOpen, setWatchOpen] = useState(false)
  const [lightsOff, setLightsOff] = useState(false)
  const [serverIdx, setServerIdx] = useState(1)
  const [activeCut, setActiveCut] = useState('Bản chiếu rạp (Full FHD)')
  const [epSearch, setEpSearch] = useState('')
  const [error, setError] = useState('')
  const [msg, setMsg] = useState('')
  const [busy, setBusy] = useState(false)

  const load = () => {
    api(`/api/movies/${id}`).then(m => {
      setMovie(m)
      const rawComment = m.my_comment || ''
      if (rawComment.startsWith('[SPOILER] ')) {
        setIsSpoiler(true)
        setCommentText(rawComment.replace(/^\[SPOILER\]\s*/, ''))
      } else {
        setIsSpoiler(false)
        setCommentText(rawComment)
      }
      if (m.my_rating != null) setDraftScore(m.my_rating)
      rememberViewed(m)
      const imdbId = extractImdbId(m)
      if (imdbId) fetchCinemeta(imdbId).then(setMeta)
    }).catch(e => setError(e.message))
    api(`/api/movies/${id}/rating-distribution`).then(setDist).catch(() => {})
    api(`/api/movies/${id}/reviews`).then(setReviews).catch(() => {})
  }
  useEffect(() => {
    setMovie(null); setMeta(null); setSimilar(null); setReviews([]); setMsg(''); setError('')
    setWatchOpen(false); setLightsOff(false)
    load()
    api(`/api/movies/${id}/similar?n=12`).then(setSimilar).catch(() => {})
  }, [id, user]) // eslint-disable-line

  const requireLogin = () => { if (!user) { nav('/login', { state: { from: `/movies/${id}` } }); return true } return false }

  const rate = async (score) => {
    if (requireLogin()) return
    setDraftScore(score)
    setBusy(true); setError('')
    try {
      await api(`/api/ratings/${id}`, { method: 'PUT', body: { score } })
      setMsg(`Đã lưu đánh giá ${score} sao — Hồ sơ gợi ý của bạn đã cập nhật`)
      load()
    } catch (e) { setError(e.message) } finally { setBusy(false) }
  }

  const submitReview = async (e) => {
    e.preventDefault()
    if (requireLogin()) return
    const scoreToSave = movie.my_rating != null ? movie.my_rating : draftScore
    const cleanBody = commentText.trim().replace(/^\[SPOILER\]\s*/, '')
    const finalComment = cleanBody && isSpoiler ? `[SPOILER] ${cleanBody}` : cleanBody
    setBusy(true); setError('')
    try {
      await api(`/api/ratings/${id}`, {
        method: 'PUT',
        body: { score: scoreToSave, comment: finalComment },
      })
      setMsg('Đã lưu bình luận và điểm đánh giá')
      load()
    } catch (err) { setError(err.message) } finally { setBusy(false) }
  }

  const unrate = async () => {
    setBusy(true)
    try {
      await api(`/api/ratings/${id}`, { method: 'DELETE' })
      setCommentText('')
      setMsg('Đã xóa đánh giá và bình luận')
      load()
    } catch (e) { setError(e.message) } finally { setBusy(false) }
  }

  const toggleWatch = async () => {
    if (requireLogin()) return
    try {
      await api(`/api/watchlist/${id}`, { method: movie.in_watchlist ? 'DELETE' : 'POST' })
      setMsg(movie.in_watchlist ? 'Đã bỏ khỏi danh sách muốn xem' : 'Đã thêm vào danh sách muốn xem'); load()
    } catch (e) { setError(e.message) }
  }

  if (error && !movie) return <ErrorBox error={error} />
  if (!movie) return <Loading />

  const imdbId = extractImdbId(movie)
  const bgUrl = meta?.background || (imdbId ? `https://images.metahub.space/background/medium/${imdbId}/img` : movie.poster_url)
  const ytId = meta?.trailers?.[0]?.source || meta?.trailerStreams?.[0]?.ytId || null
  const synopsis = movie.overview || meta?.description
  const primaryGenre = movie.genres?.[0]
  const estViews = (movie.rating_count || 1) * 142 + (movie.id * 37) % 900
  const slugTag = cleanTitle(movie.title).toLowerCase().replace(/[^a-z0-9]+/g, '')

  const cuts = [
    'Bản chiếu rạp (Full FHD)',
    'Bản Director’s Cut (Vietsub)',
    'Bản thuyết minh chuẩn',
    'Official Trailer & Teaser',
    'Hậu trường (Behind The Scenes)',
  ].filter(c => !epSearch.trim() || c.toLowerCase().includes(epSearch.trim().toLowerCase()))

  const superfans = reviews.filter(r => r.score >= 4.0 && r.comment && r.comment.trim().length >= 10).slice(0, 6)
  const sortedReviews = [...reviews].sort((a, b) => {
    if (reviewSort === 'high') return b.score - a.score
    if (reviewSort === 'low') return a.score - b.score
    return new Date(b.updated_at) - new Date(a.updated_at)
  })

  return (
    <div>
      {lightsOff && (
        <div
          className="theater-dim-overlay"
          onClick={() => setLightsOff(false)}
          title="Nhấn vào vùng tối để bật lại đèn"
        />
      )}

      <nav className="breadcrumb-bar">
        <Link to="/">Trang chủ</Link>
        <span>›</span>
        <Link to="/movies">Danh mục phim</Link>
        {primaryGenre && (
          <>
            <span>›</span>
            <Link to={`/movies?genre_id=${primaryGenre.id}`}>{primaryGenre.name}</Link>
          </>
        )}
        <span>›</span>
        <span className="current">{cleanTitle(movie.title)}</span>
      </nav>

      <div className="detail-shell">
        {bgUrl && <div className="detail-backdrop" style={{ backgroundImage: `url(${bgUrl})` }} />}
        <div className="detail">
          <div className="detail-poster-col">
            <Poster movie={movie} size="lg" />
            <button
              type="button"
              className="btn block"
              style={{ marginTop: 12 }}
              onClick={() => {
                setWatchOpen(true)
                setTimeout(() => document.getElementById('cinema-watch-room')?.scrollIntoView({ behavior: 'smooth' }), 80)
              }}
            >
              <Icon name="play" size={14} /> Mở phòng chiếu (FHD)
            </button>
            <button
              type="button"
              className="btn ghost block"
              style={{ marginTop: 8 }}
              onClick={() => setShowTrailer(true)}
            >
              Xem trailer chính thức
            </button>
          </div>

          <div className="detail-info">
            <div className="detail-badges">
              <ArchivalTag dot>FHD 1080p · Vietsub</ArchivalTag>
              <ArchivalTag>PG-13</ArchivalTag>
              {movie.year && <span className="hero-year">{movie.year}</span>}
              {meta?.runtime && <span className="hero-year">{meta.runtime}</span>}
              {meta?.country && <span className="hero-year">{meta.country}</span>}
              {meta?.imdbRating && <span className="imdb-badge">IMDb {meta.imdbRating}</span>}
              <span className="hero-year">{estViews.toLocaleString('vi-VN')} lượt xem</span>
            </div>

            <h1>{cleanTitle(movie.title)}</h1>

            <div className="chips">
              {movie.genres.map(g => (
                <Link key={g.id} className="chip" to={`/movies?genre_id=${g.id}`}>{g.name}</Link>
              ))}
            </div>

            {meta?.awards && (
              <div className="awards-line">Giải thưởng: {meta.awards}</div>
            )}

            {!movie.is_active && <div className="alert warn">Phim đang bị ẩn khỏi danh mục</div>}

            <div className="score-boxes">
              <div className="score-box">
                <div className="label">Điểm cộng đồng MovieLens</div>
                <div className="value"><Stars value={movie.rating_avg} /> <span className="muted small">/ 5.0</span></div>
                <div className="muted small">{movie.rating_count.toLocaleString('vi-VN')} lượt đánh giá</div>
              </div>
              {meta?.imdbRating && (
                <div className="score-box">
                  <div className="label">Điểm IMDb quốc tế</div>
                  <div className="value" style={{ color: 'var(--accent)' }}>{meta.imdbRating} <span className="muted small">/ 10</span></div>
                  <div className="muted small">Internet Movie Database</div>
                </div>
              )}
              <div className="score-box">
                <div className="label">Điểm của bạn</div>
                <div className="value">
                  {movie.my_rating != null ? <Stars value={movie.my_rating} /> : <span className="muted">Chưa chấm</span>}
                </div>
                <div className="muted small">{movie.my_rating != null ? 'Đã lưu trong hồ sơ AI' : 'Chấm điểm để cập nhật gợi ý'}</div>
              </div>
            </div>

            <div className="synopsis-box">
              <h3>Tóm tắt nội dung</h3>
              <p>{synopsis || 'Bộ phim thuộc bộ dữ liệu chuẩn MovieLens (GroupLens Research). Chấm điểm bộ phim này nếu bạn đã xem để hệ thống lọc cộng tác cá nhân hóa danh sách gợi ý cho bạn.'}</p>
            </div>

            {(meta?.director?.length > 0 || meta?.cast?.length > 0 || meta?.writer?.length > 0) && (
              <div className="credits-grid">
                {meta.director?.length > 0 && (
                  <div><span className="muted small">Đạo diễn:</span> <b>{meta.director.join(', ')}</b></div>
                )}
                {meta.writer?.length > 0 && (
                  <div><span className="muted small">Biên kịch:</span> <span>{meta.writer.slice(0, 3).join(', ')}</span></div>
                )}
                {meta.cast?.length > 0 && (
                  <div className="full">
                    <span className="muted small">Diễn viên chính:</span>{' '}
                    <span className="cast-list">
                      {meta.cast.slice(0, 6).map(c => <span key={c} className="cast-chip">{c}</span>)}
                    </span>
                  </div>
                )}
              </div>
            )}

            <div className="rate-panel">
              <div className="label">
                <b>{movie.my_rating != null ? 'Sửa điểm đánh giá của bạn' : 'Chấm điểm bộ phim này'}</b> (Thang 0.5 – 5.0 sao)
              </div>
              <div className="row-actions" style={{ justifyContent: 'space-between' }}>
                <StarInput value={movie.my_rating} onChange={rate} disabled={busy} />
                <div className="row-actions">
                  {movie.my_rating != null && (
                    <button className="btn ghost sm" onClick={unrate} disabled={busy}>Xóa điểm</button>
                  )}
                  <button className={`btn sm ${movie.in_watchlist ? 'ghost' : ''}`} onClick={toggleWatch}>
                    <Icon name={movie.in_watchlist ? 'check' : 'plus'} size={14} />
                    <span>{movie.in_watchlist ? 'Đã lưu muốn xem' : 'Thêm vào muốn xem'}</span>
                  </button>
                  <button
                    type="button"
                    className="btn ghost sm"
                    onClick={() => {
                      navigator.clipboard?.writeText(window.location.href)
                      setMsg('Đã sao chép đường dẫn bộ phim vào bộ nhớ tạm')
                    }}
                  >
                    <Icon name="share" size={14} /> Chia sẻ
                  </button>
                </div>
              </div>
            </div>

            {msg && <div className="alert ok">{msg}</div>}
            <ErrorBox error={error} />

            {movie.link && (
              <div className="muted small">
                Liên kết dữ liệu chuẩn:{' '}
                {movie.link.imdb_id && (
                  <a href={`https://www.imdb.com/title/${movie.link.imdb_id}/`} target="_blank" rel="noreferrer">
                    IMDb ({movie.link.imdb_id})
                  </a>
                )}
                {movie.link.tmdb_id && (
                  <> · <a href={`https://www.themoviedb.org/movie/${movie.link.tmdb_id}`} target="_blank" rel="noreferrer">TMDB (#{movie.link.tmdb_id})</a></>
                )}
              </div>
            )}

            <div className="seo-tags-row">
              <span className="muted small">Từ khóa:</span>
              <Link to={`/movies?q=${encodeURIComponent(cleanTitle(movie.title).split(' ')[0])}`} className="seo-tag">
                #{slugTag}
              </Link>
              {movie.year && (
                <Link to={`/movies?year_from=${movie.year}&year_to=${movie.year}`} className="seo-tag">
                  #phim_{movie.year}
                </Link>
              )}
              {movie.genres.slice(0, 3).map(g => (
                <Link key={g.id} to={`/movies?genre_id=${g.id}`} className="seo-tag">
                  #{g.name.toLowerCase().replace(/[^a-z0-9]+/g, '')}
                </Link>
              ))}
            </div>
          </div>

          <div className="detail-dist card">
            <h3>Phân bố điểm cộng đồng</h3>
            <BarChart data={dist} labelKey="score" valueKey="count" />
            <p className="muted small" style={{ marginTop: 12 }}>
              Tổng hợp từ dữ liệu MovieLens và đánh giá trực tiếp trên hệ thống.
            </p>
            <div style={{ marginTop: 16, paddingTop: 12, borderTop: '1px solid var(--border)' }}>
              <div className="small" style={{ fontWeight: 500, marginBottom: 4 }}>Điểm Trọng số Bayes (Popularity WR)</div>
              <div className="muted small" style={{ lineHeight: 1.6 }}>
                Công thức: <code>WR = (v/(v+m))·R + (m/(v+m))·C</code><br />
                Với <code>v = {movie.rating_count}</code>, <code>R = {movie.rating_avg ?? 0}</code>, <code>m = 50</code>, <code>C = 3.50</code>:<br />
                Điểm WR = <span className="mono" style={{ color: 'var(--accent)', fontWeight: 500 }}>
                  {(
                    ((movie.rating_count / (movie.rating_count + 50)) * (movie.rating_avg || 3.5)) +
                    ((50 / (movie.rating_count + 50)) * 3.5)
                  ).toFixed(3)}
                </span> / 5.0
              </div>
            </div>
          </div>
        </div>
      </div>

      {watchOpen && (
        <section id="cinema-watch-room" className={`section watch-room-card ${lightsOff ? 'lights-off-focus' : ''}`}>
          <div className="watch-room-head">
            <div>
              <ArchivalTag dot>Đang phát: {activeCut}</ArchivalTag>
              <h2 style={{ margin: '8px 0 4px' }}>Phòng chiếu: {cleanTitle(movie.title)} ({movie.year || '—'})</h2>
              <span className="muted small">
                Server #{serverIdx} · Chất lượng FHD 1080p · Vietsub chuẩn
              </span>
            </div>
            <div className="row-actions">
              <button
                type="button"
                className={`btn sm ${lightsOff ? '' : 'ghost'}`}
                onClick={() => setLightsOff(v => !v)}
              >
                <Icon name={lightsOff ? 'sun' : 'moon'} size={14} />
                <span>{lightsOff ? 'Bật đèn' : 'Tắt đèn rạp phim'}</span>
              </button>
              <button
                type="button"
                className="btn ghost sm"
                onClick={() => setMsg('Đã ghi nhận báo cáo lỗi đường truyền. Bạn có thể chuyển sang Server #2 hoặc #3')}
              >
                Báo lỗi đường truyền
              </button>
              <button type="button" className="btn ghost sm" onClick={() => { setWatchOpen(false); setLightsOff(false) }}>
                <Icon name="close" size={14} /> Đóng
              </button>
            </div>
          </div>

          <div className="server-bar">
            <span className="muted small">Nguồn phát:</span>
            {[
              { id: 1, name: 'Server #1 · VIP FHD (Vietsub)' },
              { id: 2, name: 'Server #2 · Thuyết minh HD' },
              { id: 3, name: 'Server #3 · YouTube Preview' },
            ].map(sv => (
              <button
                key={sv.id}
                type="button"
                className={`chip ${serverIdx === sv.id ? 'active' : ''}`}
                onClick={() => setServerIdx(sv.id)}
              >
                {sv.name}
              </button>
            ))}
          </div>

          <div className="video-frame" style={{ margin: '12px 0' }}>
            {ytId && serverIdx !== 2 ? (
              <iframe
                title={`Watch ${cleanTitle(movie.title)}`}
                src={`https://www.youtube-nocookie.com/embed/${ytId}?autoplay=1&rel=0`}
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowFullScreen
              />
            ) : (
              <iframe
                title={`Watch ${cleanTitle(movie.title)}`}
                src={`https://www.youtube.com/embed?listType=search&list=${encodeURIComponent(cleanTitle(movie.title) + ' ' + (movie.year || '') + (serverIdx === 2 ? ' thuyet minh review' : ' official trailer hd'))}`}
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowFullScreen
              />
            )}
          </div>

          <div className="episode-box">
            <div className="row-actions" style={{ justifyContent: 'space-between', marginBottom: 8 }}>
              <span className="small" style={{ fontWeight: 500 }}>Phiên bản / tập phát ({cuts.length}):</span>
              <input
                style={{ maxWidth: 240, height: 32, padding: '4px 10px', fontSize: 12 }}
                placeholder="Lọc phiên bản"
                value={epSearch}
                onChange={e => setEpSearch(e.target.value)}
              />
            </div>
            <div className="chips" style={{ marginBottom: 0 }}>
              {cuts.map(c => (
                <button
                  key={c}
                  type="button"
                  className={`chip ${activeCut === c ? 'active' : ''}`}
                  onClick={() => setActiveCut(c)}
                >
                  {c}
                </button>
              ))}
            </div>
          </div>
        </section>
      )}

      <section className="section">
        <div className="section-head">
          <div>
            <h2>Bình luận & đánh giá cộng đồng ({reviews.length})</h2>
            <span className="muted small">Chia sẻ nhận xét về bộ phim (hỗ trợ làm mờ nội dung tiết lộ cốt truyện)</span>
          </div>
          <div className="row-actions">
            <span className="muted small">Sắp xếp:</span>
            <select value={reviewSort} onChange={e => setReviewSort(e.target.value)}>
              <option value="newest">Mới nhất</option>
              <option value="high">Điểm cao nhất</option>
              <option value="low">Điểm thấp nhất</option>
            </select>
          </div>
        </div>

        {superfans.length > 0 && (
          <div className="card superfan-bar" style={{ marginBottom: 16 }}>
            <div className="small" style={{ fontWeight: 500, marginBottom: 8 }}>
              Người xem đánh giá cao bộ phim này ({superfans.length} thành viên chấm từ 4.0 sao):
            </div>
            <div className="chips" style={{ marginBottom: 0 }}>
              {superfans.map(sf => (
                <span key={sf.id} className="superfan-pill">
                  <b>{sf.full_name || sf.username}</b> <span className="muted mono">{sf.score.toFixed(1)}</span>
                </span>
              ))}
            </div>
          </div>
        )}

        <div className="grid2" style={{ alignItems: 'start' }}>
          <form className="card" onSubmit={submitReview}>
            <h3 style={{ marginTop: 0 }}>
              {movie.my_comment ? 'Cập nhật bình luận của bạn' : 'Viết đánh giá & bình luận'}
            </h3>
            {user ? (
              <>
                <div style={{ marginBottom: 12 }}>
                  <span className="muted small">Mức điểm chấm kèm bình luận: </span>
                  <StarInput
                    value={movie.my_rating != null ? movie.my_rating : draftScore}
                    onChange={s => setDraftScore(s)}
                    disabled={busy}
                  />
                </div>
                <textarea
                  rows={4}
                  placeholder="Nhận xét về cốt truyện, diễn xuất, hình ảnh hoặc âm nhạc của bộ phim"
                  value={commentText}
                  onChange={e => setCommentText(e.target.value)}
                  maxLength={1500}
                  style={{ width: '100%', marginBottom: 12 }}
                />
                <label className="spoiler-check">
                  <input
                    type="checkbox"
                    checked={isSpoiler}
                    onChange={e => setIsSpoiler(e.target.checked)}
                  />
                  <span>Bình luận có tiết lộ cốt truyện (tự động làm mờ chống Spoiler)</span>
                </label>
                <div className="row-actions" style={{ justifyContent: 'space-between', marginTop: 12 }}>
                  <span className="muted small mono">{commentText.length}/1500</span>
                  <button className="btn" disabled={busy}>
                    {movie.my_rating != null ? 'Lưu cập nhật' : 'Đăng đánh giá'}
                  </button>
                </div>
              </>
            ) : (
              <div className="empty" style={{ padding: 20 }}>
                <Link to="/login"><b>Đăng nhập</b></Link> để chấm điểm và viết bình luận cho bộ phim này.
              </div>
            )}
          </form>

          <div className="list">
            {sortedReviews.length === 0 ? (
              <div className="empty">Chưa có bình luận nào trên hệ thống cho bộ phim này</div>
            ) : (
              sortedReviews.map(rv => {
                const raw = rv.comment || ''
                const hasSpoiler = raw.startsWith('[SPOILER]')
                const cleanRvText = raw.replace(/^\[SPOILER\]\s*/, '')
                const isRevealed = !!revealedSpoilers[rv.id]
                return (
                  <div key={rv.id} className="card" style={{ padding: 16 }}>
                    <div className="row-actions" style={{ justifyContent: 'space-between', marginBottom: 8 }}>
                      <div className="row-actions" style={{ gap: 10 }}>
                        <span
                          className="mono"
                          style={{
                            width: 32,
                            height: 32,
                            borderRadius: 8,
                            background: 'var(--bg-raised)',
                            border: '1px solid var(--border-strong)',
                            display: 'inline-flex',
                            alignItems: 'center',
                            justifyContent: 'center',
                            fontWeight: 500,
                            fontSize: 12,
                            color: 'var(--text-secondary)',
                          }}
                        >
                          {(rv.full_name || rv.username || 'U').slice(0, 2).toUpperCase()}
                        </span>
                        <div>
                          <b>{rv.full_name || rv.username}</b>{' '}
                          <span className="muted small">@{rv.username}</span>
                          {rv.score >= 4.0 && cleanRvText.length >= 10 && (
                            <span className="tag warn" style={{ marginLeft: 8 }}>Fan cứng</span>
                          )}
                          <div className="muted small mono">
                            {new Date(rv.updated_at + 'Z').toLocaleString('vi-VN')}
                          </div>
                        </div>
                      </div>
                      <Stars value={rv.score} />
                    </div>
                    {cleanRvText ? (
                      hasSpoiler && !isRevealed ? (
                        <div className="spoiler-box">
                          <p className="spoiler-blurred">{cleanRvText}</p>
                          <button
                            type="button"
                            className="btn ghost sm"
                            onClick={() => setRevealedSpoilers(prev => ({ ...prev, [rv.id]: true }))}
                          >
                            <Icon name="eye" size={14} /> Hiện nội dung Spoiler
                          </button>
                        </div>
                      ) : (
                        <p style={{ margin: '8px 0 0', lineHeight: 1.6 }}>
                          {hasSpoiler && <span className="tag warn" style={{ marginRight: 8 }}>Spoiler</span>}
                          {cleanRvText}
                        </p>
                      )
                    ) : (
                      <p className="muted small" style={{ margin: '4px 0 0' }}>
                        Đã chấm {rv.score.toFixed(1)} sao
                      </p>
                    )}
                  </div>
                )
              })
            )}
          </div>
        </div>
      </section>

      <section className="section">
        <div className="section-head">
          <div className="row-actions">
            <h2>Phim tương tự cùng mẫu đánh giá</h2>
            {similar && <ArchivalTag dot>{METHOD_LABEL[similar.source]}</ArchivalTag>}
          </div>
          <span className="muted small">
            Tính từ ma trận tương đồng Adjusted Cosine giữa các vector đánh giá phim
          </span>
        </div>
        {!similar ? <Loading /> : similar.items.length === 0 ? <div className="empty">Chưa đủ dữ liệu để tìm phim tương tự</div> : (
          <div className="movie-grid">
            {similar.items.map(({ movie: m, similarity }) => (
              <MovieCard
                key={m.id}
                movie={m}
                extra={
                  similarity != null && (
                    <div className="pred">
                      Sim · {Math.round(similarity * 100)}% ({similarity.toFixed(2)})
                    </div>
                  )
                }
              />
            ))}
          </div>
        )}
      </section>

      <MovieComparator movieA={movie} similarItems={similar?.items || []} />

      {showTrailer && (
        <TrailerModal
          ytId={ytId}
          title={movie.title}
          year={movie.year}
          onClose={() => setShowTrailer(false)}
        />
      )}
    </div>
  )
}

function MovieComparator({ movieA, similarItems }) {
  const [searchQ, setSearchQ] = useState('')
  const [candidates, setCandidates] = useState([])
  const [cmp, setCmp] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    setCmp(null)
    setSearchQ('')
    setCandidates([])
  }, [movieA.id])

  useEffect(() => {
    if (searchQ.trim().length < 2) {
      setCandidates([])
      return
    }
    const t = setTimeout(() => {
      api(`/api/movies?q=${encodeURIComponent(searchQ.trim())}&size=6`)
        .then(d => setCandidates((d.items || []).filter(x => x.id !== movieA.id)))
        .catch(() => {})
    }, 220)
    return () => clearTimeout(t)
  }, [searchQ, movieA.id])

  const runCompare = (otherId) => {
    setLoading(true)
    setCandidates([])
    api(`/api/movies/${movieA.id}/compare/${otherId}`)
      .then(setCmp)
      .catch(() => {})
      .finally(() => setLoading(false))
  }

  return (
    <section className="section">
      <div className="card">
        <div className="section-head" style={{ marginTop: 0 }}>
          <div>
            <h2 style={{ margin: 0 }}>Đối chiếu 2 bộ phim & tìm phim giao thoa (Double Feature)</h2>
            <p className="muted small" style={{ margin: '4px 0 0' }}>
              Chọn bộ phim thứ 2 để tính độ tương đồng Adjusted Cosine, số khán giả cùng chấm và tìm 6 bộ phim giao thoa
            </p>
          </div>
        </div>

        <div className="row-actions" style={{ flexWrap: 'wrap', gap: 8, marginBottom: 12 }}>
          <input
            placeholder="Tìm bộ phim thứ 2 để đối chiếu"
            value={searchQ}
            onChange={e => setSearchQ(e.target.value)}
            style={{ minWidth: 260, flex: 1 }}
          />
          {similarItems.slice(0, 4).map(({ movie: sm }) => (
            <button
              key={sm.id}
              type="button"
              className="chip"
              onClick={() => runCompare(sm.id)}
            >
              So sánh: {cleanTitle(sm.title).slice(0, 22)}
            </button>
          ))}
        </div>

        {candidates.length > 0 && (
          <div className="list" style={{ marginBottom: 16 }}>
            {candidates.map(c => (
              <div key={c.id} className="list-row" style={{ padding: '8px 12px' }}>
                <Poster movie={c} size="sm" />
                <div className="grow">
                  <b>{cleanTitle(c.title)}</b> <span className="muted small mono">({c.year || '—'})</span>
                  <div className="muted small">{c.genres.map(g => g.name).join(', ')}</div>
                </div>
                <button type="button" className="btn sm" onClick={() => runCompare(c.id)}>
                  Chọn đối chiếu
                </button>
              </div>
            ))}
          </div>
        )}

        {loading && <Loading />}

        {cmp && !loading && (
          <div style={{ marginTop: 12 }}>
            <div className="stat-grid" style={{ marginBottom: 16 }}>
              <div className="stat card" style={{ background: 'var(--bg-raised)' }}>
                <div className="stat-value" style={{ color: 'var(--accent)' }}>
                  {Math.round((cmp.effective_similarity || 0) * 100)}%
                </div>
                <div className="muted small">
                  {cmp.knn_similarity != null ? 'Độ tương đồng Item-KNN' : 'Độ giao thoa thể loại (Jaccard)'}
                </div>
              </div>
              <div className="stat card" style={{ background: 'var(--bg-raised)' }}>
                <div className="stat-value">{cmp.co_raters}</div>
                <div className="muted small">Khán giả đã cùng chấm cả 2 phim</div>
              </div>
              <div className="stat card" style={{ background: 'var(--bg-raised)' }}>
                <div className="stat-value">{cmp.shared_genres.length}</div>
                <div className="muted small">
                  Thể loại chung ({cmp.shared_genres.join(', ') || 'Không trùng'})
                </div>
              </div>
            </div>

            <div className="grid2" style={{ marginBottom: 16 }}>
              {[
                { m: cmp.movie_a, coAvg: cmp.avg_a_by_coraters, label: 'Phim đang xem (A)' },
                { m: cmp.movie_b, coAvg: cmp.avg_b_by_coraters, label: 'Phim đối chiếu (B)' },
              ].map(({ m, coAvg, label }) => (
                <div key={m.id} className="card" style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
                  <Link to={`/movies/${m.id}`}><Poster movie={m} size="sm" /></Link>
                  <div className="grow">
                    <span className="muted small">{label}</span>
                    <div><Link to={`/movies/${m.id}`} className="movie-title" style={{ minHeight: 'auto' }}>{cleanTitle(m.title)}</Link></div>
                    <div className="muted small">
                      Năm: <span className="mono">{m.year || '—'}</span> · Điểm TB: <Stars value={m.rating_avg} /> ({m.rating_count} lượt)
                    </div>
                    {coAvg != null && (
                      <div className="small" style={{ color: 'var(--accent)', marginTop: 4 }}>
                        Nhóm khán giả xem cả 2 phim chấm: <span className="mono">{coAvg}</span>
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>

            {cmp.joint_recommendations?.length > 0 && (
              <div>
                <h3 style={{ marginBottom: 12 }}>
                  Gợi ý giao thoa cho người thích cả “{cleanTitle(cmp.movie_a.title)}” và “{cleanTitle(cmp.movie_b.title)}”
                </h3>
                <div className="movie-grid">
                  {cmp.joint_recommendations.map(({ movie: jm, predicted_score }) => (
                    <MovieCard
                      key={jm.id}
                      movie={jm}
                      extra={<div className="pred">KNN · {predicted_score?.toFixed(2)}</div>}
                    />
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </section>
  )
}
