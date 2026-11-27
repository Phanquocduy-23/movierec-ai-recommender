import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { api } from '../api'
import { ArchivalTag, cleanTitle, ErrorBox, Loading, MovieCard, Poster, Stars } from '../components/ui'

const TABS = [
  { id: 'bayesian', label: 'Top Trọng số Bayes' },
  { id: 'gems', label: 'Phim điểm cao ít người biết' },
  { id: 'blockbusters', label: 'Phim nhiều lượt đánh giá nhất' },
  { id: 'champions', label: 'Đứng đầu 20 thể loại' },
]

export default function Leaderboard() {
  const [tab, setTab] = useState('bayesian')
  const [mParam, setMParam] = useState(50)
  const [data, setData] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    setData(null); setError('')
    api(`/api/leaderboard?m=${mParam}&n=30`).then(setData).catch(e => setError(e.message))
  }, [mParam])

  return (
    <div>
      <div className="section-head">
        <div>
          <h1>Bảng xếp hạng điện ảnh & phân tích trọng số Bayes</h1>
          <p className="muted small" style={{ margin: '4px 0 0' }}>
            Xếp hạng theo công thức <code>WR = (v/(v+m))·R + (m/(v+m))·C</code> trên 100.836 đánh giá MovieLens
          </p>
        </div>
        <div className="row-actions">
          <span className="muted small">Tham số ngưỡng <code>m</code>:</span>
          <select value={mParam} onChange={e => setMParam(Number(e.target.value))}>
            <option value={10}>m = 10 (Ưu tiên điểm trung bình R)</option>
            <option value={25}>m = 25 (Cân bằng nhẹ)</option>
            <option value={50}>m = 50 (Mốc chuẩn thực nghiệm)</option>
            <option value={100}>m = 100 (Ưu tiên phim nhiều lượt chấm)</option>
            <option value={200}>m = 200 (Ngưỡng khắt khe)</option>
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
                <b>Giải thích công thức Baseline:</b> Với điểm trung bình toàn cục <code>C = {data.global_mean}</code> và ngưỡng <code>m = {data.m}</code>, những bộ phim có ít lượt chấm được điều chỉnh về gần <code>{data.global_mean}</code> để tránh trường hợp phim chỉ có 1 người chấm 5,0 đứng đầu bảng.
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
                <b>Phim nhiều lượt đánh giá nhất:</b> 12 bộ phim có tổng số lượt chấm điểm cao nhất trong tập dữ liệu MovieLens.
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
                <b>Đứng đầu 20 thể loại:</b> Bộ phim có điểm Trọng số Bayes (<code>WR</code> với <code>m = {data.m}</code>) cao nhất trong từng thể loại.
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
