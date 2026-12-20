# Research Validator

Check structured research notes for missing evidence, placeholder URLs and broken local references, offline.

[RD3N Labs](https://github.com/rd3n-labs) · Python 3.10+ · Standard library only

## Try it

From a terminal with Git and Python installed, run these commands.

```sh
git clone https://github.com/rd3n-labs/research-validator.git
cd research-validator
python validate.py examples/note.md
```

## How to read the result

Use [the sample note](examples/note.md) as a template for an agent or a human researcher. Each card starts with a second-level heading beginning with C- and has six single-line fields. Keep each field on its own line and use a simple Markdown link in Evidence. For a failure example, change log.md to missing.md.

Local sources must be files inside the note directory or its subdirectories. For web links the tool screens basic URL shape and common placeholders offline. It never requests a page or uses GitHub credentials. It does not parse arbitrary Markdown, check anchors or determine whether a source supports a claim.

Exit 0 means the structural checks passed. Exit 1 means a card needs review.

## Tests

```sh
python -m unittest discover -v
```

## Contributing

[Open an issue](https://github.com/rd3n-labs/research-validator/issues) with a small fictional input, the expected result and the actual result. Leave private documents and customer information out of reports.
