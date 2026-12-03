def decode(string):
    '''this function decodes the encoded string.'''
    result = []
    count = ""
    for char in string:
        if char.isdigit():
            count += char
        else:
            result.append(char * (int(count) if count else 1))
            count = ""
    return "".join(result)


def encode(string):
    '''this function encodes the string.'''
    res = []
    i = 0
    while i < len(string):
        count = 1
        while i + 1 < len(string) and string[i] == string[i + 1]:
            count += 1
            i += 1
        if count > 1:
            res.append(str(count) + string[i])
        else:
            res.append(string[i])
        i += 1
    return "".join(res)
