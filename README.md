# ジャストン

ボタンひとつのリズムゲーム。`public` の中身がそのままサイトになる。

- main に変更が入ると Cloudflare が自動で公開する（Root directory は空、Deploy command は `npx wrangler deploy`）
- `public/sw.js` には全ファイルの指紋が入っている。`public` を直したら必ず `python3 tools/build.py` を動かす。忘れると、入れてあるアプリに更新が届かない
- `tools/music` は曲と効果音を作った Python。録音素材そのものは入れていない
- 音源の出どころは、ゲーム内の「制作」に書いてある
