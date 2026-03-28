def get_files_info(file_names):
    files_info = []
    
    for file_name in file_names:
        file = open(file_name, 'r', encoding='utf-8')
        lines = []
        for line in file:
            line = line.rstrip('\n')
            lines.append(line)
        file.close()
        
        line_count = len(lines)
        files_info.append({
            'name': file_name,
            'count': line_count,
            'content': lines
        })
    
    return files_info


def sort_files_by_lines(files_info):
    for i in range(len(files_info)):
        for j in range(i + 1, len(files_info)):
            if files_info[i]['count'] > files_info[j]['count']:
                files_info[i], files_info[j] = files_info[j], files_info[i]
    return files_info


def merge_files(file_names, output_file):
    files_info = get_files_info(file_names)
    files_info = sort_files_by_lines(files_info)
    
    output = open(output_file, 'w', encoding='utf-8')
    
    for file_info in files_info:
        output.write(file_info['name'] + '\n')
        output.write(str(file_info['count']) + '\n')
        
        for line in file_info['content']:
            output.write(line + '\n')
    
    output.close()


file_names = ['1.txt', '2.txt']
output_file = 'result.txt'

merge_files(file_names, output_file)

result_file = open(output_file, 'r', encoding='utf-8')
for line in result_file:
    print(line.rstrip('\n'))
result_file.close()