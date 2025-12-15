def readline(file_name):
    with open(file_name, 'r', encoding='utf-8') as f:
        for line in f:
            yield line.strip()


