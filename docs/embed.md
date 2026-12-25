# Add a working example to a documentation page

Place this HTML next to the CSV sample in your tutorial. The reader can edit the example and download the JSON.

```html
<iframe src="https://formatgrove.com/embed?tool=csv-to-json&amp;theme=auto"
  title="CSV to JSON converter" width="100%" height="570"
  loading="lazy" referrerpolicy="no-referrer"
  sandbox="allow-scripts allow-downloads allow-popups allow-popups-to-escape-sandbox">
</iframe>
```

Use `json-to-csv`, `xml-to-json` or `json-formatter` for other examples. Choose `light`, `dark` or `auto`. The [embed builder](https://formatgrove.com/developers) previews each combination.

The iframe loads resources from FormatGrove. Conversion runs in the browser. Avoid putting any user data in the URL. For documentation platforms that strip iframes, link directly to the [converter](https://formatgrove.com/csv-to-json).
