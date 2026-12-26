import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'

export function cleanTitle(title = '') {
  return title.replace(/^(.*),\s+(The|A|An)$/i, '$2 $1')
}

export function extractImdbId(movie) {
  return movie?.link?.imdb_id || movie?.poster_url?.match(/tt\d+/)?.[0] || null
}

// Bộ nhớ đệm metadata mở rộng từ Cinemeta (IMDb public CDN)
const metaCache = new Map()

export async function fetchCinemeta(imdbId) {
  if (!imdbId) return null
  if (metaCache.has(imdbId)) return metaCache.get(imdbId)
  const ctrl = new AbortController()
  const timer = setTimeout(() => ctrl.abort(), 4500)
  try {
    const res = await fetch(`https://v3-cinemeta.strem.io/meta/movie/${imdbId}.json`, { signal: ctrl.signal })
    if (!res.ok) return null
    const data = await res.json()
    const meta = data?.meta || null
    if (meta) metaCache.set(imdbId, meta)
    return meta
  } catch {
    return null
  } finally {
    clearTimeout(timer)
  }
}

// Lưu lịch sử phim vừa xem vào localStorage
const RECENT_KEY = 'movierec_recently_viewed'

export function rememberViewed(movie) {
  if (!movie?.id) return
  try {
    const cur = JSON.parse(localStorage.getItem(RECENT_KEY) || '[]')
    const slim = {
      id: movie.id,
      title: movie.title,
      year: movie.year,
      poster_url: movie.poster_url,
      rating_avg: movie.rating_avg,
      rating_count: movie.rating_count,
      genres: movie.genres || [],
    }
    const next = [slim, ...cur.filter(x => x.id !== movie.id)].slice(0, 12)
    localStorage.setItem(RECENT_KEY, JSON.stringify(next))
  } catch {
    // ignore storage errors
  }
}

export function getRecentlyViewed() {
  try {
    return JSON.parse(localStorage.getItem(RECENT_KEY) || '[]')
  } catch {
    return []
  }
}

export function clearRecentlyViewed() {
  try {
    localStorage.removeItem(RECENT_KEY)
  } catch {
    // ignore storage errors
  }
}

// Bộ Icon SVG nét mảnh đồng nhất (Pass 3: 16px, stroke 1.5, currentColor)
export function Icon({ name, size = 16 }) {
  const props = {
    width: size,
    height: size,
    viewBox: '0 0 24 24',
    fill: 'none',
    stroke: 'currentColor',
    strokeWidth: '1.5',
    strokeLinecap: 'round',
    strokeLinejoin: 'round',
    className: 'icon-svg',
    'aria-hidden': 'true',
  }
  switch (name) {
    case 'film':
      return (
        <svg {...props}>
          <rect x="2" y="4" width="20" height="16" rx="2" />
          <path d="M7 4v16M17 4v16M2 8h5M2 12h20M2 16h5M17 8h5M17 16h5" />
        </svg>
      )
    case 'search':
      return (
        <svg {...props}>
          <circle cx="11" cy="11" r="7" />
          <path d="m20 20-3.5-3.5" />
        </svg>
      )
    case 'sun':
      return (
        <svg {...props}>
          <circle cx="12" cy="12" r="4" />
          <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41" />
        </svg>
      )
    case 'moon':
      return (
        <svg {...props}>
          <path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z" />
        </svg>
      )
    case 'play':
      return (
        <svg {...props}>
          <polygon points="6 4 20 12 6 20 6 4" />
        </svg>
      )
    case 'sliders':
      return (
        <svg {...props}>
          <line x1="4" y1="21" x2="4" y2="14" />
          <line x1="4" y1="10" x2="4" y2="3" />
          <line x1="12" y1="21" x2="12" y2="12" />
          <line x1="12" y1="8" x2="12" y2="3" />
          <line x1="20" y1="21" x2="20" y2="16" />
          <line x1="20" y1="12" x2="20" y2="3" />
          <line x1="2" y1="14" x2="6" y2="14" />
          <line x1="10" y1="8" x2="14" y2="8" />
          <line x1="18" y1="16" x2="22" y2="16" />
        </svg>
      )
    case 'download':
      return (
        <svg {...props}>
          <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
          <polyline points="7 10 12 15 17 10" />
          <line x1="12" y1="15" x2="12" y2="3" />
        </svg>
      )
    case 'upload':
      return (
        <svg {...props}>
          <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
          <polyline points="17 8 12 3 7 8" />
          <line x1="12" y1="3" x2="12" y2="15" />
        </svg>
      )
    case 'trash':
      return (
        <svg {...props}>
          <path d="M3 6h18M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2" />
        </svg>
      )
    case 'eye':
      return (
        <svg {...props}>
          <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z" />
          <circle cx="12" cy="12" r="3" />
        </svg>
      )
    case 'check':
      return (
        <svg {...props}>
          <polyline points="20 6 9 17 4 12" />
        </svg>
      )
    case 'plus':
      return (
        <svg {...props}>
          <line x1="12" y1="5" x2="12" y2="19" />
          <line x1="5" y1="12" x2="19" y2="12" />
        </svg>
      )
    case 'share':
      return (
        <svg {...props}>
          <circle cx="18" cy="5" r="3" />
          <circle cx="6" cy="12" r="3" />
          <circle cx="18" cy="19" r="3" />
          <line x1="8.59" y1="13.51" x2="15.42" y2="17.49" />
          <line x1="15.41" y1="6.51" x2="8.59" y2="10.49" />
        </svg>
      )
    case 'arrowUp':
      return (
        <svg {...props}>
          <line x1="12" y1="19" x2="12" y2="5" />
          <polyline points="5 12 12 5 19 12" />
        </svg>
      )
    case 'close':
      return (
        <svg {...props}>
          <line x1="18" y1="6" x2="6" y2="18" />
          <line x1="6" y1="6" x2="18" y2="18" />
        </svg>
      )
    case 'shuffle':
      return (
        <svg {...props}>
          <polyline points="16 3 21 3 21 8" />
          <line x1="4" y1="20" x2="21" y2="3" />
          <polyline points="21 16 21 21 16 21" />
          <line x1="15" y1="15" x2="21" y2="21" />
          <line x1="4" y1="4" x2="9" y2="9" />
        </svg>
      )
    case 'user':
      return (
        <svg {...props}>
          <path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2" />
          <circle cx="12" cy="7" r="4" />
        </svg>
      )
    case 'bell':
      return (
        <svg {...props}>
          <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9" />
          <path d="M13.73 21a2 2 0 0 1-3.46 0" />
        </svg>
      )
    case 'compass':
      return (
        <svg {...props}>
          <circle cx="12" cy="12" r="10" />
          <polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76" />
        </svg>
      )
    case 'bookmark':
      return (
        <svg {...props}>
          <path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z" />
        </svg>
      )
    case 'home':
      return (
        <svg {...props}>
          <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" />
          <polyline points="9 22 9 12 15 12 15 22" />
        </svg>
      )
    default:
      return null
  }
}

