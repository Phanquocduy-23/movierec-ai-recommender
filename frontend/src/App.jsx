import { useEffect, useRef, useState } from 'react'
import { Link, NavLink, Route, Routes, useLocation, useNavigate } from 'react-router-dom'
import { api } from './api'
import { useAuth } from './auth'
import { RequireAdmin, RequireAuth } from './components/Guards'
import { ArchivalTag, cleanTitle, Icon, METHOD_LABEL, Poster, Stars } from './components/ui'
import AdminData from './pages/admin/AdminData'
import AdminExperiments from './pages/admin/AdminExperiments'
import AdminGenres from './pages/admin/AdminGenres'
import AdminLayout from './pages/admin/AdminLayout'
import AdminModels from './pages/admin/AdminModels'
import AdminMovies from './pages/admin/AdminMovies'
import AdminUsers from './pages/admin/AdminUsers'
import Dashboard from './pages/admin/Dashboard'
import { Login, Register } from './pages/AuthPages'
import Home from './pages/Home'
import Leaderboard from './pages/Leaderboard'
import MovieDetail from './pages/MovieDetail'
import Movies from './pages/Movies'
import MyRatings from './pages/MyRatings'
import Profile from './pages/Profile'
import Recommendations from './pages/Recommendations'
import Watchlist from './pages/Watchlist'

function NotificationDropdown() {
  const { user, isAdmin } = useAuth()
  const nav = useNavigate()
  const [open, setOpen] = useState(false)
  const [readIds, setReadIds] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem('movierec_notif_read') || '[]')
    } catch {
      return []
    }
  })
  const [items, setItems] = useState([])
  const wrapRef = useRef(null)

  useEffect(() => {
    const baseNotifs = [
      {
        id: 'offline-report-20261128',
        tag: 'SVD · Chương 5',
        title: 'Biased SVD đạt RMSE 0,8721 trên tập kiểm tra',
        desc: 'Thực nghiệm MovieLens ngày 28/11/2026. RMSE kiểm định chéo 3 phần là 0,8585 ± 0,0027.',
        to: isAdmin ? '/admin/experiments' : '/recommendations',
        time: 'Hệ thống AI',
      },
      {
        id: 'feature-eng',
        tag: 'G2.3 · 9.742 phim',
        title: 'Đã đồng bộ ma trận đặc trưng 19 thể loại & Latent Embedding',
        desc: 'Các đặc trưng mô tả thể loại, năm phát hành và lịch sử chấm điểm trong MovieLens.',
        to: '/movies',
        time: 'Kho lưu trữ',
      },
    ]

    if (!user) {
      setItems([
        {
          id: 'guest-coldstart',
          tag: 'WR · Baseline',
          title: 'Đang phục vụ gợi ý theo nhánh Popularity Weighted Rating',
          desc: 'Đăng nhập và chấm điểm phim để nhận gợi ý theo sở thích khi mô hình hoạt động.',
          to: '/login',
          time: 'Điều phối 3 pha',
        },
        ...baseNotifs,
      ])
      return
    }

    api('/api/recommendations?method=auto&n=6')
      .then(rec => {
        const servedLabel = METHOD_LABEL[rec.served_method] || rec.served_method
        const topTitle = rec.items?.[0]?.movie?.title ? cleanTitle(rec.items[0].movie.title) : null
        const topScore = rec.items?.[0]?.predicted_score
        const dynamicList = [
          {
            id: `rec-stage-${user.id}-${rec.served_method}`,
            tag: `${rec.served_method.toUpperCase()} · ${rec.model_version || 'active'}`,
            title: `Nhánh gợi ý đang kích hoạt: ${servedLabel}`,
            desc: topTitle
              ? `Đề xuất hàng đầu cho @${user.username}: "${topTitle}" (điểm dự đoán ${Number(topScore || 0).toFixed(2)}).`
              : (rec.reason || 'Danh sách gợi ý cá nhân hóa đã sẵn sàng.'),
            to: '/recommendations',
            time: 'Vừa cập nhật',
          },
          ...baseNotifs,
        ]
        setItems(dynamicList)
      })
      .catch(() => setItems(baseNotifs))
  }, [user?.id, isAdmin])

  useEffect(() => {
    if (!open) return
    const onDown = (e) => {
      if (wrapRef.current && !wrapRef.current.contains(e.target)) setOpen(false)
    }
    const onKey = (e) => {
      if (e.key === 'Escape') setOpen(false)
    }
    document.addEventListener('mousedown', onDown)
    document.addEventListener('keydown', onKey)
    return () => {
      document.removeEventListener('mousedown', onDown)
      document.removeEventListener('keydown', onKey)
    }
  }, [open])

  const saveRead = (next) => {
    setReadIds(next)
    try {
      localStorage.setItem('movierec_notif_read', JSON.stringify(next))
    } catch {
      // ignore storage errors
    }
  }

  const unreadCount = items.filter(it => !readIds.includes(it.id)).length

  const markAllRead = () => {
    saveRead(Array.from(new Set([...readIds, ...items.map(i => i.id)])))
  }

  const handleSelect = (it) => {
    if (!readIds.includes(it.id)) {
      saveRead([...readIds, it.id])
    }
    setOpen(false)
    if (it.to) nav(it.to)
  }

  return (
    <div className="notif-wrap" ref={wrapRef}>
      <button
        type="button"
        className="btn ghost sm notif-btn"
        onClick={() => setOpen(v => !v)}
        aria-label="Thông báo hệ thống AI"
        title="Thông báo điều phối AI"
      >
        <Icon name="bell" size={15} />
        {unreadCount > 0 && <span className="notif-badge">{unreadCount}</span>}
      </button>

      {open && (
        <div className="notif-dropdown">
          <div className="notif-head">
            <div>
              <div className="notif-head-title">Trung tâm thông báo AI</div>
              <div className="muted small">Trạng thái mô hình & điều phối gợi ý</div>
            </div>
            {unreadCount > 0 && (
              <button type="button" className="btn ghost sm" onClick={markAllRead}>
                Đánh dấu đã đọc
              </button>
            )}
          </div>
          <div className="notif-list">
            {items.map(it => {
              const isUnread = !readIds.includes(it.id)
              return (
                <button
                  key={it.id}
                  type="button"
                  className={`notif-item ${isUnread ? 'unread' : ''}`}
                  onClick={() => handleSelect(it)}
                >
                  <div className="notif-item-top">
                    <ArchivalTag dot={isUnread}>{it.tag}</ArchivalTag>
                    <span className="muted small mono">{it.time}</span>
                  </div>
                  <div className="notif-item-title">{it.title}</div>
                  <div className="muted small">{it.desc}</div>
                </button>
              )
            })}
          </div>
        </div>
      )}
    </div>
  )
}

