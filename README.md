# ひと押し

ボタンひとつのリズムゲーム。`public` の中身がそのままサイトになる。

- main に変更が入ると Cloudflare が自動で公開する（Root directory は空、Deploy command は `npx wrangler deploy`）
- `public/sw.js` には全ファイルの指紋が入っている。中身を直接書きかえると更新が届かないので、必ずまとめて作り直す
- 音源の出どころは、ゲーム内の「制作」に書いてある
