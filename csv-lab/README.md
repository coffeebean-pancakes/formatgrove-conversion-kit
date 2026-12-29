# CSV reading lab

Extract the folder and open index.html in a browser. The quiz runs offline. Use lesson.md for paper copies and the answer key.

To embed the exercise, copy both asset files to the same directory as your page and include this markup once. Add more fg-csv-lab elements for independent copies.

```html
<link rel="stylesheet" href="csv-lab.css">
<script defer src="csv-lab.js"></script>
<fg-csv-lab>Enable JavaScript for the CSV quiz.</fg-csv-lab>
```

The component needs no package manager or external service. It uses light DOM so a host stylesheet can affect it. Set data-theme="dark" or data-theme="light" on a parent for a fixed theme. Otherwise it follows the system. Reloading resets answers. No responses leave the component.

You can copy, adapt and redistribute these five files for teaching and documentation. Optional source link for a course page or README

[Reading field notes in CSV](https://formatgrove.com/csv-reading-lab?via=lesson)
