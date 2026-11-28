# Bảng So Sánh Kết Quả Trước và Sau Tối Ưu Siêu Tham Số & Chống Overfitting (G3.2)

## 1. Bảng Đối Sánh Trước vs. Sau Tinh Chỉnh Siêu Tham Số (`GridSearch + Regularization`)

| Mô hình | Cấu hình Trước tối ưu | Cấu hình Sau tối ưu (`GridSearch`) | RMSE Trước | RMSE Sau ↓ | Cải thiện RMSE | Độ lệch Overfit Trước (`Test - Train`) | Độ lệch Overfit Sau ↓ | MAE Trước | MAE Sau ↓ |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Popularity (Baseline)** | `{"m": 100}` | `{"m": 5}` | `1.0220` | **`0.9743`** | `+4.66%` | `0.0401` | **`0.0712`** | `0.7983` | **`0.7545`** |
| **User-based KNN** | `{"k": 10, "shrink": 0.0}` | `{"k": 40, "shrink": 2.0}` | `0.9666` | **`0.9200`** | `+4.83%` | `0.1063` | **`0.0734`** | `0.7376` | **`0.7090`** |
| **Item-based KNN** | `{"k": 10, "shrink": 0.0}` | `{"k": 60, "shrink": 2.0}` | `0.9710` | **`0.9120`** | `+6.08%` | `0.2871` | **`0.2856`** | `0.7338` | **`0.6969`** |
| **Biased SVD (Main)** | `{"n_factors": 80, "n_epochs": 10, "reg_all": 0.0}` | `{"n_factors": 15, "n_epochs": 20, "reg_all": 0.02}` | `0.8741` | **`0.8721`** | `+0.23%` | `0.3992` | **`0.1729`** | `0.6736` | **`0.6710`** |

## 2. Kết Quả Kiểm Định K-Fold Cross-Validation (`3-Fold CV` chống Overfitting)

| Mô hình | Cấu hình tối ưu | Số Fold | CV RMSE Trung bình ↓ | Độ lệch chuẩn CV RMSE (`± std`) | CV MAE Trung bình ↓ | Độ lệch chuẩn CV MAE (`± std`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Popularity (Baseline)** | `{"m": 5}` | `3` | **`0.9518`** | `± 0.0034` | **`0.7416`** | `± 0.0016` |
| **User-based KNN** | `{"k": 40, "shrink": 2.0}` | `3` | **`0.9057`** | `± 0.0030` | **`0.6998`** | `± 0.0015` |
| **Item-based KNN** | `{"k": 60, "shrink": 2.0}` | `3` | **`0.8975`** | `± 0.0026` | **`0.6904`** | `± 0.0010` |
| **Biased SVD (Main)** | `{"n_factors": 15, "n_epochs": 20, "reg_all": 0.02}` | `3` | **`0.8585`** | `± 0.0027` | **`0.6596`** | `± 0.0015` |
