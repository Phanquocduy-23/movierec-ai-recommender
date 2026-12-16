import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { createBackup, fetchAllRatings, prepareRestore, restoreBackup } from '../profileBackup'
import { api } from '../api'
import { useAuth } from '../auth'
import { ArchivalTag, BarChart, cleanTitle, ErrorBox, getRecentlyViewed, Icon, Loading } from '../components/ui'

export default function Profile() {
  const { user, setUser } = useAuth()
  const [form, setForm] = useState({ full_name: user.full_name || '', current_password: '', new_password: '' })
  const [ratings, setRatings] = useState(null)
  const [watchlist, setWatchlist] = useState([])
  const [msg, setMsg] = useState('')
  const [error, setError] = useState('')

  const [progress, setProgress] = useState('')
  const [report, setReport] = useState(null)
  const [loadError, setLoadError] = useState('')

  const sessionApi = () => {
    const token = localStorage.getItem('token')
    return async (...args) => {
      if (!token || token !== localStorage.getItem('token')) throw new Error('Phiên đăng nhập đã thay đổi')
      return api(...args)
    }
  }
  const checkAccount = async request => {
    const current = await request('/api/auth/me')
    if (current.id !== user.id) throw new Error('Tài khoản đã thay đổi. Vui lòng tải lại trang.')
  }
  const refresh = async request => {
    await checkAccount(request)
    const [scores, list] = await Promise.all([fetchAllRatings(request), request('/api/watchlist')])
    setRatings(scores)
    setWatchlist(list)
    setLoadError('')
    return [scores, list]
  }
  useEffect(() => {
    refresh(sessionApi()).catch(err => setLoadError(err.message))
  }, [user.id])

  const stats = useMemo(() => {
    const items = ratings?.items || []
    const total = ratings?.total || items.length
    const avg = items.length ? items.reduce((s, r) => s + r.score, 0) / items.length : 0
    const comments = items.filter(r => r.comment && r.comment.trim()).length

    let persona = 'Khán giả mới'
    if (items.length >= 3) {
      if (avg >= 4.1) persona = 'Khán giả hào phóng (Generous)'
      else if (avg >= 3.3) persona = 'Khán giả cân bằng (Balanced)'
      else persona = 'Khán giả khắt khe (Strict)'
    }

    const distMap = {}
    items.forEach(r => { distMap[r.score] = (distMap[r.score] || 0) + 1 })
    const scoreDist = [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5].map(s => ({
      score: `${s.toFixed(1)}`,
      count: distMap[s] || 0,
    }))

    const genreMap = {}
    items.forEach(r => {
      ;(r.movie?.genres || []).forEach(g => {
        genreMap[g.name] = (genreMap[g.name] || 0) + 1
      })
    })
    const topGenres = Object.entries(genreMap)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 8)
      .map(([genre, count]) => ({ genre, count }))

    const decMap = {}
    items.forEach(r => {
      const y = r.movie?.year
      if (y) {
        const dec = `${Math.floor(y / 10) * 10}s`
        decMap[dec] = (decMap[dec] || 0) + 1
      }
    })
    const topDecades = Object.entries(decMap)
      .sort((a, b) => a[0].localeCompare(b[0]))
      .map(([decade, count]) => ({ decade, count }))

    return { total, avg: avg.toFixed(2), comments, persona, scoreDist, topGenres, topDecades }
  }, [ratings])

  const exportCsv = () => {
    const items = ratings?.items || []
    if (!items.length) return
    const header = ['Movie ID', 'Ten Phim', 'Nam Phat Hanh', 'The Loai', 'Diem Cua Ban', 'Binh Luan', 'Ngay Cap Nhat']
    const esc = (v) => `"${String(v ?? '').replace(/"/g, '""')}"`
    const rows = items.map(r => [
      r.movie_id,
      cleanTitle(r.movie?.title || ''),
      r.movie?.year || '',
      (r.movie?.genres || []).map(g => g.name).join(' | '),
      r.score,
      r.comment || '',
      new Date(r.updated_at + 'Z').toLocaleString('vi-VN'),
    ].map(esc).join(','))
    const csvContent = '\uFEFF' + [header.join(','), ...rows].join('\n')
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' })
    const url = URL.createObjectURL(blob)
    Object.assign(document.createElement('a'), {
      href: url,
      download: `lich_su_danh_gia_${user.username}.csv`,
    }).click()
    URL.revokeObjectURL(url)
  }

  const exportJsonBackup = async () => {
    setReport(null); setError(''); setMsg(''); setProgress('Đang tải dữ liệu…')
    try {
      const [scores, list] = await refresh(sessionApi())
      const payload = createBackup(user.username, scores, list, getRecentlyViewed())
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json;charset=utf-8;' })
      const url = URL.createObjectURL(blob)
      Object.assign(document.createElement('a'), {
        href: url, download: `movierec_backup_${user.username}.json`,
      }).click()
      URL.revokeObjectURL(url)
    } catch (err) { setError(err.message) }
    finally { setProgress('') }
  }

  const importJsonBackup = async e => {
    const file = e.target.files?.[0]
    if (!file || progress) return
    e.target.value = ''
    setMsg(''); setError(''); setReport(null); setProgress('Đang kiểm tra tệp…')
    const request = sessionApi()
    try {
      const data = JSON.parse(await file.text())
      const plan = prepareRestore(data)
      const source = typeof data.username === 'string' ? ` của @${data.username}` : ''
      if (plan.jobs.length && !confirm(
        `Khôi phục ${plan.jobs.length} mục từ tệp${source} vào @${user.username}? ` +
        'Các mục trùng sẽ được cập nhật. Lịch sử xem trên thiết bị sẽ được thay thế nếu tệp có phim gần đây hợp lệ.'
      )) return
      await checkAccount(request)
      const result = await restoreBackup(plan, request,
        movies => localStorage.setItem('movierec_recently_viewed', JSON.stringify(movies)),
        (i, total) => setProgress(`Đã xử lý ${i}/${total} mục…`))
      setReport(result)
      await refresh(request).catch(err => setLoadError(`Chưa tải lại được thống kê. ${err.message}`))
    } catch (err) {
      setError(err instanceof SyntaxError ? 'Tệp JSON không hợp lệ.' : err.message)
    } finally { setProgress('') }
  }

  const submit = async (e) => {
    e.preventDefault(); setMsg(''); setError('')
    const body = { full_name: form.full_name }
    if (form.new_password) Object.assign(body, { current_password: form.current_password, new_password: form.new_password })
    try {
      setUser(await api('/api/auth/me', { method: 'PUT', body }))
      setMsg('Đã lưu thay đổi thông tin tài khoản')
      setForm({ ...form, current_password: '', new_password: '' })
    } catch (err) { setError(err.message) }
  }

  return (
    <div>
      <div className="section-head">
        <div>
          <h1>Hồ sơ & thống kê điện ảnh cá nhân</h1>
          <div className="row-actions" style={{ marginTop: 4 }}>
            <span className="muted small">Tài khoản: <b>@{user.username}</b> ({user.email})</span>
            <ArchivalTag dot>{user.role_name}</ArchivalTag>
            <ArchivalTag>{stats.persona}</ArchivalTag>
          </div>
        </div>
        <div className="row-actions">
          <button type="button" className="btn sm" onClick={exportCsv} disabled={!stats.total || !!progress || !!loadError}>
            <Icon name="download" size={14} /> Xuất lịch sử (CSV)
          </button>
          <Link to="/recommendations" className="btn ghost sm">Xem gợi ý AI</Link>
        </div>
      </div>

      <div className="stat-grid" style={{ marginBottom: 20 }}>
        <div className="stat card">
          <div className="stat-value">{stats.total}</div>
          <div className="muted small">Phim đã chấm điểm</div>
        </div>
        <div className="stat card">
          <div className="stat-value" style={{ color: 'var(--accent)' }}>{stats.avg}</div>
          <div className="muted small">Điểm trung bình bạn chấm</div>
        </div>
        <div className="stat card">
          <div className="stat-value">{watchlist.length}</div>
          <div className="muted small">Phim trong danh sách muốn xem</div>
        </div>
        <div className="stat card">
          <div className="stat-value">{stats.comments}</div>
          <div className="muted small">Bình luận đã đóng góp</div>
        </div>
      </div>

      {/* Pass 7: Vary the layout rhythm — main chart column wider than form column */}
      <div className="master-detail">
        <div>
          <div className="card" style={{ marginBottom: 16 }}>
            <h3>Phân bố điểm đánh giá cá nhân</h3>
            {loadError ? <ErrorBox error={loadError} /> : !ratings ? <Loading /> : (
              <BarChart data={stats.scoreDist} labelKey="score" valueKey="count" />
            )}
          </div>

          <div className="card" style={{ marginBottom: 16 }}>
            <h3>Thể loại được chấm nhiều nhất</h3>
            {stats.topGenres.length === 0 ? (
              <p className="muted small">Chấm điểm thêm vài bộ phim để xem thống kê thể loại yêu thích.</p>
            ) : (
              <BarChart data={stats.topGenres} labelKey="genre" valueKey="count" />
            )}
          </div>

          {stats.topDecades.length > 0 && (
            <div className="card">
              <h3>Phân bố theo thập niên phát hành</h3>
              <BarChart data={stats.topDecades} labelKey="decade" valueKey="count" />
            </div>
          )}
        </div>

        <form className="card" onSubmit={submit}>
          <h3>Cập nhật thông tin tài khoản</h3>
          <p className="muted small">
            Tên đăng nhập: <b>@{user.username}</b> · Ngày tham gia: {new Date(user.created_at + 'Z').toLocaleDateString('vi-VN')}
          </p>
          <label>
            Họ và tên hiển thị
            <input value={form.full_name} onChange={e => setForm({ ...form, full_name: e.target.value })} placeholder="Nhập họ tên" />
          </label>
          <h3 style={{ marginTop: 20 }}>Đổi mật khẩu</h3>
          <label>
            Mật khẩu hiện tại
            <input type="password" value={form.current_password} onChange={e => setForm({ ...form, current_password: e.target.value })} placeholder="Chỉ nhập khi muốn đổi mật khẩu" />
          </label>
          <label>
            Mật khẩu mới (tối thiểu 6 ký tự)
            <input type="password" minLength={6} value={form.new_password} onChange={e => setForm({ ...form, new_password: e.target.value })} placeholder="Nhập mật khẩu mới" />
          </label>
          {msg && <div className="alert ok">{msg}</div>}
          <ErrorBox error={error} />
          <button className="btn block" style={{ marginTop: 12 }}>Lưu thay đổi</button>

          <div style={{ marginTop: 24, paddingTop: 16, borderTop: '1px solid var(--border)' }}>
            <h3>Sao lưu & khôi phục dữ liệu cá nhân</h3>
            <p className="muted small">
              Sao lưu toàn bộ điểm chấm, bình luận, danh sách muốn xem kèm ghi chú và tối đa 12 phim vừa xem trên thiết bị ra tệp <code>.json</code> hoặc khôi phục lại.
            </p>
            <div className="row-actions">
              <button type="button" className="btn ghost sm" onClick={exportJsonBackup} disabled={!!progress}>
                <Icon name="download" size={14} /> Tải tệp sao lưu (.JSON)
              </button>
              <label className="btn ghost sm inline" style={{ cursor: 'pointer', margin: 0 }}>
                <Icon name="upload" size={14} /> Khôi phục từ tệp
                <input type="file" accept=".json,application/json" onChange={importJsonBackup} disabled={!!progress || (!ratings && !loadError)} style={{ display: 'none' }} />
              </label>
            </div>
            <div role="status" className="small">
              {progress}
              {report && (
                <>
                  <p>Đã khôi phục {report.saved.ratings} đánh giá, {report.saved.watchlist} phim muốn xem
                    và {report.saved.recent} phim gần đây. Lỗi {report.failed.length} mục. Bỏ qua {report.skipped.length} mục.</p>
                  {(report.failed.length > 0 || report.skipped.length > 0) && (
                    <details>
                      <summary>Chi tiết các mục chưa khôi phục</summary>
                      <ul style={{ maxHeight: 200, overflowY: 'auto' }}>
                        {[...report.failed, ...report.skipped].map((item, i) => <li key={i}>{item}</li>)}
                      </ul>
                    </details>
                  )}
                </>
              )}
            </div>
          </div>
        </form>
      </div>
    </div>
  )
}
