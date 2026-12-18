# Your Council — Documentation site

Documentation for the **Your Council** front-end framework for local government websites.
It explains the design system and shows every component as a live preview with copyable markup.

This is documentation for Stage 1: black, white and grey wireframes.
It uses plain HTML, CSS and vanilla JavaScript. There is no build step and no dependencies.

## View it locally

Open `index.html` in a browser, or serve the folder with a local web server:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000/>.

## Pages

| File | Page |
| --- | --- |
| `index.html` | Overview |
| `components.html` | Component library with live previews |
| `tokens.html` | Design tokens |
| `roadmap.html` | Progress and roadmap |
| `404.html` | Page not found |

`js/docs.js` builds the copyable code samples. It is documentation tooling only; no demo page loads it.

## Shared files

`css/styles.css` and `js/components.js` also exist in the `your-council-wireframes-demo` repo.
Keep the two copies byte-identical: change a component in both repos in the same commit.

The full design record is in `DESIGN.md` in the `your-council-design` repo.

## Deploy

Spacefast starts builds by hand for now. Auto build is off.
To publish a change:

1. Commit and push to `main`.
2. Open the Spacefast Builds page and click **Build Now**.

Live site: <https://your-council-wireframes-docs.space.fast/>
