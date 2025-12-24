# ヘッドレスCMS 開発仕様書

## 1. プロジェクト概要

本プロジェクトは、APIファーストでコンテンツを管理・配信する「ヘッドレスCMS」を構築することを目的とする。拡張性と保守性を重視し、フロントエンドにはVue 3のデザインパターンを、バックエンドにはDDD（ドメイン駆動設計）とクリーンアーキテクチャを採用する。

## 2. システムアーキテクチャ概要

### 2.1 技術スタック

| カテゴリ | 技術要素 | 備考 |
| --- | --- | --- |
| **Frontend** | **Vue 3**, TypeScript, Vite | Composition API使用 |
| **State Mng** | **Pinia** | ストア管理 |
| **Backend** | **Django** (Python), **Nest.js** (Node.js) | マイクロサービスまたは役割分担構成 |
| **Database** | PostgreSQL / MongoDB | コンテンツ構造による使い分け |

### 2.2 バックエンド構成方針 (DDD + Clean Architecture)

バックエンドは「書き込み/管理（Command）」と「読み取り/配信（Query）」の特性に合わせて技術を選定・分離する（CQRSの思想を一部取り入れる）。

* **Management API (Django):** 管理画面用API。複雑な権限管理やリレーション定義、管理機能の実装にDjangoの堅牢性を活かす。
* **Delivery API (Nest.js):** 公開サイト用API。高負荷に耐えうる非同期処理性能と、TypeScriptによる型安全性を活かして高速なJSON配信を行う。

---

## 3. 機能要件

### 3.1 認証・認可 (Authentication & Authorization)

* JWTによる認証。
* RBAC (Role-Based Access Control) による権限管理（Admin, Editor, Viewer）。

### 3.2 コンテンツモデリング (Schema Builder)

* 管理者がGUIでコンテンツの型（スキーマ）を定義できる機能。
* フィールドタイプ：テキスト、リッチテキスト、画像、数値、参照（Relation）、JSONなど。

### 3.3 コンテンツ管理 (Content Management)

* 定義されたスキーマに基づくコンテンツのCRUD。
* 下書き/公開のステータス管理。
* リビジョン管理（履歴保存）。

### 3.4 API配信

* RESTful API および GraphQL。
* Webhook通知（コンテンツ更新時のビルドトリガー等）。

---

## 4. フロントエンド詳細設計 (Vue 3 / TypeScript)

指定された7つのデザインパターンを、CMSの具体的な機能にマッピングして実装する。

### 4.1 ディレクトリ構造 (Feature-based)

```text
src/
  ├── components/          # Shared Components
  ├── composables/         # Shared Composables
  ├── features/            # 機能ごとのモジュール
  │   ├── content-model/   # スキーマ定義機能
  │   └── content-editor/  # 記事入稿機能
  │       ├── components/
  │       ├── composables/
  │       └── stores/
  ├── layouts/
  └── pages/

```

### 4.2 デザインパターン適用詳細

#### 1. Composition API Pattern (Composable Functions)

* **用途:** ビジネスロジックの再利用。
* **実装例:** `useContentFetcher.ts`
* API通信、ローディング状態、エラーハンドリングをカプセル化し、複数のコンポーネントでコンテンツ取得ロジックを共有する。



#### 2. Branching Component Pattern

* **用途:** コンテンツ入力フォームの動的生成。
* **実装例:** `FieldRenderer.vue`
* スキーマのフィールドタイプ（Text, Image, Relationなど）を受け取り、条件分岐（`v-if` / `v-else-if` または `<component :is="...">`）によって適切な入力コンポーネントを切り替えて描画する。



#### 3. Smart vs Dumb Components Pattern (Container/Presentational)

* **用途:** 責務の分離。
* **Smart (Container):** `ContentEditorContainer.vue`
* Piniaストアへのアクセス、APIコールのトリガー、データのフェッチを担当。


* **Dumb (Presentational):** `ContentForm.vue`
* `props` でデータを受け取り、入力イベントを `emit` するだけ。UIの描画に専念する。



#### 4. Slots and Template Props Pattern

* **用途:** コンテンツ一覧の表示カスタマイズ。
* **実装例:** `ContentTable.vue`
* 基本はテーブル表示だが、特定のカラム（例：ステータスバッジ、サムネイル画像）を親コンポーネントからカスタマイズできるよう `Scoped Slots` を提供する。



#### 5. Provider Pattern (Provide/Inject)

* **用途:** 深い階層への設定値の伝播。
* **実装例:** `SchemaProvider.vue`
* 現在編集中の「コンテンツモデル（スキーマ定義）」の情報を `provide` し、深い階層にある個々の入力フィールドコンポーネントが `inject` してバリデーションルール等を参照できるようにする（Propsバケツリレーの回避）。



#### 6. List with ListItem Pattern

* **用途:** コンテンツ一覧、メディアライブラリ。
* **実装例:**
* `ContentList.vue`: リスト全体のレイアウト、ページネーション制御。
* `ContentListItem.vue`: 個別の行またはカードの描画。
* これにより、リストのレンダリングパフォーマンス最適化や、アイテム単位のメモ化が容易になる。



#### 7. State Management with Pinia

* **用途:** グローバルな状態管理。
* **実装例:**
* `useAuthStore`: ログインユーザー情報、トークン管理。
* `useSchemaStore`: システム内で定義されている全コンテンツモデルのキャッシュ。
* `useNotificationStore`: トースト通知の管理。



