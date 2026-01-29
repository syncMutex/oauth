import codecs
import json


def main():
    filename = "./input.json"
    with codecs.open(filename, 'r', "utf_8_sig") as f:
        data = json.load(f)
        for obj in data:
            if obj['fields']['fias_id']:
                obj['pk'] = obj['fields']['fias_id']
    
    with codecs.open(filename, 'w', "utf_8_sig") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

main()