// Signature Detail: Archival Monospace Tag
export function ArchivalTag({ children, dot = false }) {
  return (
    <span className="archival-tag">
      {dot && <span className="dot" />}
      {children}
    </span>
  )
}

export function Poster({ movie, size = 'md' }) {
  const [broken, setBroken] = useState(false)
  const imdbId = extractImdbId(movie)
  const fallbackImdb = imdbId ? `https://images.metahub.space/poster/medium/${imdbId}/img` : null
  const src = movie?.poster_url || fallbackImdb

  useEffect(() => {
    setBroken(false)
  }, [movie?.id, src])

  const displayTitle = cleanTitle(movie?.title || '')

  if (src && !broken) {
    return (
      <img
        className={`poster ${size}`}
        src={src}
        alt={displayTitle}
        onError={() => setBroken(true)}
        loading="lazy"
      />
    )
  }

  return (
    <div className={`poster ${size} placeholder`}>
      <div className="poster-fallback-inner">
        <div className="poster-fallback-icon"><Icon name="film" size={20} /></div>
        {size !== 'sm' && (
          <>
            <div className="poster-fallback-title">{displayTitle}</div>
            {movie?.year && <div className="poster-fallback-year">{movie.year}</div>}
          </>
        )}
      </div>
    </div>
  )
}

export function Stars({ value }) {
  if (value == null) return <span className="muted">Chưa có</span>
  return <span className="stars-static">{Number(value).toFixed(1)}</span>
}

export function StarInput({ value, onChange, disabled }) {
  const [hover, setHover] = useState(null)
  const shown = hover ?? value ?? 0
  return (
    <div className="star-input" onMouseLeave={() => setHover(null)}>
      {[1, 2, 3, 4, 5].map(i => (
        <span key={i} className="star-slot">
          {[i - 0.5, i].map(v => (
            <button key={v} type="button" disabled={disabled} title={`${v} điểm`} aria-label={`${v} điểm`} aria-pressed={value === v}
              className={`half ${v % 1 ? 'left' : 'right'} ${shown >= v ? 'on' : ''}`}
              onMouseEnter={() => setHover(v)} onClick={() => onChange(v)} />
          ))}
          <span className={`star-char ${shown >= i ? 'on' : shown >= i - 0.5 ? 'halfon' : ''}`}>★</span>
        </span>
      ))}
      <span className="star-value">{shown ? shown.toFixed(1) : '–'}</span>
    </div>
  )
}