---

## 5. バックエンド詳細設計 (DDD + Clean Architecture)

DjangoとNest.js、どちらのフレームワークを使用する場合でも、以下のレイヤー構造を遵守する。

### 5.1 レイヤー構造

#### A. Domain Layer (ドメイン層)

* **依存関係:** なし（最も内側）。
* **Entities:**
* `Content`: ID, データ本体, ステータス, 作成日。
* `Schema`: コンテンツの構造定義。


* **Value Objects:**
* `ContentID`, `Slug`, `FieldDefinition`。


* **Domain Services:**
* エンティティ単体では表現できないドメインロジック（例：スラッグの一意性チェックなど）。



#### B. Use Case Layer (アプリケーション層)

* **依存関係:** Domain Layerに依存。
* **Services:**
* `CreateContentUseCase`: 入力を受け取り、Domain Entityを生成し、Repository経由で保存する。
* `PublishContentUseCase`: コンテンツのステータスを変更し、Webhooksを発火する。



#### C. Interface Adapters (インターフェース層)

* **依存関係:** Use Case Layerに依存。
* **Controllers:**
* HTTPリクエストを受け取り、UseCaseを呼び出し、DTO (Data Transfer Object) を返却する。
* Djangoの場合はViews/ViewSets、Nest.jsの場合はControllers。


* **Presenters/Serializers:**
* ドメインオブジェクトをJSON形式などに変換する。



#### D. Infrastructure Layer (インフラ層)

* **依存関係:** すべての層を支える（DIにより内側のインターフェースを実装）。
* **Repositories Implementation:**
* `PostgresContentRepository`: SQLAlchemy (Nest.js) や Django ORM を使用してDBアクセスを行う具体的な実装。


* **External Services:**
* AWS S3 (画像保存)、SendGrid (メール) などの外部連携。



### 5.2 API設計 (インターフェース定義)

| HTTP Method | Endpoint | Description |
| --- | --- | --- |
| **GET** | `/api/v1/schemas` | コンテンツモデル一覧取得 |
| **POST** | `/api/v1/contents/{schema_id}` | コンテンツ作成 |
| **GET** | `/api/v1/contents/{schema_id}` | コンテンツ一覧取得 (Filtering, Pagination) |
| **PUT** | `/api/v1/contents/{id}` | コンテンツ更新 |
| **POST** | `/api/v1/auth/login` | ログイン (JWT発行) |

### ER図
erDiagram
    %% --- 認証・権限ドメイン ---
    User ||--o{ Role : "has"
    Role ||--o{ Permission : "contains"
    User {
        uuid id PK
        string email
        string password_hash
    }
    Role {
        uuid id PK
        string name
        string description
    }
    Permission {
        uuid id PK
        string resource
        string action
    }

    %% --- スキーマ定義ドメイン (Meta Data) ---
    Project ||--o{ ContentType : "manages"
    ContentType ||--o{ FieldDefinition : "defines"
    
    Project {
        uuid id PK
        string name
        string api_key
    }
    ContentType {
        uuid id PK
        uuid project_id FK
        string name "例: Article, Product"
        string slug "API識別子"
        boolean is_singleton
    }
    FieldDefinition {
        uuid id PK
        uuid content_type_id FK
        string name "例: Title, Body"
        string key "JSONキー"
        enum type "Text, Number, Image, Relation..."
        json validation_rules "必須, 最大長など"
        int order
    }

    %% --- コンテンツ実データドメイン (Content Data) ---
    ContentType ||--o{ ContentItem : "instantiates"
    User ||--o{ ContentItem : "creates"
    
    ContentItem {
        uuid id PK
        uuid content_type_id FK
        uuid created_by FK
        datetime created_at
        datetime updated_at
    }

    %% リビジョン管理と多言語対応
    ContentItem ||--o{ ContentRevision : "has history"
    ContentRevision ||--o{ ContentStatus : "tracks status"
    
    ContentRevision {
        uuid id PK
        uuid content_item_id FK
        int version
        string language_code "ja, en, etc."
        datetime created_at
    }
    ContentStatus {
        uuid id PK
        uuid content_revision_id FK
        enum status "Draft, Published, Archived"
        datetime published_at
        datetime valid_until
    }

    %% --- 値の格納 (Value Objects / EAV) ---
    %% 各型ごとにテーブルを分割して正規化
    ContentRevision ||--o{ TextValue : "contains"
    FieldDefinition ||--o{ TextValue : "corresponds to"
    
    ContentRevision ||--o{ NumberValue : "contains"
    FieldDefinition ||--o{ NumberValue : "corresponds to"
    
    ContentRevision ||--o{ RelationValue : "references"
    FieldDefinition ||--o{ RelationValue : "defined by"

    TextValue {
        uuid id PK
        uuid revision_id FK
        uuid field_def_id FK
        text value
    }
    NumberValue {
        uuid id PK
        uuid revision_id FK
        uuid field_def_id FK
        decimal value
    }
    
    %% リレーション関係の正規化
    RelationValue {
        uuid id PK
        uuid revision_id FK "参照元(Source)"
        uuid field_def_id FK
        uuid target_content_item_id FK "参照先(Target)"
        int order "並び順"
    }