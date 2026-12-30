# btp: "Breathing Through Paper" Website

`btp` is a static site generator that creates an image gallery website. It is not intended to be general-purpose. The scripts contained here are designed to output the generated files into a directory here referred to as `website_base_dir`.

## Setup

This project uses `uv` to manage dependences. See the `uv` website on how to install it.

Run `uv sync` to install dependencies.

Create the output directory (`website_base_dir`).

If the images are in heic format run the following to collect heic images,
convert them to jpeg and create thumbnails:

```
uv run ./src/btp/scripts/collect_works.py heic_dir website_base_dir
```

Now create a CSV file with information about the images. An example file is in
`./examples/works.csv`.

Now you can run the main script, `generate_website.py`:

```
uv run ./src/btp/scripts/generate_website.py website_base_dir works.csv
```