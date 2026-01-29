import codecs
import json


def main():
    filename = "./input.json"
    with codecs.open(filename, 'r', "utf_8_sig") as f:
        data = json.load(f)
        counter = 1
        for obj in data:
            obj['pk'] = counter
            counter += 1
    
    with codecs.open(filename, 'w', "utf_8_sig") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

main()