function MobileBottomNav() {
  const { user, isAdmin } = useAuth()
  return (
    <nav className="mobile-bottom-nav" aria-label="Điều hướng di động">
      <NavLink to="/" end className={({ isActive }) => `mobile-nav-item ${isActive ? 'active' : ''}`}>
        <Icon name="home" size={18} />
        <span>Trang chủ</span>
      </NavLink>
      <NavLink to="/movies" className={({ isActive }) => `mobile-nav-item ${isActive ? 'active' : ''}`}>
        <Icon name="compass" size={18} />
        <span>Khám phá</span>
      </NavLink>
      <NavLink to="/recommendations" className={({ isActive }) => `mobile-nav-item ${isActive ? 'active' : ''}`}>
        <Icon name="sparkle" size={18} />
        <span>Gợi ý AI</span>
      </NavLink>
      <NavLink to="/leaderboard" className={({ isActive }) => `mobile-nav-item ${isActive ? 'active' : ''}`}>
        <Icon name="trophy" size={18} />
        <span>Xếp hạng</span>
      </NavLink>
      {isAdmin ? (
        <NavLink to="/admin" className={({ isActive }) => `mobile-nav-item ${isActive ? 'active' : ''}`}>
          <Icon name="chart" size={18} />
          <span>Quản trị</span>
        </NavLink>
      ) : user ? (
        <NavLink to="/watchlist" className={({ isActive }) => `mobile-nav-item ${isActive ? 'active' : ''}`}>
          <Icon name="bookmark" size={18} />
          <span>Muốn xem</span>
        </NavLink>
      ) : (
        <NavLink to="/login" className={({ isActive }) => `mobile-nav-item ${isActive ? 'active' : ''}`}>
          <Icon name="user" size={18} />
          <span>Đăng nhập</span>
        </NavLink>
      )}
    </nav>
  )
}

