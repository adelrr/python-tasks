def nth_char(words):
    result = ""
    index = 0

    for word in words:
        result += word[index]
        index += 1

    return result


print(nth_char(["yoda", "best", "has"]))