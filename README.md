# hutzelmann.github.io

One page with a banner for each of my projects: <https://hutzelmann.github.io/>

`build.py` fills `template.html` with the list of my public repositories. The workflow does that on every push and once a day, so a new repository appears by itself, with a placeholder made from its name.

## Change something

- **Add a picture:** save it as `img/<repository>.webp`, `.svg` or `.png`, 960 x 540 pixels, and describe it under `ALT` in `build.py`.
- **Change the line below a banner:** edit `LINE` in `build.py`. Without an entry it is the description on GitHub.
- **Change where a banner leads:** edit `LINK` in `build.py`. Without an entry it is the live page or the repository.
- **Change the link preview:** `img/social-preview.png`, 1280 x 640, is what a shared link shows. It is made by hand and does not follow the list of projects.
- **Change the icon:** draw it in `img/icon.svg` and export it as `img/icon.png` (96 x 96) and `img/apple-touch-icon.png` (180 x 180, square corners, because phones round them).
- **Change the order:** the banners follow the project links on [my profile page](https://github.com/hutzelmann), so change it there, in the profile repository's [`config.json`](https://github.com/hutzelmann/hutzelmann/blob/main/config.json). A repository not linked there comes at the end.
- **Leave a project out:** add it to `LEFT_OUT` in `build.py`, and remove its entries under `ALT`, `LINE` and `LINK`.

A repository with an entry under `ALT` or `LINE` that is renamed or deleted stops the build until the entry is corrected. So does a profile page that links to too few of them.

## Try it locally

```sh
gh repo list hutzelmann --visibility public --limit 200 --json name,description,homepageUrl > repos.json
curl -fsS https://raw.githubusercontent.com/hutzelmann/hutzelmann/main/README.md > profile.md
python3 build.py repos.json profile.md
python3 -m http.server -d _site
```

## Licence

MIT, see [`LICENSE`](LICENSE), except `img/Tiny4Linux.webp` and `img/social-preview.png`: these show a screenshot of [Tiny4Linux](https://github.com/OpenFoxes/Tiny4Linux) by OpenFoxes and that part is under the EUPL 1.2, see [`img/Tiny4Linux.LICENSE.md`](img/Tiny4Linux.LICENSE.md).