function QuickSearch() {
  const [q, setQ] = useState('')
  const [results, setResults] = useState([])
  const [open, setOpen] = useState(false)
  const nav = useNavigate()
  const boxRef = useRef(null)
  const inputRef = useRef(null)

  useEffect(() => {
    const onClick = (e) => {
      if (boxRef.current && !boxRef.current.contains(e.target)) setOpen(false)
    }
    const onKeyDown = (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault()
        inputRef.current?.focus()
      }
    }
    document.addEventListener('mousedown', onClick)
    window.addEventListener('keydown', onKeyDown)
    return () => {
      document.removeEventListener('mousedown', onClick)
      window.removeEventListener('keydown', onKeyDown)
    }
  }, [])

  useEffect(() => {
    const term = q.trim()
    if (term.length < 2) {
      setResults([])
      return
    }
    const timer = setTimeout(() => {
      api(`/api/movies?q=${encodeURIComponent(term)}&size=6`)
        .then(d => { setResults(d.items || []); setOpen(true) })
        .catch(() => {})
    }, 220)
    return () => clearTimeout(timer)
  }, [q])

  const onSubmit = (e) => {
    e.preventDefault()
    if (!q.trim()) return
    setOpen(false)
    nav(`/movies?q=${encodeURIComponent(q.trim())}`)
  }

  return (
    <div className="nav-search" ref={boxRef}>
      <form onSubmit={onSubmit} className="nav-search-box">
        <span className="nav-search-icon"><Icon name="search" size={15} /></span>
        <input
          ref={inputRef}
          className="nav-search-input"
          placeholder="Tìm phim"
          value={q}
          onFocus={() => results.length > 0 && setOpen(true)}
          onChange={e => setQ(e.target.value)}
        />
        <kbd className="nav-search-kbd">Ctrl K</kbd>
      </form>
      {open && results.length > 0 && (
        <div className="search-dropdown">
          {results.map(m => (
            <Link
              key={m.id}
              to={`/movies/${m.id}`}
              className="search-item"
              onClick={() => { setOpen(false); setQ('') }}
            >
              <Poster movie={m} size="sm" />
              <div className="search-item-info">
                <div className="search-item-title">{cleanTitle(m.title)}</div>
                <div className="muted small">
                  <span className="mono">{m.year || '—'}</span> · <Stars value={m.rating_avg} /> · {m.genres.slice(0, 2).map(g => g.name).join(', ')}
                </div>
              </div>
            </Link>
          ))}
          <button
            type="button"
            className="search-more"
            onClick={onSubmit}
          >
            Xem tất cả kết quả cho “{q.trim()}”
          </button>
        </div>
      )}
    </div>
  )
}

function Navbar({ theme, onToggleTheme }) {
  const { user, logout, isAdmin } = useAuth()
  const nav = useNavigate()
  return (
    <header className="navbar">
      <div className="nav-left">
        <Link to="/" className="brand">
          <span className="brand-mark"><Icon name="film" size={18} /></span>
          MovieRec
        </Link>
        <nav>
          <NavLink to="/" end>Trang chủ</NavLink>
          <NavLink to="/movies">Khám phá</NavLink>
          <NavLink to="/leaderboard">Bảng xếp hạng</NavLink>
          <NavLink to="/recommendations">Gợi ý AI</NavLink>
          {user && <NavLink to="/my-ratings">Đã chấm</NavLink>}
          {user && <NavLink to="/watchlist">Muốn xem</NavLink>}
          {isAdmin && <NavLink to="/admin">Quản trị</NavLink>}
        </nav>
      </div>
      <QuickSearch />
      <div className="nav-right">
        <NotificationDropdown />
        <button
          type="button"
          className="btn ghost sm"
          onClick={onToggleTheme}
          title={theme === 'light' ? 'Chuyển sang giao diện tối' : 'Chuyển sang giao diện sáng'}
        >
          <Icon name={theme === 'light' ? 'moon' : 'sun'} size={15} />
          <span>{theme === 'light' ? 'Tối' : 'Sáng'}</span>
        </button>
        {user ? (
          <>
            <NavLink to="/profile" className="user-chip" aria-label="Hồ sơ của tôi">
              <Icon name="user" size={14} />
              <span>{user.username}</span>
              {isAdmin && <span className="role-pill">Admin</span>}
            </NavLink>
            <button className="btn ghost sm" onClick={() => logout().then(() => nav('/')).catch(() => window.alert('Chưa đăng xuất được. Vui lòng kiểm tra kết nối và thử lại.'))}>Đăng xuất</button>
          </>
        ) : (
          <>
            <NavLink to="/login" className="muted" style={{ fontSize: 13, padding: '0 8px' }}>Đăng nhập</NavLink>
            <Link to="/register" className="btn sm">Đăng ký</Link>
          </>
        )}
      </div>
    </header>
  )
}

