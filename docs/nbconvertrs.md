# nbconvertrs

## Synopsis

**nbconvertrs** [*options*] [*source*]

## Description

{program}`nbconvertrs` converts between Markdown/MyST, percent-format Python
scripts, HTML, and Jupyter notebooks ({file}`.ipynb`), and supports
bidirectional text/notebook sync as well as incremental workflow manifests.

See {doc}`cli` for the CLI overview.

## Options

```{program} nbconvertrs
```

````{option} --from <format>
Override input format detection (for example `py:percent`, `myst`, or `ipynb`).
````

````{option} --to <format>
Convert to a single output format (`myst`, `ipynb`, `html`, `py:percent`).
````

````{option} --out-format <formats>
Comma-separated list of output formats (defaults to `myst,ipynb`).
````

````{option} --output <base_path>
Output base path for single-file conversions (format extension is appended).
````

````{option} --stdout
Write rendered output to stdout instead of creating files.
````

````{option} --sync
Synchronize a {file}`.ipynb` notebook with its text pair specified by
{option}`--output` and {option}`--to`.
````

````{option} --transform-cell-split <policy>
Apply cell-splitting policy during conversion (currently `m1`).
````

````{option} --execute
Reserved cell-execution flag (currently errors until kernel execution is wired).
````

### Batch Directory Conversion Options

````{option} --indir <dir>
Recursively convert Markdown and MyST files beneath {file}`<dir>`.
````

````{option} --outdir <dir>
Destination directory for {option}`--indir` conversions (defaults to
`<indir>/converted`).
````

### Workflow and Manifest Options

````{option} --config <toc_yml>
Workflow {file}`_toc.yml` used to locate default manifest and transform
settings.
````

````{option} --manifest <json>
Existing incremental workflow manifest JSON path.
````

````{option} --dry-run
Report stale records without writing output files or updating the manifest.
````

## See Also

{manpage}`docindex(1)`, {doc}`cli`