export function MovieCard({ movie, extra, badge }) {
  const title = cleanTitle(movie.title)
  return (
    <Link to={`/movies/${movie.id}`} className="movie-card">
      <div className="poster-wrap">
        <Poster movie={movie} />
        <div className="poster-gradient" />
        {badge && <span className="badge-corner">{badge}</span>}
        {movie.rating_avg != null && (
          <span className="badge-rating">{Number(movie.rating_avg).toFixed(1)}</span>
        )}
        <div className="poster-hover">
          <span className="poster-hover-btn">Xem chi tiết</span>
        </div>
      </div>
      <div className="movie-card-body">
        <div className="movie-title" title={title}>{title}</div>
        <div className="movie-meta">
          <span>{movie.year || '—'}</span>
          <span className="muted">{movie.rating_count || 0} lượt</span>
        </div>
        <div className="genres-line">{(movie.genres || []).slice(0, 3).map(g => g.name).join(' · ')}</div>
        {extra}
      </div>
    </Link>
  )
}

export function trailerIds(meta) {
  const trailers = Array.isArray(meta?.trailers) ? meta.trailers : []
  const streams = Array.isArray(meta?.trailerStreams) ? meta.trailerStreams : []
  const ids = [...trailers.map(t => t?.source), ...streams.map(t => t?.ytId)]
  return [...new Set(ids.filter(id => typeof id === 'string' && /^[a-zA-Z0-9_-]{11}$/.test(id)))]
}

export function TrailerModal({ ytId, title, year, onClose }) {
  if (!ytId && !title) return null
  const searchQuery = encodeURIComponent(`${cleanTitle(title)} ${year || ''} official trailer`)
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal-box" onClick={e => e.stopPropagation()}>
        <div className="modal-head">
          <h3>Trailer: {cleanTitle(title)} {year ? `(${year})` : ''}</h3>
          <button className="btn ghost sm" onClick={onClose}><Icon name="close" /> Đóng</button>
        </div>
        {ytId ? (
          <div className="video-frame">
            <iframe
              src={`https://www.youtube.com/embed/${ytId}?autoplay=1&rel=0`}
              title={title}
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              allowFullScreen
            />
          </div>
        ) : (
          <div className="empty" style={{ margin: '16px 0' }}>
            <p>Phim này chưa có mã nhúng trailer trực tiếp trong kho metadata công khai.</p>
            <a
              className="btn"
              href={`https://www.youtube.com/results?search_query=${searchQuery}`}
              target="_blank"
              rel="noreferrer"
            >
              <Icon name="play" /> Mở tìm trailer trên YouTube
            </a>
          </div>
        )}
        <div className="modal-foot">
          <span className="muted small">Tìm kiếm và phát video qua YouTube</span>
          <a
            className="btn ghost sm"
            href={ytId ? `https://www.youtube.com/watch?v=${ytId}` : `https://www.youtube.com/results?search_query=${searchQuery}`}
            target="_blank"
            rel="noreferrer"
          >
            Mở trên YouTube
          </a>
        </div>
      </div>
    </div>
  )
}

export function Loading() { return <div className="center"><div className="spinner" /></div> }
export function ErrorBox({ error }) { return error ? <div className="alert error">{error}</div> : null }
export function Empty({ children }) { return <div className="empty">{children}</div> }

export function Pagination({ page, size, total, onChange }) {
  const pages = Math.max(1, Math.ceil(total / size))
  if (pages <= 1) return null
  return (
    <div className="pagination">
      <button className="btn ghost sm" disabled={page <= 1} onClick={() => onChange(page - 1)}>Trước</button>
      <span>Trang {page} / {pages} · {total.toLocaleString('vi-VN')} kết quả</span>
      <button className="btn ghost sm" disabled={page >= pages} onClick={() => onChange(page + 1)}>Sau</button>
    </div>
  )
}

// Pass 7 (Details): One accent per chart — the peak value gets the projector amber accent; others use a calm neutral step
export function BarChart({ data, labelKey, valueKey, format = v => v }) {
  const max = Math.max(1, ...data.map(d => d[valueKey]))
  return (
    <div className="barchart">
      {data.map(d => {
        const val = d[valueKey]
        const isPeak = val === max && max > 0
        return (
          <div key={d[labelKey]} className="bar-row">
            <span className="bar-label">{d[labelKey]}</span>
            <div className="bar-track">
              <div
                className="bar-fill"
                style={{
                  width: `${(val / max) * 100}%`,
                  background: isPeak ? 'var(--accent)' : 'var(--border-strong)',
                }}
              />
            </div>
            <span className="bar-value" style={isPeak ? { color: 'var(--text)', fontWeight: 500 } : undefined}>
              {format(val)}
            </span>
          </div>
        )
      })}
    </div>
  )
}

export const METHOD_LABEL = {
  svd: 'Biased SVD (Main)',
  item_knn: 'Item-based KNN',
  user_knn: 'User-based KNN',
  popular: 'Popularity WR',
  auto: 'Tự động',
  genre_popular: 'Theo độ phổ biến',
}
