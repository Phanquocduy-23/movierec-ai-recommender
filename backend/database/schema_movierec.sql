-- Khởi tạo mới. Với CSDL cũ, dùng Alembic upgrade head theo README.
-- ======================================================================================
-- MovieRec AI Platform — Core PostgreSQL DDL Schema (15 Normalized 3NF Tables)
-- Sinh viên thực hiện: Phan Quốc Duy | MSSV: 235019 | Lớp: DH23TIN05
-- Giảng viên hướng dẫn: ThS. Võ Văn Phúc
-- ======================================================================================

CREATE TABLE IF NOT EXISTS roles (
    id SERIAL PRIMARY KEY,
    name VARCHAR(20) NOT NULL UNIQUE,
    description VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) NOT NULL,
    username VARCHAR(50) NOT NULL,
    full_name VARCHAR(120),
    password_hash VARCHAR(255) NOT NULL,
    role_id INTEGER NOT NULL REFERENCES roles(id),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now()),
    ratings_updated_at TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS ix_users_email ON users(email);
CREATE UNIQUE INDEX IF NOT EXISTS ix_users_username ON users(username);

CREATE TABLE IF NOT EXISTS genres (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS movies (
    id SERIAL PRIMARY KEY,
    movielens_id INTEGER,
    title VARCHAR(300) NOT NULL,
    year INTEGER,
    overview TEXT,
    poster_url VARCHAR(500),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    rating_count INTEGER NOT NULL DEFAULT 0,
    rating_sum DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    created_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now())
);

CREATE UNIQUE INDEX IF NOT EXISTS ix_movies_movielens_id ON movies(movielens_id);
CREATE INDEX IF NOT EXISTS ix_movies_title ON movies(title);
CREATE INDEX IF NOT EXISTS ix_movies_year ON movies(year);

CREATE TABLE IF NOT EXISTS movie_genres (
    movie_id INTEGER NOT NULL REFERENCES movies(id) ON DELETE CASCADE,
    genre_id INTEGER NOT NULL REFERENCES genres(id) ON DELETE CASCADE,
    PRIMARY KEY (movie_id, genre_id)
);

CREATE TABLE IF NOT EXISTS movie_links (
    movie_id INTEGER PRIMARY KEY REFERENCES movies(id) ON DELETE CASCADE,
    imdb_id VARCHAR(20),
    tmdb_id INTEGER
);

CREATE TABLE IF NOT EXISTS ratings (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    movie_id INTEGER NOT NULL REFERENCES movies(id) ON DELETE CASCADE,
    score DOUBLE PRECISION NOT NULL,
    comment TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now()),
    updated_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now()),
    CONSTRAINT uq_rating_user_movie UNIQUE (user_id, movie_id),
    CONSTRAINT ck_rating_range CHECK (score >= 0.5 AND score <= 5.0),
    CONSTRAINT ck_rating_half_step CHECK (CAST(score * 2 AS INTEGER) = score * 2)
);

CREATE INDEX IF NOT EXISTS ix_ratings_user_id ON ratings(user_id);
CREATE INDEX IF NOT EXISTS ix_ratings_movie_id ON ratings(movie_id);

CREATE TABLE IF NOT EXISTS watchlist_items (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    movie_id INTEGER NOT NULL REFERENCES movies(id) ON DELETE CASCADE,
    note VARCHAR(300),
    added_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now()),
    CONSTRAINT uq_watchlist_user_movie UNIQUE (user_id, movie_id)
);

CREATE INDEX IF NOT EXISTS ix_watchlist_items_user_id ON watchlist_items(user_id);

CREATE TABLE IF NOT EXISTS dataset_versions (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    source VARCHAR(300),
    file_sha256 VARCHAR(64) NOT NULL UNIQUE,
    n_movies INTEGER NOT NULL DEFAULT 0,
    n_ratings INTEGER NOT NULL DEFAULT 0,
    n_users INTEGER NOT NULL DEFAULT 0,
    imported_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now())
);

CREATE TABLE IF NOT EXISTS dataset_ratings (
    id SERIAL PRIMARY KEY,
    dataset_version_id INTEGER NOT NULL REFERENCES dataset_versions(id) ON DELETE CASCADE,
    source_user_id INTEGER NOT NULL,
    movie_id INTEGER NOT NULL REFERENCES movies(id) ON DELETE CASCADE,
    score DOUBLE PRECISION NOT NULL,
    rated_at TIMESTAMP,
    CONSTRAINT uq_dsrating UNIQUE (dataset_version_id, source_user_id, movie_id)
);

CREATE INDEX IF NOT EXISTS ix_dataset_ratings_dataset_version_id ON dataset_ratings(dataset_version_id);
CREATE INDEX IF NOT EXISTS ix_dataset_ratings_movie_id ON dataset_ratings(movie_id);

CREATE TABLE IF NOT EXISTS import_jobs (
    id SERIAL PRIMARY KEY,
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    source VARCHAR(300),
    dataset_version_id INTEGER REFERENCES dataset_versions(id) ON DELETE SET NULL,
    rows_ok INTEGER NOT NULL DEFAULT 0,
    rows_error INTEGER NOT NULL DEFAULT 0,
    message TEXT,
    created_by INTEGER REFERENCES users(id) ON DELETE SET NULL,
    created_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now()),
    finished_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS model_versions (
    id SERIAL PRIMARY KEY,
    version VARCHAR(40) NOT NULL UNIQUE,
    path VARCHAR(500) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'ready',
    params JSON,
    validation JSON,
    n_users INTEGER NOT NULL DEFAULT 0,
    n_items INTEGER NOT NULL DEFAULT 0,
    n_ratings INTEGER NOT NULL DEFAULT 0,
    trained_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now()),
    activated_at TIMESTAMP
);

CREATE INDEX IF NOT EXISTS ix_model_versions_status ON model_versions(status);

CREATE TABLE IF NOT EXISTS training_runs (
    id SERIAL PRIMARY KEY,
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    params JSON,
    auto_activate BOOLEAN NOT NULL DEFAULT TRUE,
    message TEXT,
    model_version_id INTEGER REFERENCES model_versions(id) ON DELETE SET NULL,
    created_by INTEGER REFERENCES users(id) ON DELETE SET NULL,
    created_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now()),
    started_at TIMESTAMP,
    finished_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS evaluation_results (
    id SERIAL PRIMARY KEY,
    run_id VARCHAR(40) NOT NULL,
    method VARCHAR(20) NOT NULL,
    split VARCHAR(10) NOT NULL DEFAULT 'test',
    params JSON,
    rmse DOUBLE PRECISION,
    mae DOUBLE PRECISION,
    precision_at_10 DOUBLE PRECISION,
    recall_at_10 DOUBLE PRECISION,
    extra JSON,
    created_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now()),
    CONSTRAINT uq_eval_run_method UNIQUE (run_id, method, split)
);

CREATE INDEX IF NOT EXISTS ix_evaluation_results_run_id ON evaluation_results(run_id);

CREATE TABLE IF NOT EXISTS recommendation_events (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    requested_method VARCHAR(20) NOT NULL,
    served_method VARCHAR(20) NOT NULL,
    model_version VARCHAR(40),
    fallback BOOLEAN NOT NULL DEFAULT FALSE,
    n_items INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT timezone('UTC', now())
);

CREATE INDEX IF NOT EXISTS ix_recommendation_events_user_id ON recommendation_events(user_id);
CREATE INDEX IF NOT EXISTS ix_recommendation_events_created_at ON recommendation_events(created_at);
