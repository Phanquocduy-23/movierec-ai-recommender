import { useEffect, useState } from 'react'
import { api, assetUrl } from '../../api'
import { ErrorBox, Loading, METHOD_LABEL } from '../../components/ui'

const reportRun = '20261128-225013'
const percent = new Intl.NumberFormat('vi-VN', {
  style: 'percent', minimumFractionDigits: 2, maximumFractionDigits: 2,
})
const metric = new Intl.NumberFormat('vi-VN', {
  minimumFractionDigits: 4, maximumFractionDigits: 4,
})

export default function AdminExperiments() {
  const [runs, setRuns] = useState(null)
  const [selected, setSelected] = useState(0)
  const [error, setError] = useState('')

  useEffect(() => {
    api('/api/admin/experiments').then(setRuns).catch(e => setError(e.message))
  }, [])

  if (error) return <ErrorBox error={error} />
  if (!runs) return <Loading />

  const current = runs[selected]

  return (
    <div>
      <h1>Kết quả thực nghiệm & Đánh giá mô hình</h1>
      <p className="muted">
        Dữ liệu của từng người được chia theo thời gian (70% huấn luyện, 15% xác thực, 15% kiểm tra). Để đối chiếu Bảng 5.1–5.3, chọn lần chạy <code>{reportRun}</code>. Chế độ nhanh chỉ thử cấu hình đầu của mỗi phương pháp.
      </p>

      {runs.length === 0 ? (
        <div className="card">
          <h3>Chưa có kết quả thực nghiệm trong <code>artifacts/experiments</code></h3>
          <p className="muted">
            Hãy chạy bộ script thực nghiệm độc lập từ thư mục gốc của dự án để sinh bảng chỉ số và biểu đồ:
          </p>
          <pre className="code-block">
{`python ml/download_data.py
python ml/prepare_data.py
python ml/train_evaluate.py`}
          </pre>
        </div>
      ) : (
        <>
          <div className="filters">
            <label style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
              <span>Chọn lần chạy (run_id):</span>
              <select value={selected} onChange={e => setSelected(Number(e.target.value))}>
                {runs.map((r, i) => (
                  <option key={r.run_id} value={i}>
                    {r.run_id} {r.run_id === reportRun ? '(Chương 5)' : r.quick ? '(chạy thử nhanh)' : '(lưới đầy đủ)'} · {r.duration_seconds}s
                  </option>
                ))}
              </select>
            </label>
          </div>

          {current && (
            <>
              <div className="card">
                <div className="two-col">
                  <div>
                    <b>Mã thực nghiệm:</b> <code>{current.run_id}</code><br />
                    <b>Giao thức chia tập:</b> <code>{current.split || 'per_user_temporal_70_15_15_v1'}</code><br />
                    <b>Thời gian chạy:</b> {current.duration_seconds} giây
                  </div>
                  <div className="small muted">
                    <b>Môi trường thư viện:</b><br />
                    {current.libraries && Object.entries(current.libraries).map(([k, v]) => (
                      <span key={k} style={{ marginRight: 12 }}>{k}: <code>{v || 'N/A'}</code></span>
                    ))}
                  </div>
                </div>
              </div>

              <div className="section">
                <h2>Kết quả trên tập kiểm tra</h2>
                <div className="experiment-table"><table className="table">
                  <thead>
                    <tr>
                      <th>Phương pháp</th>
                      <th>Tham số chọn từ Validation</th>
                      <th>RMSE ↓</th>
                      <th>MAE ↓</th>
                      <th>Precision@10 ↑</th>
                      <th>Recall@10 ↑</th>
                      <th>Độ phủ ↑</th>
                      <th>Số cặp / Người đủ ĐK</th>
                    </tr>
                  </thead>
                  <tbody>
                    {current.results.map(r => (
                      <tr key={r.method}>
                        <td><b>{METHOD_LABEL[r.method] || r.method}</b></td>
                        <td><code className="small">{r.params}</code></td>
                        <td className="mono"><b>{metric.format(r.rmse)}</b></td>
                        <td className="mono">{metric.format(r.mae)}</td>
                        <td className="mono"><b>{percent.format(r['precision@10'])}</b></td>
                        <td className="mono"><b>{percent.format(r['recall@10'])}</b></td>
                        <td className="mono">{r.coverage == null ? '—' : percent.format(r.coverage)}</td>
                        <td className="small">
                          {r.n_pairs_eligible?.toLocaleString('vi-VN')} cặp · {r.n_users_ranked} người
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table></div>
                <p className="muted small">
                  Precision@10 và Recall@10 chỉ tính cho người có ít nhất một phim được chấm từ 4,0 sao trong tập kiểm tra. RMSE và MAE chỉ tính khi cả người dùng và phim đều đã xuất hiện trong dữ liệu huấn luyện.
                </p>
              </div>

              {current.before_after_optimization?.length > 0 && (
                <div className="section">
                  <h2>So sánh trước và sau tối ưu siêu tham số</h2>
                  <div className="experiment-table"><table className="table">
                    <thead>
                      <tr>
                        <th>Phương pháp</th>
                        <th>Cấu hình Trước tối ưu</th>
                        <th>Cấu hình Sau tối ưu (GridSearch)</th>
                        <th>RMSE Trước</th>
                        <th>RMSE Sau ↓</th>
                        <th>Cải thiện</th>
                        <th>Độ lệch Overfit Trước</th>
                        <th>Độ lệch Overfit Sau ↓</th>
                      </tr>
                    </thead>
                    <tbody>
                      {current.before_after_optimization.map(r => (
                        <tr key={r.method}>
                          <td><b>{METHOD_LABEL[r.method] || r.label || r.method}</b></td>
                          <td><code className="small">{r.params_before}</code></td>
                          <td><code className="small">{r.params_after}</code></td>
                          <td className="mono">{metric.format(r.rmse_before)}</td>
                          <td className="mono"><b>{metric.format(r.rmse_after)}</b></td>
                          <td className="mono">{percent.format(r.rmse_improvement_pct / 100)}</td>
                          <td className="mono">{metric.format(r.overfit_gap_before)}</td>
                          <td className="mono"><b>{metric.format(r.overfit_gap_after)}</b></td>
                        </tr>
                      ))}
                    </tbody>
                  </table></div>
                </div>
              )}

              {current.cv_results?.length > 0 && (
                <div className="section">
                  <h2>Kiểm định chéo 3 phần</h2>
                  <div className="experiment-table"><table className="table">
                    <thead>
                      <tr>
                        <th>Phương pháp</th>
                        <th>Cấu hình tối ưu</th>
                        <th>Số Fold</th>
                        <th>CV RMSE Trung bình ↓</th>
                        <th>Độ lệch chuẩn CV RMSE</th>
                        <th>CV MAE Trung bình ↓</th>
                        <th>Độ lệch chuẩn CV MAE</th>
                      </tr>
                    </thead>
                    <tbody>
                      {current.cv_results.map(r => (
                        <tr key={r.method}>
                          <td><b>{METHOD_LABEL[r.method] || r.method}</b></td>
                          <td><code className="small">{r.params}</code></td>
                          <td className="mono">{r.n_folds}</td>
                          <td className="mono"><b>{metric.format(r.cv_rmse_mean)}</b></td>
                          <td className="mono">± {metric.format(r.cv_rmse_std)}</td>
                          <td className="mono"><b>{metric.format(r.cv_mae_mean)}</b></td>
                          <td className="mono">± {metric.format(r.cv_mae_std)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table></div>
                </div>
              )}

              {current.figures?.length > 0 && (
                <div className="section">
                  <h2>Biểu đồ thực nghiệm</h2>
                  <div className="fig-grid">
                    {current.figures.map(src => (
                      <div key={src} className="card fig-card">
                        <img src={assetUrl(src)} alt={'Biểu đồ thực nghiệm ' + src.split('/').pop()} style={{ width: '100%', borderRadius: 8 }} />
                        <div className="muted small" style={{ marginTop: 6 }}>{src.split('/').pop()}</div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </>
          )}
        </>
      )}
    </div>
  )
}
