from math import log10


def analyze(levels, threshold):
    min_level = levels[0]
    max_level = levels[0]
    total_q = 0.0
    count_gromk = 0
    first_gromk = None
    last_gromk = None
    start = 0
    dlit = 0
    sum_q_frag = 0.0
    best_start = 0
    best_len = 0
    best_q = 0.0

    for i, level in enumerate(levels):
        q = 10 ** (level / 10)
        total_q += q

        if level < min_level:
            min_level = level
        if level > max_level:
            max_level = level

        if level >= threshold:
            count_gromk += 1
            if first_gromk is None:
                first_gromk = i
            last_gromk = i

            if dlit == 0:
                start = i
            dlit += 1
            sum_q_frag += q

            if dlit > best_len:
                best_start = start
                best_len = dlit
                best_q = sum_q_frag
        else:
            dlit = 0
            sum_q_frag = 0.0

    total_leq = 10 * log10(total_q / len(levels))

    if best_len > 0:
        best_end = best_start + best_len - 1
        best_leq = 10 * log10(best_q / best_len)
    else:
        best_start = None
        best_end = None
        best_leq = None

    return min_level, max_level, total_leq, count_gromk, first_gromk, last_gromk, best_start, best_end, best_leq


def main():
    threshold = float(input())
    levels = [float(x) for x in input().split()]

    if len(levels) == 0:
        print('Нет записи')
        return

    min_level, max_level, total_leq, count_gromk, first_gromk, last_gromk, best_start, best_end, best_leq = analyze(levels, threshold)

    print(f'Уровень: от {min_level:.1f} до {max_level:.1f} дБ')
    print(f'Эквивалентный уровень записи: {total_leq:.1f} дБ')
    print(f'Громких секунд: {count_gromk}')

    if count_gromk == 0:
        print('Первая громкая секунда: нет')
        print('Последняя громкая секунда: нет')
        print('Самый длинный фрагмент: нет')
        print('Эквивалентный уровень фрагмента: нет')
    else:
        print(f'Первая громкая секунда: {first_gromk}')
        print(f'Последняя громкая секунда: {last_gromk}')
        print(f'Самый длинный фрагмент: {best_start}-{best_end}')
        print(f'Эквивалентный уровень фрагмента: {best_leq:.1f} дБ')


main()
