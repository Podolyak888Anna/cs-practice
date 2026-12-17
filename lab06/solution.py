def count_by_extension(paths):
    extensions = {}
    for path in paths:
        file_name = path.split("/")[-1]
        
        # Ищем последнюю точку
        dot_idx = file_name.rfind('.')
        
        # Если точки нет, ИЛИ точка стоит в самом начале (скрытый файл типа .gitignore),
        # то расширения нет
        if dot_idx <= 0:
            extension = ""
        else:
            extension = file_name[dot_idx + 1:].lower()
            
        extensions[extension] = extensions.get(extension, 0) + 1
    return extensions


def deepest_path(paths):
    if not paths:
        return ""
        
    best_path = ""
    max_depth = -1
    
    for path in paths:
        depth = path.count('/')
        
        if depth > max_depth or (depth == max_depth and path < best_path):
            max_depth = depth
            best_path = path
            
    return best_path

def deepest_path(paths):
    if not paths:
        return ""
        
    best_path = ""
    max_depth = -1
    
    for path in paths:
        depth = path.count('/')
        
        if depth > max_depth or (depth == max_depth and path < best_path):
            max_depth = depth
            best_path = path
            
    return best_path


def human_size(n_bytes):
    if n_bytes < 1024:
        return f"{int(n_bytes)} Б"
        
    units = ["КБ", "МБ", "ГБ", "ТБ"]
    size = float(n_bytes)
    
    for unit in units:
        size = size / 1024.0
        if size < 1024:
            return f"{size:.1f} {unit}"
            
    return f"{size:.1f} ТБ"