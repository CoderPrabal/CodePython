def index_to_excel_solution(index):
    column_name = ''
    while index > 0:
        index = index - 1
        column_name = chr(index % 26 + 65) + column_name
        index //= 26
    return column_name


print(index_to_excel_solution(28))


def index_to_column(index):
    column = ""
    while index > 0:
        index, remainder = divmod(index - 1, 26)
        column = chr(65 + remainder) + column
    return column


