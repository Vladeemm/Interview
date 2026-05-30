from stack import Stack


def mirror_bracket(symbols):
    """Переворачивает скобки на противоположные"""
    str1 = '(){}[]'
    str2 = ')(}{]['
    for index, sign in enumerate(str1):
        if symbols == sign:
            return str2[index]
    return None


def balancing_brackets(string):
    """Проверяет сбалансированность скобок"""
    stack = Stack()
    if len(string) % 2 == 0:
        for symbol in string:
            if symbol not in '}])':
                stack.push(symbol)
            elif stack.peek() == mirror_bracket(symbol):
                stack.pop()
        if stack.is_empty():
           result = "Последовательность скобок сбалансирована"
        else:
           result = "Несбалансированные последовательности"
    else:
        result = "Несбалансированные последовательности"
    return result

print(balancing_brackets("(((([{}]))))"))
print(balancing_brackets("[([])((([[[]]])))]{()}"))
print(balancing_brackets("{{[()]}}"))
print(balancing_brackets("}{}"))
print(balancing_brackets("{{[(])]}}"))
print(balancing_brackets("[[{())}]"))
