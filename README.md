# コタマ 3D制作進捗ギャラリー

ブラウザRPG『コタマのぼうけん』の**制作進捗を閲覧する独立リポジトリ**です。

- ギャラリー: [index.html](index.html) （GitHub Pagesで通常公開。設定有効化後のURL: https://koda24-cell.github.io/kotama-3d-progress/ ）
- 画像台帳と実レンダリング: `3d-progress-data` ブランチの `index.json` と `renders/`
- 登録ツール: `tools/3d-progress/register.py`、`backfill.py`
- レンダリングは制作中・未承認・未マージを含め**閲覧用**。ゲーム採用承認ではありません
- 画像は検査・公開許可を確認したものだけ登録。元モデルの変更やゲーム本体への自動組み込みはしません
- 制作元Actions: [kotama-no-bouken](https://github.com/koda24-cell/kotama-no-bouken/actions)

## 移行

**初回移行成功**: 14モデル・56枚の画像を新しい `3d-progress-data` に保存しました。SHA256とClamAVの検査に合格しています。詳細は [引継ぎ](docs/PROGRESS_GALLERY_HANDOFF.md) を参照。

## モデル登録と設計図

各モデルに安定したIDを割り当て、レンダリング `kind=render` と設計図 `kind=design` を独立管理します。小型部品、壁、天井、床、装備、植物も表示対象。設計図の存在しないモデルは「未取得」と表示します。

## チェック

```sh
python3 -m unittest discover -s tools/3d-progress -v
```

## 公開設定
Settings → Pages → Deploy from a branch → main / (root) → Save。RawGitHackは使用しない。ゲーム本体の非公開確認環境は別管理。

### 図面の登録と公開接続の確認

図面取り込みはソースrun・ClamAV・PNGハッシュを検証し、`3d-progress-data` の台帳を使って差分を作成する。main上の実行だけがデータブランチ向けレビューPRを開く。作業ブランチで手動実行した場合は取得、スキャン、台帳への登録検証までを行う。

公開接続は `python3 tools/check-public-connections.py`、または Actions の **3D progress registry regression tests** の手動実行で確認する。公式サイトから公開ゲームへの接続、BGMサンプル、進捗台帳とPNG、Illustration Studioのショップ台帳とPNGを読み取りで確認する。
