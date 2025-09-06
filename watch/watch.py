import re

def main():
    print(parse(input("HTML: ")))


def parse(s):

    # ^ It means negation (NOT) inside square bracket []"
    #  # [] bracket mean match anything inside it
    # pattern = re.compile(r'(?:src=")https?://(?:www\.)?.*?"')


    pattern_match = re.compile(r'iframe|src=|youtube\.com')

    if re.search(r'iframe', s) and re.search(r'src=', s) and re.search(r'youtube\.com', s):
        pattern = re.compile(r'(?<=src=")https?://(?:www\.)?.*?(?=")')

        # Find all matches
        matches = re.findall(pattern, s.strip())
        sentence = " ".join(matches)

        re_pattern = r'\b(/embed|www.)\b'

        result = re.sub(re_pattern, '', sentence)

        short_pattern = re.sub(r'\byoutube.com\b', 'youtu.be', result)

        final_result = re.sub(r'\bhttps?\b', 'https', short_pattern)


        return final_result
    else:
        return None



if __name__ == "__main__":
    main()




