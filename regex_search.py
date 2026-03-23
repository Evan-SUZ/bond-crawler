import re

def reg_search(text, regex_list):
    result = {}
    for item in regex_list:
        for key, pattern in item.items():
            matches = re.findall(pattern, text, re.DOTALL)
            if matches:
                if len(matches) == 1 and isinstance(matches[0], str):
                    result[key] = matches[0]
                else:
                    result[key] = matches
    return [result] if result else []

if __name__ == "__main__":
    text = '''
    标的证券：本期发行的证券为可交换为发行人所持中国长江电力股份
    有限公司股票（股票代码：600900.SH，股票简称：长江电力）的可交换公司债
    券。
    换股期限：本期可交换公司债券换股期限自可交换公司债券发行结束
    之日满 12 个月后的第一个交易日起至可交换债券到期日止，即 2023 年 6 月 2
    日至 2027 年 6 月 1 日止。
    '''

    regex_list = [{
        '标的证券': r'股票代码：([^，]+)',
        '换股期限': r'(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日\s*至\s*(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日'
    }]

    matched = reg_search(text, regex_list)

    if matched and '换股期限' in matched[0]:
        raw = matched[0]['换股期限']
        if isinstance(raw, tuple) and len(raw) == 6:
            start = f"{raw[0]}-{int(raw[1]):02d}-{int(raw[2]):02d}"
            end = f"{raw[3]}-{int(raw[4]):02d}-{int(raw[5]):02d}"
            matched[0]['换股期限'] = [start, end]

    print(matched)