export default function App() {
  const { ready } = useAuth()
  const location = useLocation()
  const [theme, setTheme] = useState(() => localStorage.getItem('movierec_theme') || 'dark')
  const [showTop, setShowTop] = useState(false)

  useEffect(() => {
    document.documentElement.dataset.theme = theme
    localStorage.setItem('movierec_theme', theme)
  }, [theme])

  useEffect(() => {
    const onScroll = () => setShowTop(window.scrollY > 380)
    window.addEventListener('scroll', onScroll)
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  if (!ready) return <div className="center-page"><div className="spinner" /></div>
  return (
    <>
      <Navbar theme={theme} onToggleTheme={() => setTheme(t => (t === 'dark' ? 'light' : 'dark'))} />
      <main className="container app-route-stage" key={location.pathname}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/movies" element={<Movies />} />
          <Route path="/leaderboard" element={<Leaderboard />} />
          <Route path="/movies/:id" element={<MovieDetail />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/recommendations" element={<Recommendations />} />
          <Route path="/my-ratings" element={<RequireAuth><MyRatings /></RequireAuth>} />
          <Route path="/watchlist" element={<RequireAuth><Watchlist /></RequireAuth>} />
          <Route path="/profile" element={<RequireAuth><Profile /></RequireAuth>} />
          <Route path="/admin" element={<RequireAdmin><AdminLayout /></RequireAdmin>}>
            <Route index element={<Dashboard />} />
            <Route path="movies" element={<AdminMovies />} />
            <Route path="genres" element={<AdminGenres />} />
            <Route path="users" element={<AdminUsers />} />
            <Route path="data" element={<AdminData />} />
            <Route path="models" element={<AdminModels />} />
            <Route path="experiments" element={<AdminExperiments />} />
          </Route>
          <Route path="*" element={<div className="empty">Không tìm thấy trang</div>} />
        </Routes>
      </main>
      <MobileBottomNav />
      <FloatingMovieAssistant />
      {showTop && (
        <button
          type="button"
          className="btn ghost sm"
          onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
          style={{ position: 'fixed', right: 24, bottom: 24, zIndex: 90 }}
        >
          <Icon name="arrowUp" size={14} /> Đầu trang
        </button>
      )}
      <footer className="footer-rich">
        <div className="footer-inner">
          <div>
            <div className="brand">
              <span className="brand-mark"><Icon name="film" size={16} /></span>
              MovieRec
            </div>
            <p className="muted small" style={{ maxWidth: 360, marginTop: 8 }}>
              Hệ thống gợi ý phim cá nhân hóa ứng dụng Lọc cộng tác dựa trên đánh giá người dùng (Item-based KNN & Phân rã ma trận SVD).
            </p>
          </div>
          <div>
            <h4>Khám phá</h4>
            <div className="footer-links">
              <Link to="/movies?sort=popular">Phim thịnh hành</Link>
              <Link to="/leaderboard">Bảng xếp hạng Bayes</Link>
              <Link to="/recommendations">Gợi ý cá nhân hóa AI</Link>
            </div>
          </div>
          <div>
            <h4>Công nghệ & Dữ liệu</h4>
            <div className="muted small" style={{ display: 'flex', flexDirection: 'column', gap: 4 }}>
              <div>ReactJS 18 · FastAPI · SQLAlchemy 2.0</div>
              <div>Item-based KNN (Adjusted Cosine) · SVD · Popularity</div>
              <div>MovieLens (GroupLens Research) · 9.742 phim</div>
            </div>
          </div>
          <div>
            <h4>Đồ án Cơ sở 2</h4>
            <div className="muted small" style={{ display: 'flex', flexDirection: 'column', gap: 4 }}>
              <div>Sinh viên: <b>Phan Quốc Duy</b></div>
              <div>MSSV: <code>235019</code> · Lớp: <code>DH23TIN05</code></div>
              <div>GVHD: Thầy Võ Văn Phúc</div>
            </div>
          </div>
        </div>
      </footer>
    </>
  )
}

function FloatingMovieAssistant() {
  const [open, setOpen] = useState(false)
  const [genres, setGenres] = useState([])
  const [genreId, setGenreId] = useState('')
  const [era, setEra] = useState('any')
  const [minVotes, setMinVotes] = useState(30)
  const [picks, setPicks] = useState([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (open && genres.length === 0) {
      api('/api/genres').then(setGenres).catch(() => {})
      findMovies('', 'any', 30)
    }
  }, [open]) // eslint-disable-line

  const findMovies = (gId = genreId, eraVal = era, votes = minVotes) => {
    setLoading(true)
    const params = new URLSearchParams({ sort: 'rating', min_ratings: String(votes), size: '24' })
    if (gId) params.set('genre_id', gId)
    if (eraVal === 'modern') params.set('year_from', '2010')
    if (eraVal === '2000s') { params.set('year_from', '2000'); params.set('year_to', '2009') }
    if (eraVal === '90s') { params.set('year_from', '1990'); params.set('year_to', '1999') }
    if (eraVal === 'classic') params.set('year_to', '1989')
    api(`/api/movies?${params.toString()}`)
      .then(d => {
        const list = [...(d.items || [])]
        for (let i = list.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1))
          ;[list[i], list[j]] = [list[j], list[i]]
        }
        setPicks(list.slice(0, 3))
      })
      .catch(() => {})
      .finally(() => setLoading(false))
  }

  return (
    <div className="floating-assistant-wrap">
      {open && (
        <div className="floating-assistant-panel card">
          <div className="row-actions" style={{ justifyContent: 'space-between', marginBottom: 12 }}>
            <div>
              <div style={{ fontWeight: 500 }}>Bộ lọc chọn phim nhanh</div>
              <div className="muted small">Lọc 3 phim điểm cao theo tiêu chí</div>
            </div>
            <button type="button" className="btn ghost sm" onClick={() => setOpen(false)}>
              <Icon name="close" size={14} />
            </button>
          </div>

          <div className="assistant-filters">
            <select
              value={genreId}
              onChange={e => { setGenreId(e.target.value); findMovies(e.target.value, era, minVotes) }}
            >
              <option value="">Tất cả thể loại</option>
              {genres.map(g => <option key={g.id} value={g.id}>{g.name}</option>)}
            </select>
            <select
              value={era}
              onChange={e => { setEra(e.target.value); findMovies(genreId, e.target.value, minVotes) }}
            >
              <option value="any">Mọi giai đoạn</option>
              <option value="modern">Hiện đại (2010 – nay)</option>
              <option value="2000s">Thập niên 2000s</option>
              <option value="90s">Thập niên 1990s</option>
              <option value="classic">Cổ điển (trước 1990)</option>
            </select>
            <select
              value={minVotes}
              onChange={e => { const v = Number(e.target.value); setMinVotes(v); findMovies(genreId, era, v) }}
            >
              <option value={10}>Từ 10 lượt đánh giá trở lên</option>
              <option value={30}>Từ 30 lượt đánh giá trở lên</option>
              <option value={80}>Từ 80 lượt đánh giá trở lên</option>
            </select>
          </div>

          <div className="assistant-results">
            {loading ? (
              <div className="muted small" style={{ padding: 16, textAlign: 'center' }}>Đang lọc danh mục...</div>
            ) : picks.length === 0 ? (
              <div className="muted small" style={{ padding: 16, textAlign: 'center' }}>Không có phim khớp tiêu chí</div>
            ) : (
              picks.map(m => (
                <Link
                  key={m.id}
                  to={`/movies/${m.id}`}
                  className="search-item"
                  style={{ borderRadius: 8 }}
                  onClick={() => setOpen(false)}
                >
                  <Poster movie={m} size="sm" />
                  <div className="search-item-info">
                    <div className="search-item-title">{cleanTitle(m.title)}</div>
                    <div className="muted small">
                      <span className="mono">{m.year || '—'}</span> · <Stars value={m.rating_avg} /> ({m.rating_count})
                    </div>
                  </div>
                </Link>
              ))
            )}
          </div>

          <div className="row-actions" style={{ justifyContent: 'space-between', marginTop: 12 }}>
            <button type="button" className="btn sm" onClick={() => findMovies(genreId, era, minVotes)}>
              <Icon name="shuffle" size={14} /> Đổi 3 phim khác
            </button>
            <Link to="/recommendations" className="btn ghost sm" onClick={() => setOpen(false)}>
              Gợi ý AI
            </Link>
          </div>
        </div>
      )}

      <button
        type="button"
        className="floating-assistant-btn"
        onClick={() => setOpen(v => !v)}
      >
        <Icon name="sliders" size={15} />
        <span>{open ? 'Đóng bộ lọc nhanh' : 'Chọn phim nhanh'}</span>
      </button>
    </div>
  )
}
