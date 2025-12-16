import xml.etree.ElementTree as ET

tree = ET.parse("currency.xml")
root = tree.getroot()

res_dict = {}

for child in root:
    res_dict[child[0].text] = child[1].text

print(res_dict)