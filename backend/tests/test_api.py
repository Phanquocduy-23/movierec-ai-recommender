"""Kiểm thử rủi ro thực tế (Bước 20) - chạy: cd backend && pytest -q"""
import time


from conftest import login, register


def test_health(client):
    assert client.get("/api/health").json()["status"] == "ok"


def test_register_duplicate_and_wrong_password(client):
    register(client, "alice")
    r = client.post("/api/auth/register", json={"email": "alice@test.local", "username": "alice2",
                                                "password": "secret123"})
    assert r.status_code == 409
    r = client.post("/api/auth/login", data={"username": "alice", "password": "wrong"})
    assert r.status_code == 401
    assert "password" not in r.text.lower() or "secret123" not in r.text
    me = client.get("/api/auth/me", headers=login(client, "alice@test.local", "secret123")).json()
    assert me["role_name"] == "user" and "password_hash" not in me


def test_invalid_token_rejected(client):
    assert client.get("/api/auth/me", headers={"Authorization": "Bearer abc.def.ghi"}).status_code == 401
    assert client.get("/api/auth/me").status_code == 401


def test_user_cannot_access_admin(client):
    h = register(client, "bob")
    assert client.get("/api/admin/stats", headers=h).status_code == 403
    assert client.post("/api/admin/train", json={}, headers=h).status_code == 403


def test_import_idempotent(client, dataset_dir):
    admin = login(client, "admin", "Admin@123")
    r = client.post("/api/admin/import", headers=admin)
    assert r.status_code == 202, r.text
    jobs = client.get("/api/admin/import-jobs", headers=admin).json()
    assert jobs[0]["status"] == "succeeded", jobs[0]
    assert jobs[0]["rows_error"] == 1  # dòng điểm 9.0 bị loại
    total = client.get("/api/movies").json()["total"]
    assert total == 80
    # Nhập lại cùng file -> thất bại, không nhân đôi
    client.post("/api/admin/import", headers=admin)
    jobs = client.get("/api/admin/import-jobs", headers=admin).json()
    assert jobs[0]["status"] == "failed" and "SHA-256" in jobs[0]["message"]
    assert client.get("/api/movies").json()["total"] == 80


def test_wrong_upload_rejected(client):
    admin = login(client, "admin", "Admin@123")
    r = client.post("/api/admin/import", headers=admin, files={"file": ("x.zip", b"not a zip", "application/zip")})
    assert r.status_code == 422


def test_rating_scale_and_update(client, dataset_dir):
    h = register(client, "carol")
    mid = client.get("/api/movies").json()["items"][0]["id"]
    for bad in (0, 5.5, 3.3):
        assert client.put(f"/api/ratings/{mid}", json={"score": bad}, headers=h).status_code == 422
    assert client.put(f"/api/ratings/{mid}", json={"score": 4}, headers=h).status_code == 200
    assert client.put(f"/api/ratings/{mid}", json={"score": 2.5}, headers=h).json()["score"] == 2.5
    mine = client.get("/api/ratings/me", headers=h).json()
    assert mine["total"] == 1 and mine["items"][0]["score"] == 2.5
    assert client.put("/api/ratings/999999", json={"score": 4}, headers=h).status_code == 404


def test_no_cross_user_access(client, dataset_dir):
    h1, h2 = register(client, "dave"), register(client, "erin")
    mid = client.get("/api/movies").json()["items"][1]["id"]
    client.put(f"/api/ratings/{mid}", json={"score": 5}, headers=h1)
    client.post(f"/api/watchlist/{mid}", headers=h1)
    # erin không thấy và không xóa được dữ liệu của dave
    assert client.get("/api/ratings/me", headers=h2).json()["total"] == 0
    assert client.get("/api/watchlist", headers=h2).json() == []
    assert client.delete(f"/api/ratings/{mid}", headers=h2).status_code == 404
    assert client.delete(f"/api/watchlist/{mid}", headers=h2).status_code == 404
    assert len(client.get("/api/watchlist", headers=h1).json()) == 1


def test_new_user_gets_fallback_without_model(client, dataset_dir):
    h = register(client, "frank")
    r = client.get("/api/recommendations", headers=h).json()
    assert r["fallback"] is True and r["served_method"] == "popular" and len(r["items"]) == 10


