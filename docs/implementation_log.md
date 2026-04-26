# 実装ログ (Implementation Log)
エージェントは、意味のある機能実装やファイル変更が完了するたびに、必ず一番上に最新の履歴を追記すること。

## [2026-04-26 22:15]
* **タスク名:** CI/CD環境の構築とLint導入
* **変更した主なファイル:** `.github/workflows/backend-ci.yml`, `backend/pyproject.toml`, `backend/requirements.txt`, `backend/models/*.py`
* **作業内容と結果:** 
  * GitHub Actions による自動 Lint (ruff), Test (pytest), Docker Build のワークフローを作成。
  * `ruff` を導入し、コードの整形と不備の修正（StrEnumへの移行、例外処理の改善等）を実施。
  * ローカルでの `ruff check` がすべてパスすることを確認。

## [2026-04-26 22:05]
* **タスク名:** 請求書発行機能の実装とPhase 1の完了
* **変更した主なファイル:** `backend/models/invoice.py`, `backend/schemas/invoice.py`, `backend/main.py`
* **作業内容と結果:** 
  * Invoiceモデルとスキーマを定義。
  * 請求書の作成・一覧取得エンドポイントを実装。
  * `ad_manager` または `admin` ロールのみがアクセス可能な権限チェックを実装。
  * 動作確認済み：請求書の作成。
  * Phase 1 のすべてのコア機能（認証、記事CRUD、ワークフロー、請求書）の実装が完了。

## [2026-04-26 22:00]
* **タスク名:** 記事CRUD APIの実装
* **変更した主なファイル:** `backend/models/article.py`, `backend/schemas/article.py`, `backend/main.py`
* **作業内容と結果:** 
  * ArticleおよびImageモデルを定義。
  * ワークフロー用ステータス（ArticleStatus）を実装。
  * 記事の作成、一覧取得、個体取得、更新（ステータス変更含む）を実装。
  * 作成者または管理者/編集者のみが更新可能な権限チェックを導入。
  * 動作確認済み：記事の作成とステータスの遷移。

## [2026-04-26 21:50]
* **タスク名:** ユーザーモデルと認証基盤の実装
* **変更した主なファイル:** `backend/models/user.py`, `backend/schemas/user.py`, `backend/auth.py`, `backend/main.py`, `backend/requirements.txt`
* **作業内容と結果:** 
  * ユーザーモデル（role含む）を定義。
  * JWT認証とパスワードハッシュ化を実装。
  * `signup`, `token` (login), `users/me` エンドポイントを実装。
  * 動作確認済み：ユーザー登録、ログインによるトークン取得、認証済みリクエストの成功。
  * 修正：`email-validator` の追加、`passlib` と `bcrypt` のバージョン固定によるエラー解消。

## [2026-04-26 21:30]
* **タスク名:** プロジェクト初期化とDocker環境の構築
* **変更した主なファイル:** `backend/Dockerfile`, `backend/requirements.txt`, `backend/main.py`, `docker-compose.yml`, `infra/postgres/init.sql`
* **作業内容と結果:** 
  * プロジェクト構造を初期化（backend, frontend, infra）。
  * FastAPIとPostgreSQLのDocker構成を作成。
  * コンテナのビルドと起動を確認。APIのルートエンドポイントが正常に応答することを確認。