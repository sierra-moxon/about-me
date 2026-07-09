<a href="https://github.com/linkml/linkml-project-copier"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-teal.json" alt="Copier Badge" style="max-width:100%;"/></a>

# about-me

Sierra Moxon's career profile (CV) website. The site content is driven by a
[LinkML](https://linkml.io) schema: the CV lives in a single YAML file, is validated
against the schema, and is rendered into a MkDocs Material site that deploys to GitHub
Pages.

## Website

[https://sierra-moxon.github.io/about-me](https://sierra-moxon.github.io/about-me)

## Updating the CV (the only file you normally edit)

All CV content lives in **[`tests/data/valid/CV-001.yaml`](tests/data/valid/CV-001.yaml)**.
To add a publication, talk, position highlight, project, or skill, edit that file, then:

```bash
just gen-cv     # validate the YAML against the schema and regenerate docs/index.md
just test       # run the full schema + data validation suite
just testdoc    # build and preview the site locally
```

When it looks right, commit and push to `main`:

```bash
git add tests/data/valid/CV-001.yaml docs/index.md
git commit -m "Update CV"
git push
```

The **Deploy docs** GitHub Action then re-validates and redeploys the site automatically.
If the YAML violates the schema, `just test` and the deploy build fail — so the schema is
the guardrail that keeps the published site correct.

To change the *shape* of the CV (add a new field or section), edit the schema at
[`src/about_me/schema/about_me.yaml`](src/about_me/schema/about_me.yaml) and the template at
[`scripts/templates/index.md.j2`](scripts/templates/index.md.j2).

## How it fits together

```
tests/data/valid/CV-001.yaml      # CV content (edit this)
        │  validated against
src/about_me/schema/about_me.yaml  # LinkML schema (the shape)
        │  rendered by
scripts/generate_cv.py + scripts/templates/index.md.j2
        │  writes
docs/index.md                      # the site home page
        │  built + deployed by
just gen-doc → mkdocs gh-deploy (.github/workflows/deploy-docs.yaml)
```

## Repository Structure

* [tests/data/valid/CV-001.yaml](tests/data/valid/CV-001.yaml) - **the CV content (edit this)**
* [scripts/](scripts/) - CV page generator and Jinja2 template
* [docs/](docs/) - mkdocs-managed site
  * `index.md` - generated CV home page (do not edit by hand)
  * [stylesheets/cv.css](docs/stylesheets/cv.css) - CV styling
  * [elements/](docs/elements/) - generated schema documentation ("Data model")
* [src/about_me/schema/](src/about_me/schema) - LinkML schema (the CV data model)
* [src/about_me/datamodel/](src/about_me/datamodel) - generated Python datamodel
* [project/](project/) - auto-generated schema artifacts (do not edit)
* [tests/](tests/) - Python tests + example data (valid / invalid)

## Developer Tools

Command recipes are written for the command runner [just](https://github.com/casey/just/).
Run `just` or `just --list` to see them all. Key recipes: `just install`, `just gen-cv`,
`just gen-doc`, `just test`, `just testdoc`, `just deploy`.

## Credits

This project uses the template [linkml-project-copier](https://github.com/linkml/linkml-project-copier).