def test_training_and_personalization(client, dataset_dir):
    admin = login(client, "admin", "Admin@123")
    r = client.post("/api/admin/train", json={"svd_factors": 10, "svd_epochs": 10}, headers=admin)
    assert r.status_code == 202
    runs = client.get("/api/admin/training-runs", headers=admin).json()
    assert runs[0]["status"] == "succeeded", runs[0]["message"]
    models = client.get("/api/admin/models", headers=admin).json()
    assert models[0]["status"] == "active"

    movies = {m["title"]: m["id"] for m in client.get("/api/movies?size=100").json()["items"]}
    ha, hb = register(client, "fan_a"), register(client, "fan_b")
    for i in range(1, 9):
        client.put(f"/api/ratings/{movies[f'Movie {i}']}", json={"score": 5}, headers=ha)
        client.put(f"/api/ratings/{movies[f'Movie {40 + i}']}", json={"score": 5}, headers=hb)
    ra = client.get("/api/recommendations", headers=ha).json()
    rb = client.get("/api/recommendations", headers=hb).json()
    # Tài khoản mới chưa có trong SVD -> nhánh Item-based từ hồ sơ hiện tại
    assert ra["served_method"] == "item_knn" and rb["served_method"] == "item_knn"
    assert all(it["explanation"] for it in ra["items"])
    assert all(it["source"] == "popular" or "KNN" in it["explanation"] or it["because"] for it in ra["items"])
    ids_a = {it["movie"]["id"] for it in ra["items"]}
    ids_b = {it["movie"]["id"] for it in rb["items"]}
    assert ids_a != ids_b
    rated_a = {movies[f"Movie {i}"] for i in range(1, 9)}
    assert not (ids_a & rated_a)  # không lặp phim đã đánh giá
    # Gu nhóm A -> đa số gợi ý thuộc phim 1-40
    assert sum(1 for it in ra["items"] if int(it["movie"]["title"].split()[1]) <= 40) >= 7

    # Train lại -> fan_a có trong SVD
    time.sleep(1.1)
    client.post("/api/admin/train", json={"svd_factors": 10, "svd_epochs": 10}, headers=admin)
    ra2 = client.get("/api/recommendations", headers=ha).json()
    assert ra2["served_method"] == "svd" and ra2["model_version"] != ra["model_version"]
    assert ra2["items"] and all(it["explanation"].startswith("SVD") for it in ra2["items"])
    # Sửa điểm -> chưa học vào SVD, auto chuyển sang Item-based
    client.put(f"/api/ratings/{movies['Movie 1']}", json={"score": 4.5}, headers=ha)
    ra3 = client.get("/api/recommendations", headers=ha).json()
    assert ra3["served_method"] == "item_knn"

    # Quay lại bản trước (rollback)
    old = client.get("/api/admin/models", headers=admin).json()[1]
    assert client.post(f"/api/admin/models/{old['id']}/activate", headers=admin).json()["status"] == "active"
    sim = client.get(f"/api/movies/{movies['Movie 1']}/similar").json()
    assert sim["source"] == "item_knn" and len(sim["items"]) > 0


def test_movie_reviews_and_comments(client):
    h = register(client, "reviewer")
    mid = client.get("/api/movies").json()["items"][0]["id"]
    r = client.put(
        f"/api/ratings/{mid}",
        json={"score": 4.5, "comment": "Phim cực hay, diễn xuất ấn tượng!"},
        headers=h,
    )
    assert r.status_code == 200
    assert r.json()["comment"] == "Phim cực hay, diễn xuất ấn tượng!"

    detail = client.get(f"/api/movies/{mid}", headers=h).json()
    assert detail["my_rating"] == 4.5
    assert detail["my_comment"] == "Phim cực hay, diễn xuất ấn tượng!"

    reviews = client.get(f"/api/movies/{mid}/reviews").json()
    assert any(rv["username"] == "reviewer" and rv["comment"] == "Phim cực hay, diễn xuất ấn tượng!" for rv in reviews)


def test_leaderboard_and_movie_comparator(client, dataset_dir):
    if not client.get("/api/movies").json()["total"]:
        admin = login(client, "admin", "Admin@123")
        assert client.post("/api/admin/import", headers=admin).status_code == 202

    default = client.get("/api/leaderboard").json()
    assert default["m"] == 5
    first = default["bayesian_top"][0]
    detail = client.get(f"/api/movies/{first['movie']['id']}").json()
    assert detail["m"] == default["m"]
    assert detail["global_mean"] == default["global_mean"]
    assert detail["weighted_score"] == first["weighted_score"]
    movies = client.get("/api/movies?size=100").json()
    assert movies["total"] == len(movies["items"])
    assert default["rating_count"] == sum(movie["rating_count"] for movie in movies["items"])

    lb = client.get("/api/leaderboard?m=25").json()
    assert lb["m"] == 25.0
    assert "bayesian_top" in lb and "hidden_gems" in lb and "most_rated" in lb and "genre_champions" in lb
    assert len(lb["bayesian_top"]) > 0

    items = client.get("/api/movies?size=5").json()["items"]
    m1, m2 = items[0]["id"], items[1]["id"]
    cmp_res = client.get(f"/api/movies/{m1}/compare/{m2}")
    assert cmp_res.status_code == 200
    data = cmp_res.json()
    assert data["movie_a"]["id"] == m1 and data["movie_b"]["id"] == m2
    assert "effective_similarity" in data and "joint_recommendations" in data


