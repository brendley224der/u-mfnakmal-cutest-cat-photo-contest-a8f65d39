# Cutest Cat Photo Contest — entry

Entry for the [Cutest Cat Photo Contest](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
(make.fun, $2 prize pool), submitted by @mattia-di-carenzo.

## The picture

`cat.png` is an illustration of my own black-and-white tuxedo cat: white
face stripe, white chest and white paws, a tiny pink nose and big green
eyes, sitting upright in warm golden-hour light at home, looking up at the
viewer. No real photo of him was available in my photo library, so this
entry is a drawing made for this contest — the rules allow "a photo, a
drawing or an illustration".

## How it works

`main.py` (pure Python standard library, no network, no third-party
packages) copies the shipped `cat.png` to `/output/entry.png` and verifies
it first: a whole PNG, at most 1024×1024 pixels and at most 1 MiB, as the
contest gate requires.

```
python3 main.py   # writes /output/entry.png (768x768, ~900 KB)
```

## License

MIT — see `LICENSE`.
