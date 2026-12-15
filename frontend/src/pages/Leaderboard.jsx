import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { api } from '../api'
import { ArchivalTag, cleanTitle, ErrorBox, Loading, MovieCard, Poster, Stars } from '../components/ui'

const TABS = [
  { id: 'bayesian', label: 'Top Trọng số Bayes' },
  { id: 'gems', label: 'Phim điểm cao ít người biết' },
  { id: 'blockbusters', label: 'Phim nhiều lượt đánh giá nhất' },
  { id: 'champions', label: 'Đứng đầu từng thể loại' },
]

export default function Leaderboard() {
  const [tab, setTab] = useState('bayesian')
  const [mParam, setMParam] = useState(5)
  const [data, setData] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    setData(null); setError('')
    let active = true
    api(`/api/leaderboard?m=${mParam}&n=30`)
      .then(result => { if (active) setData(result) })
      .catch(e => { if (active) setError(e.message) })
    return () => { active = false }
  }, [mParam])

  return (
    <div>
      <div className="section-head">
        <div>
          <h1>Bảng xếp hạng điện ảnh & phân tích trọng số Bayes</h1>
          <p className="muted small" style={{ margin: '4px 0 0' }}>
            Điểm Bayes <code>WR = (v·R + m·C)/(v + m)</code> tính từ điểm MovieLens và điểm thành viên chấm trên website.
          </p>
        </div>
        <div className="row-actions">
          <span>Trọng số <code>m</code></span>
          <select value={mParam} onChange={e => setMParam(Number(e.target.value))}>
            <option value={5}>m = 5 (Bảng 5.2)</option>
            <option value={10}>m = 10</option>
            <option value={25}>m = 25</option>
            <option value={50}>m = 50</option>
            <option value={100}>m = 100 (Trước tối ưu)</option>
            <option value={200}>m = 200</option>
          </select>
        </div>
      </div>

      <div className="chips" style={{ marginBottom: 20 }}>
        {TABS.map(t => (
          <button
            key={t.id}
            type="button"
            className={`chip ${tab === t.id ? 'active' : ''}`}
            onClick={() => setTab(t.id)}
          >
            {t.label}
          </button>
        ))}
      </div>

      <ErrorBox error={error} />
      {!data ? <Loading /> : (
        <>
          {tab === 'bayesian' && (
            <div>
              <div className="alert info" style={{ marginBottom: 16 }}>
                Điểm trung bình chung <code>C = {data.global_mean}</code> tính trên <span className="mono">{data.rating_count.toLocaleString('vi-VN')}</span> lượt chấm của các phim đang hiển thị. Với <code>m = {data.m}</code>, phim càng ít lượt chấm thì điểm Bayes càng gần C. Bảng này chỉ xếp hạng phim có ít nhất 5 lượt chấm.
              </div>
              <div className="list">
                {data.bayesian_top.map(({ movie: mv, weighted_score }, idx) => (
                  <div key={mv.id} className="list-row">
                    <div
                      className="mono"
                      style={{
                        width: 36,
                        height: 36,
                        borderRadius: 8,
                        background: idx < 3 ? 'var(--accent)' : 'var(--bg-raised)',
                        color: idx < 3 ? 'var(--accent-ink)' : 'var(--text-secondary)',
                        border: '1px solid var(--border-strong)',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        fontWeight: 500,
                        fontSize: 13,
                      }}
                    >
                      #{idx + 1}
                    </div>
                    <Link to={`/movies/${mv.id}`}><Poster movie={mv} size="sm" /></Link>
                    <div className="grow">
                      <Link to={`/movies/${mv.id}`} className="movie-title" style={{ minHeight: 'auto' }}>{cleanTitle(mv.title)}</Link>
                      <div className="muted small">
                        Năm: <span className="mono">{mv.year || '—'}</span> · Thể loại: {mv.genres.map(g => g.name).join(', ')}
                      </div>
                      <div className="muted small">
                        Điểm TB gốc (R): <span className="mono">{mv.rating_avg}</span> · Số lượt chấm (v): <span className="mono">{mv.rating_count}</span>
                      </div>
                    </div>
                    <div style={{ textAlign: 'right', minWidth: 148 }}>
                      <div className="muted small">Trọng số Bayes (WR)</div>
                      <div className="mono" style={{ fontSize: 18, fontWeight: 500, color: 'var(--accent)' }}>
                        {weighted_score.toFixed(3)}
                      </div>
                    </div>
                    <Link to={`/movies/${mv.id}`} className="btn ghost sm">Chi tiết</Link>
                  </div>
                ))}
              </div>
            </div>
          )}

          {tab === 'gems' && (
            <div>
              <div className="alert info" style={{ marginBottom: 16 }}>
                <b>Phim điểm cao ít người biết (Hidden Gems):</b> Các bộ phim có số lượt chấm vừa phải (<code>12 ≤ v ≤ 60</code>) nhưng đạt điểm trung bình cộng đồng rất cao (<code>R ≥ 4.0</code>).
              </div>
              <div className="movie-grid">
                {data.hidden_gems.map((mv, i) => (
                  <MovieCard
                    key={mv.id}
                    movie={mv}
                    badge={`Gem #${i + 1}`}
                    extra={<div className="pred">R · {mv.rating_avg} ({mv.rating_count} lượt)</div>}
                  />
                ))}
              </div>
            </div>
          )}

          {tab === 'blockbusters' && (
            <div>
              <div className="alert info" style={{ marginBottom: 16 }}>
                Tối đa 12 phim có nhiều lượt chấm nhất từ MovieLens và thành viên trên website.
              </div>
              <div className="movie-grid">
                {data.most_rated.map((mv, i) => (
                  <MovieCard
                    key={mv.id}
                    movie={mv}
                    badge={`#${i + 1}`}
                    extra={<div className="pred">{mv.rating_count} lượt đánh giá</div>}
                  />
                ))}
              </div>
            </div>
          )}

          {tab === 'champions' && (
            <div>
              <div className="alert info" style={{ marginBottom: 16 }}>
                Mỗi thể loại hiển thị phim có điểm Bayes cao nhất trong số các phim có ít nhất 10 lượt chấm, với <code>m = {data.m}</code>.
              </div>
              <div className="list">
                {data.genre_champions.map(({ genre, movie: mv, weighted_score }) => (
                  <div key={genre.id} className="list-row">
                    <div style={{ minWidth: 132 }}>
                      <ArchivalTag dot>{genre.name}</ArchivalTag>
                    </div>
                    <Link to={`/movies/${mv.id}`}><Poster movie={mv} size="sm" /></Link>
                    <div className="grow">
                      <Link to={`/movies/${mv.id}`} className="movie-title" style={{ minHeight: 'auto' }}>{cleanTitle(mv.title)}</Link>
                      <div className="muted small">
                        Năm: <span className="mono">{mv.year || '—'}</span> · <Stars value={mv.rating_avg} /> ({mv.rating_count} lượt)
                      </div>
                    </div>
                    <div style={{ textAlign: 'right', minWidth: 140 }}>
                      <div className="muted small">Điểm WR ({genre.name})</div>
                      <div className="mono" style={{ fontSize: 16, fontWeight: 500, color: 'var(--accent)' }}>
                        {weighted_score.toFixed(3)}
                      </div>
                    </div>
                    <Link to={`/movies?genre_id=${genre.id}`} className="btn ghost sm">Xem thể loại</Link>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      )}
    </div>
  )
}
