# AIシグナル通信 / AI Signal Brief ブランド画像

- logo_{ja,en}.png 1024×1024 / wordmark_{ja,en}.png 1344×256 / email_banner_{ja,en}.png 1100×220（濃紺ベタ）
- symbol.svg, symbol_transparent.png（日英共通シンボル）
- templates/thumb_bg_{ja,en}.png 1200×630（サムネイル背景）
- make_thumb.py（各号サムネイル生成。_work/brand_lib.py と _work/vendor/budoux（Apache-2.0、和文の文節区切り）を使う）

```
python3 make_thumb.py --lang ja --headline "見出し" --date 2026-12-09 --edition 朝刊 --out out_ja.png
python3 make_thumb.py --lang en --headline "Headline" --date 2026-12-09 --edition Morning --out out_en.png
```
見出しは1行（84→60px）に収まらなければ、2行／3行に文節単位で均等に分けて縮小（最小40px）。収まらなければエラーで止まる。
右側の装飾ネットワーク（x≥1000）には文字を重ねない。オレンジは新着/NEWバッジのみ（--no-badge で消せる）。
