# Five spreadsheet problems in five minutes

Use the fictional files in this folder or open each preloaded example. For a classroom exercise, print worksheet.html and fold the answer key under. No sign-in is required.

## 1. [Keep a comma inside one field](https://formatgrove.com/csv-to-json?via=github#short-01)

Use products.csv. Convert to JSON. How many fields are in the first object?

<details><summary>Check your answer</summary>

Two. The item is “Tote, blue” and the SKU is the string “0012”.

</details>

## 2. [Keep the zeros in a product code](https://formatgrove.com/csv-to-excel?via=github#short-02)

Use products.csv. Convert to XLSX and open that workbook. Check the value in A2.

<details><summary>Check your answer</summary>

A2 contains 0012 as text. Opening the original CSV in a spreadsheet can change it to 12.

</details>

## 3. [Remove one repeated row](https://formatgrove.com/csv-duplicate-remover?via=github#short-03)

Use inventory.csv. Select Entire row and keep the first occurrence. What would matching only on sku discard?

<details><summary>Check your answer</summary>

Keep both 4 and 9. Matching only on sku would lose the second quantity.

</details>

## 4. [Find a change after a sort](https://formatgrove.com/excel-comparison?via=github#short-04)

Use before.xlsx and after.xlsx. Compare the first sheets using sku as the unique key. Which product changed?

<details><summary>Check your answer</summary>

A12 changed from 4 to 9. B90 moved but its quantity stayed at 7.

</details>

## 5. [Convert without a connection](https://formatgrove.com/json-to-csv?via=github#short-05)

Use order.json. While online, choose Save for offline use on the FormatGrove homepage. Wait for confirmation, open JSON to CSV, then disconnect and load the file.

<details><summary>Check your answer</summary>

One row with Pen and 3 under item and qty. Reconnect when finished.

</details>
