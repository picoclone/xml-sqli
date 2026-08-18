# XML SQLi (`xml-sqli`)

**Category:** sql injection · **Difficulty:** medium · **Points:** 300

XML input is shredded into SQL; craft elements that break the query.

## Run it

```bash
docker build -t sparflag/xml-sqli .
# `deca-ai start xml-sqli` (or the web UI) prints the docker run line with your
# SPARFLAG_SERVER + SPARFLAG_INSTANCE_TOKEN
```

## Recover the flag

The delivery blob is XOR-encrypted then base64-encoded. Discover the challenge key, then invert XOR+base64.

The plaintext flag is never written to disk or served — only the encoded delivery blob
is. When you have it:

```bash
deca-ai submit xml-sqli 'sparflag{...}'
```

## Hints

- Inspect how XML fields become SQL literals.
- Inject into an element text node to UNION-select the key.
