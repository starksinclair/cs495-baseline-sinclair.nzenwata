def normalize_and_count(s: str, token: str):
    normalized_str = s.strip().lower().split()
    count = normalized_str.count(token.strip().lower())
    print(f'Normalized {normalized_str} count: {count}')
    return normalized_str, count

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    normalize_and_count('  Hello   world!  ', 'world!')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
