'''
Первая реализация
'''

import random
from collections import Counter

def print_matrix(matrix):
    '''
    Вывод матрицы
    '''
    if not matrix:
        print('Матрица пуста')
        return
    max_width = max(len(str(elem)) for row in matrix for elem in row) if matrix else 1
    for row in matrix:
        print('  '+ ' '.join(f'{elem:>{max_width}}' for elem in row))
    print()

def get_matrix_size():
    '''
    Ввод ращмерности матрицы
    '''
    try:
        rows = int(input('Введите количество строк (высота): '))
        cols = int(input('Введите количество столбцов (ширина): '))
        if rows <= 0 or cols <= 0:
            print('Размеры должны быть положительными.')
            return None, None
        return rows, cols
    except ValueError:
        print('Ошибка ввода. Введите целые числа.')
        return None, None

def create_matrix_manual(rows, cols):
    '''
    Ввод элементов матрциы
    '''
    matrix = []
    print('Введите элементы массива:')
    for i in range(rows):
        row = []
        for j in range(cols):
            while True:
                try:
                    val = int(input(f'Элемент [{i}][{j}]: '))
                    row.append(val)
                    break
                except ValueError:
                    print('Ошибка. Введите целое число.')
        matrix.append(row)
    return matrix

def task5(matrix):
    '''
    Выводит на экран элементы массива кратные 5
    '''
    print('Элементы, кратные 5, и их индексы:')
    found = False
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] % 5 == 0 and matrix[i][j] != 0:
                print(f'Элемент {matrix[i][j]} -> индекс [{i}][{j}]')
                found = True
    if not found:
        print("Таких элементов нет.")

def task17(matrix):
    '''
    №17: Упорядочить по возрастанию элементы каждого столбца матрицы.
    '''
    if not matrix:
        return matrix
    rows = len(matrix)
    cols = len(matrix[0])
    
    for j in range(cols):
        for i in range(rows):
            for k in range(rows - 1 - i):
                if matrix[k][j] > matrix[k + 1][j]:
                    matrix[k][j], matrix[k + 1][j] = matrix[k + 1][j], matrix[k][j]
    return matrix

def task24(matrix):
    '''№24: Найти номер строки и столбца максимального элемента.'''
    if not matrix:
        return None, None, None
        
    max_val = matrix[0][0]
    max_row = 0
    max_col = 0
    
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] > max_val:
                max_val = matrix[i][j]
                max_row = i
                max_col = j
                
    return max_val, max_row, max_col

def task28(matrix):
    '''
    №28: Найти все неповторяющиеся элементы двумерного массива.
    '''
    if not matrix:
        return []
    
    all_elements = [elem for row in matrix for elem in row]
    
    counts = Counter(all_elements)
    
    unique_elements = [elem for elem, count in counts.items() if count == 1]
    return unique_elements

def task32(matrix):
    '''
    №32: Удалить строку и столбец, на пересечении которых расположен минимальный элемент.
    '''
    if not matrix:
        return matrix
        
    min_val = matrix[0][0]
    min_row = 0
    min_col = 0
    
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] < min_val:
                min_val = matrix[i][j]
                min_row = i
                min_col = j
                
    print(f'Минимальный элемент: {min_val} (строка {min_row}, столбец {min_col})')
    
    new_matrix = []
    for i in range(len(matrix)):
        if i == min_row:
            continue
        new_row = []
        for j in range(len(matrix[i])):
            if j == min_col:
                continue
            new_row.append(matrix[i][j])
        new_matrix.append(new_row)
        
    return new_matrix

def create_matrix_random(rows, cols):
    '''
    Создать матрицу случайно
    '''
    return [[random.randint(0, 100) for _ in range(cols)] for _ in range(rows)]

def main():
    '''
    Главная функция
    '''
    print('--- Программа для работы с массивами ---')
    print('---      v1.0 (конечная версия)      ---')
    matrix = []
    rows, cols = 0, 0

    while True:
        print('\nМЕНЮ: ')
        print(' 1. Ввод размера массива')
        print(' 2. Создание массива (вручную/автоматически/назад)')
        print(' 3. Просмотр созданного массива')
        print(' 4. Выполнение функций')
        print(' 5. Выход')
        
        choice = input(' [->] Выберите пункт: ')

        if choice == '1':
            rows, cols = get_matrix_size()
            if rows is not None:
                print(f' [*] Размер установлен: {rows}x{cols}')

        elif choice == '2':
            if rows == 0 or cols == 0:
                print(' [!] Сначала введите размер массива (пункт 1).')
                continue
            print(' [?] Как Вы хотите создать массив?')
            print('  1. Вручную')
            print('  2. Автоматически')
            print('  3. Назад')
            sub_choice = input(' [->] Выберите вариант: ')
            if sub_choice == '1':
                matrix = create_matrix_manual(rows, cols)
                print(' [*] Массив создан вручную.')
            elif sub_choice == '2':
                matrix = create_matrix_random(rows, cols)
                print(' [*] Массив создан автоматически.')
            elif sub_choice == '3':
                continue
            else:
                print(' [!] Неверный ввод.')

        elif choice == '3':
            print(' Текущий массив:')
            print_matrix(matrix)

        elif choice == '4':
            if not matrix:
                print(' [!] Сначала создайте массив.')
                continue
            print('\nФУНКЦИИ:')
            print(
                ' 1. Вывести на экран элементы массива, кратные 5, и их индексы.\n'
                ' 2. Составьте программу, упорядочивающую по возрастанию элементы каждого столбца матрицы размером m*n.\n'
                ' 3. Найти номер строки и столбца максимального элемента двумерного массива.\n'
                ' 4. Найти все неповторяющиеся элементы двумерного массива целых чисел.\n'
                ' 5. Удалите из массива строку и столбец, на пересечении которых расположен минимальный элемент.\n'
                ' 6. Выход.'
            )
            command = input(' [->] Введите команду: ')
            if command == '1':
                task5(matrix)
            if command == '2':
                task17(matrix)
            if command == '3':
                max_val, row, col = task24(matrix)
                print(
                    f'  * Максимальное знание: {max_val}\n'
                    f'  * Строка: {row+1}\n'
                    f'  * Столбец: {col+1}'
                )
            if command == '4':
                unique_els = task28(matrix)
                print(f'  {unique_els}')
            if command == '5':
                res = task32(matrix)
                print_matrix(res)
            else:
                continue

        elif choice == '5':
            print('Выход из программы.')
            break
        else:
            print('Неверный ввод. Попробуйте снова.')

if __name__ == '__main__':
    main()
    print('небольшое изменение')
