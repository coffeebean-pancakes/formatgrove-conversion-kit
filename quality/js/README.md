# FormatGrove Quality for JavaScript

Install the downloaded archive with `npm install ./formatgrove-quality-1.0.1.tgz` in a Node 18+ project. From the suite folder, use `npm install ./js`. No registry account or service key is needed.

```js
import { validateCsv, validateRows } from 'formatgrove-quality'
const profile = { version: 1, name: 'Codes', rules: [{ column: 'sku', type: 'unique' }] }
console.log(validateCsv('sku\n001\n001', profile).details) // [[1, 3]]
console.log(validateRows([['sku'], ['001']], profile).status) // Passed
```

CommonJS uses `require('formatgrove-quality')`. For browsers, serve index.mjs from your own origin and import it directly. Pass a tab as the third argument for TSV. Text parsing uses Papa Parse (see NOTICE). The library includes TypeScript declarations. The CLI takes a file path followed by a rules path. [Full guide](https://formatgrove.com/developer-integrations).
