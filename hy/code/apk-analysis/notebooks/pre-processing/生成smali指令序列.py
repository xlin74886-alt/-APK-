import itertools

def generate_combinations(s, m):
    # 生成所有可能的m个字符的组合，允许字符重复
    return [''.join(comb) for comb in itertools.product(s, repeat=m)]

def write_to_file(combinations, filename):
    # 将组合写入到文本文件中
    with open(filename, 'w') as f:
        for comb in combinations:
            f.write(comb + '\n')

def make(m=2):
    # 用户输入字符串和需要抽取的字符数m
    input_string = "MRGITPV"

    # 生成组合
    combinations = generate_combinations(input_string, m)

    # 指定输出文件名
    output_filename = "./combinations_" + str(m) + ".txt"

    write_to_file(combinations, output_filename)

    # 写入文件
    print(f"所有组合已写入到文件 {output_filename}")

if __name__ == '__main__':
    make(6)