# Reading field notes in CSV

Allow five minutes. Have learners mark each field boundary on paper, then compare their predictions in pairs. In this activity each tag is text and the first record is a header.

## Questions

1. How many fields are in the observation?

```csv
tag,site,count
007,"Bay, East",4
```

2. How many observations follow the header?

```csv
tag,note
007,"calm
then rain"
008,sunny
```

3. What text belongs in the note?

```csv
tag,note
007,"Sign reads ""Closed"""
```

4. Which tag has no count recorded?

```csv
tag,count,note
007,0,
008,,fog
```

## Instructor key

1. Three. The quoted comma is part of the site name.
2. Two. A line break inside the quoted note is part of the value.
3. Sign reads "Closed". A doubled quote represents one quote inside a quoted field.
4. Tag 008. Zero is recorded for 007. Ask what the field team uses an empty cell to mean before analyzing it.

Exit question — Where would splitting every line at every comma first go wrong? Ask learners to point to the comma after Bay.

[Interactive version](https://formatgrove.com/csv-reading-lab?via=lesson)
