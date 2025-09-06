def camel_to_snake(camel_case):
    result = [camel_case[0].lower()]

    for char in camel_case[1:]:
        if char.isupper():
            result.extend(['_', char.lower()])
        else:
            result.append(char)

    return ''.join(result)

x = input("camelCase: ")
print(f"snake_case: {camel_to_snake(x)}")



