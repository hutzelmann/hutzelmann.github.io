# hutzelmann.github.io

One page with a banner for each of my projects: <https://hutzelmann.github.io/>

`build.py` fills `template.html` with the list of my public repositories. The workflow does that on every push and once a day, so a new repository appears by itself, with a placeholder made from its name.

## Change something

- **Add a picture:** save it as `img/<repository>.webp`, `.svg` or `.png`, 960 x 540 pixels, and describe it under `ALT` in `build.py`.
- **Change the line below a banner:** edit `LINE` in `build.py`. Without an entry it is the description on GitHub.
- **Change the order:** edit `FIRST` and `LAST` in `build.py`.
- **Leave a project out:** add it to `LEFT_OUT` in `build.py`, and remove it from `FIRST` or `LAST`.

A repository in `FIRST` or `LAST` that is renamed or deleted stops the build until the list is corrected.

## Try it locally

```sh
gh repo list hutzelmann --visibility public --limit 200 --json name,description,homepageUrl > repos.json
python3 build.py repos.json
python3 -m http.server -d _site
```

## Credit

`img/Tiny4Linux.webp` is a cropped screenshot from [Tiny4Linux](https://github.com/OpenFoxes/Tiny4Linux) by OpenFoxes, under the EUPL 1.2. Details and licence: [`img/Tiny4Linux.LICENSE.md`](img/Tiny4Linux.LICENSE.md). The other pictures come from my own projects.
