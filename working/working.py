import re


def main():
    print(convert(input("Hours: ")))


def convert(s):

    pattern = re.compile(r'^(0?[1-9]|1[0-2])(:[0-5][0-9])?\s?[AaPp][Mm]\s*to\s*(0?[1-9]|1[0-2])(:[0-5][0-9])?\s?[AaPp][Mm]$')

    if not pattern.match(s.strip()):
        raise ValueError



    cleaned_fmt = []
    for part in s.split("to"):
        for div_ampm in part.split():
            cleaned_fmt.append(div_ampm.strip().lower())

    st_time, st_ampm, end_time, end_ampm = cleaned_fmt

    def seperation_time(t):
        if ":" in t:
            time_list = []
            for value in t.split(":"):
                time_list.append(value.strip())
            return time_list
        else:
            return (int(t), '00')
    temp_st = seperation_time(st_time)
    temp_end = seperation_time(end_time)

    st_hr = int(temp_st[0])
    st_min = temp_st[1]
    end_hr = int(temp_end[0])
    end_min = temp_end[1]

    first_time = ""
    second_time = ""




    if len(str(end_hr)) == 1:
        end_hr = int((f"0{end_hr}"))

    if st_ampm.strip().lower() == "am":
        if st_hr == 12:
            first_time = str(f'00:{st_min}')
        else:
            if len(str(st_hr)) == 1:
                st_hr = str((f"0{st_hr}"))
            first_time = str(f'{st_hr}:{st_min}')
    else:
        if st_hr == 12:
            first_time = str(f'12:{st_min}')
        else:
            first_time = str(f'{st_hr + 12}:{st_min}')

    if end_ampm.strip().lower() == "am":
        if end_hr == 12:
            second_time = str(f'00:{end_min}')
        else:
            if len(str(end_hr)) == 1:
                end_hr = str((f"0{end_hr}"))
            second_time = str(f'{end_hr}:{end_min}')

    else:
        if end_hr == 12:
            second_time = str(f'12:{end_min}')
        else:
            second_time = str(f'{end_hr + 12}:{end_min}')


    return (f'{first_time} to {second_time}').strip()


if __name__ == "__main__":
    main()



