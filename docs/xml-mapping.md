# Keep the order number and both line items

An XML element can carry an attribute and several children with the same name. A dictionary that assigns each child name just once will silently discard a line item.

```xml
<order id="007"><line>Tea</line><line>Coffee</line></order>
```

The [expected JSON](../fixtures/xml-to-json/expected.json) uses `@id` for the attribute and an array for repeated lines. The following Python example applies that mapping to the sample order.

```python
import json
import xml.etree.ElementTree as ET
from pathlib import Path

root = ET.parse("fixtures/xml-to-json/input.xml").getroot()
order = {"@id": root.attrib["id"], "line": [n.text for n in root.findall("line")]}
Path("actual.json").write_text(json.dumps({"order": order}), encoding="utf-8")
```

Check the output with `python3 check.py xml-to-json actual.json`. This small parser assumes the order structure shown above. For the [entity fixture](../fixtures/xml-entities), the element has both an attribute and text. FormatGrove puts the text in `#text` and decodes `&amp;` once. Try both cases in [XML to JSON](https://formatgrove.com/xml-to-json) with the whole document selected.
