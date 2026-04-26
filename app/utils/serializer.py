from bson import ObjectId

def clean_mongo(data):
    if isinstance(data, list):
        return [clean_mongo(item) for item in data]

    if isinstance(data, dict):
        new_data = {}
        for k, v in data.items():
            if isinstance(v, ObjectId):
                new_data[k] = str(v)
            else:
                new_data[k] = clean_mongo(v)
        return new_data

    return data