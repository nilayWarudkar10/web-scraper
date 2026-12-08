import json

def merge_results(results):

    unique_records = []
    seen = set()

    for record in results:

        key = json.dumps(
            record,
            sort_keys=True,
            ensure_ascii=False
        )

        if key not in seen:

            seen.add(key)
            unique_records.append(record)

    return unique_records