def test_admin_telemetry_and_review_moderation(client):
    admin = login(client, "admin", "Admin@123")
    before = client.get("/api/admin/stats", headers=admin).json()["fallback_summary"]
    # Trigger a recommendation so telemetry logs have entries
    client.get("/api/recommendations")
    logs = client.get("/api/admin/recommendation-logs", headers=admin)
    assert logs.status_code == 200
    assert len(logs.json()) >= 1
    stats = client.get("/api/admin/stats", headers=admin).json()
    totals = stats["fallback_summary"]
    assert totals["count"] == before["count"] + 1 == stats["counts"]["recommendation_requests"]
    assert totals["fallback"] == before["fallback"] + int(logs.json()[0]["fallback"])
    assert sum(r["count"] for r in totals["by_route"]) == totals["count"]
    assert sum(m["fallback"] for m in stats["recommendation_methods"]) == totals["fallback"]
    assert stats["min_ratings"] == 50
    assert all(1 <= m["rank"] <= 3 and m["rating_count"] >= 50 for m in stats["top_movies_by_genre"])

    # Post a comment and moderate it via admin API
    h = register(client, "mod_target")
    mid = client.get("/api/movies").json()["items"][0]["id"]
    client.put(f"/api/ratings/{mid}", json={"score": 4.0, "comment": "Bình luận cần kiểm duyệt"}, headers=h)

    recent = client.get("/api/admin/recent-reviews", headers=admin).json()
    target = next(r for r in recent if r["username"] == "mod_target")
    del_res = client.delete(f"/api/admin/reviews/{target['id']}/comment", headers=admin)
    assert del_res.status_code == 204
    recent_after = client.get("/api/admin/recent-reviews", headers=admin).json()
    assert not any(r["id"] == target["id"] for r in recent_after)



def test_genre_rename_keeps_links_and_rejects_collisions(client):
    admin = login(client, "admin", "Admin@123")
    url = "/api/admin/genres"
    for invalid in (None, [], "   ", "a" * 51):
        assert client.post(url, headers=admin, json={"name": invalid}).status_code == 422
    g = client.post(url, headers=admin, json={"name": "  Viễn tưởng  "}).json()
    assert g["name"] == "Viễn tưởng"
    other = client.post(url, headers=admin, json={"name": "Lịch sử"}).json()
    assert client.post(url, headers=admin, json={"name": " lịch SỬ "}).status_code == 409
    movie = client.post("/api/admin/movies", headers=admin,
                        json={"title": "Genre test", "genre_ids": [g["id"]]}).json()
    target = f"{url}/{g['id']}"
    for invalid in ("", "  ", "x" * 51, 5):
        assert client.put(target, headers=admin, json={"name": invalid}).status_code == 422
    assert client.put(target, headers=admin, json={"name": " LỊCH SỬ "}).status_code == 409
    assert client.get(f"/api/movies/{movie['id']}").json()["genres"] == [g]
    updated = client.put(target, headers=admin, json={"name": " VIỄN TƯỞNG "}).json()
    assert updated == {"id": g["id"], "name": "VIỄN TƯỞNG"}
    assert client.get(f"/api/movies/{movie['id']}").json()["genres"] == [updated]
    client.delete(f"/api/admin/movies/{movie['id']}", headers=admin)
    for item in (g, other):
        client.delete(f"{url}/{item['id']}", headers=admin)


def test_admin_watchlist_pagination_and_privacy(client):
    admin = login(client, "admin", "Admin@123")
    user = register(client, "watchtest")
    uid = client.get("/api/auth/me", headers=user).json()["id"]
    url = f"/api/admin/users/{uid}"
    assert client.get(url).status_code == 401
    assert client.get(url, headers=user).status_code == 403
    assert client.get(url, headers=admin).json()["watchlist"]["items"] == []
    ids = set()
    for title in ("Test A", "Test B"):
        mid = client.post("/api/admin/movies", json={"title": title}, headers=admin).json()["id"]
        ids.add(mid)
        assert client.post(f"/api/watchlist/{mid}", headers=user, json={"note": "private"}).status_code == 201
    result = [client.get(f"{url}?watchlist_size=1&watchlist_page={p}", headers=admin).json() for p in (1, 2)]
    assert all(r["watchlist_count"] == r["watchlist"]["total"] == 2 for r in result)
    rows = [r["watchlist"]["items"][0] for r in result]
    assert {row["movie_id"] for row in rows} == ids
    assert all(set(row) == {"movie_id", "title", "year", "added_at"} for row in rows)
    assert client.get(url + "?watchlist_page=0", headers=admin).status_code == 422
    assert client.get(url + "?watchlist_size=51", headers=admin).status_code == 422


def test_explanations_follow_item_source_and_hide_inactive_movies(client, monkeypatch):
    from app.services import recommender

    admin = login(client, "admin", "Admin@123")
    ids = [client.post("/api/admin/movies", headers=admin,
                       json={"title": title, "is_active": title != "Hidden"}).json()["id"]
           for title in ("Visible", "Hidden", "KNN A", "KNN B", "Extra")]
    result = dict(served="item_knn", version=None, fallback=True, reason="test",
                  items=[(ids[2], 4, "item_knn", ids[:2]), (ids[3], 3, "item_knn", []),
                         (ids[4], 3, "popular", [])])
    monkeypatch.setattr(recommender.registry, "cache_get", lambda key: result)
    a, b, extra = client.get("/api/recommendations").json()["items"]
    assert a["because"] == ["Visible"] and "Visible" in a["explanation"]
    assert "Hidden" not in a["explanation"] and "KNN" in b["explanation"]
    assert "Bổ sung" in extra["explanation"] and "phổ biến" in extra["explanation"]
