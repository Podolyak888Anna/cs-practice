import json

def csv_to_records(text):
    data = []
    lines = text.strip().split('\n')
    if not lines:
        return data
        
    head = [h.strip() for h in lines[0].split(",")] 
    
    for line in lines[1:]:
        if not line.strip():
            continue
        values = line.split(",")
        record = {}
        for i in range(len(head)):
            if i < len(values):
                record[head[i]] = values[i].strip()
            else:
                record[head[i]] = ""
        data.append(record)
    return data


def parse_settings(lines):
    records = {}
    current_list_key = None
    
    for line in lines:
        # Убираем комментарий в конце строки (всё после #)
        line = line.split('#', 1)[0].strip()
        
        # Если строка пустая — пропускаем
        if not line:
            continue
            
        # Если это элемент списка
        if line.startswith('-'):
            if current_list_key:
                val = line[1:].strip()
                records[current_list_key].append(val)
            continue
            
        # Если это пара ключ: значение
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            
            if not value:
                current_list_key = key
                records[key] = []
            else:
                current_list_key = None
                
                # Проверяем булевы значения
                if value.lower() in ('true', 'yes'):
                    records[key] = True
                elif value.lower() in ('false', 'no'):
                    records[key] = False
                else:
                    # Заменяем запятую на точку для чисел
                    value_num = value.replace(',', '.')
                    try:
                        if '.' in value_num:
                            records[key] = float(value_num)
                        else:
                            records[key] = int(value_num)
                    except ValueError:
                        records[key] = value
    return records


def merge_by_key(rows, extra, key='id'):
    result = []
    for row in rows:
        new_row = dict(row)
        row_key = new_row.get(key)
        
        if row_key in extra:
            extra_data = extra[row_key]
            for k, v in extra_data.items():
                if k not in new_row:
                    new_row[k] = v
                    
        result.append(new_row)
    return result


def records_to_json(records):
    return json.dumps(records, sort_keys=True, indent=2, ensure_ascii=False) 

def merge_by_key(rows, extra, key='id'):
    result = []
    for row in rows:
        new_row = dict(row)
        row_key = new_row.get(key)
        
        if row_key in extra:
            extra_data = extra[row_key]
            for k, v in extra_data.items():
                if k not in new_row:
                    new_row[k] = v
                    
        result.append(new_row)
    return result


def records_to_json(records):
    return json.dumps(records, sort_keys=True, indent=2, ensure_ascii=False)


