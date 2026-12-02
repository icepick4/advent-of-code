def read_file(filename):
    numbers = []
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            couple = line.split(' ')
            number = int(couple[0])
            numbers.append(number)
    
    return numbers

if __name__ == '__main__':
    numbers = read_file('input.txt')
    # print(numbers)
    dico = {}

    for number in numbers:
        if number not in dico:
            dico[number] = numbers.count(number)
    
    dico = {k: v for k, v in sorted(dico.items(), key=lambda item: item[1])}

    # dico = list(dico)[-3::]
    dico = list(dico)[0:3]

    result = dico[0] * dico[1] * dico[2]

    print(result)