import codecs
import json
import uuid

import pandas as pd

def change_to_uuid_with_parent(filename):
    with codecs.open(filename, 'r', "utf_8_sig") as f:
        data = json.load(f)
    for role in data:
        if isinstance(role['pk'], int):
            old_pk = role['pk']
            new_pk = uuid.uuid4().__str__()
            role['pk'] = new_pk
            for other_role in data:
                if other_role['fields']['parent'] == old_pk:
                    other_role['fields']['parent'] = new_pk
    
    with codecs.open(filename, 'w', "utf_8_sig") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def change_to_uuid(filename):
    with codecs.open(filename, 'r', "utf_8_sig") as f:
        data = json.load(f)
    for obj in data:
        if isinstance(obj['pk'], int):
            obj['pk'] = uuid.uuid4().__str__()
    
    with codecs.open(filename, 'w', "utf_8_sig") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def change_districts(district_filename, region_filename):
    with codecs.open(district_filename, 'r', "utf_8_sig") as f:
        district_data = json.load(f)
        
    with codecs.open(region_filename, 'r', "utf_8_sig") as f:
        region_data = json.load(f)
        
    for district in district_data:
        if isinstance(district['pk'], int):
            district['new_pk'] = uuid.uuid4().__str__()
        
    for region in region_data:
        if isinstance(region['pk'], int):
            region['pk'] = uuid.uuid4().__str__()
        if isinstance(region['fields']['federal_district'], int):
            for district in district_data:
                if district['pk'] == region['fields']['federal_district']:
                    region['fields']['federal_district'] = district['new_pk']
                    break
    
    for district in district_data:
        if isinstance(district['pk'], int):
            district['pk'] = district['new_pk']
            del district['new_pk']
    
    with codecs.open(district_filename, 'w', "utf_8_sig") as f:
        json.dump(district_data, f, indent=4, ensure_ascii=False)
    
    with codecs.open(region_filename, 'w', "utf_8_sig") as f:
        json.dump(region_data, f, indent=4, ensure_ascii=False)
    

def main():
    df = pd.read_csv('./x_data/user.csv')
    df['id'] = df['id'].apply(lambda x: uuid.uuid4().__str__())
    df.to_csv('./x_data/user_uuid.csv', ",", index=False)


main()