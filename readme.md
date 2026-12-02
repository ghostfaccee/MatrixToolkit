# MatrixToolkit

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](#)
[![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)](#)
[![Windows](https://custom-icon-badges.demolab.com/badge/Windows-0078D6?logo=windows11&logoColor=white)](#)

Учебная консольная программа на Python для работы с двумерными массивами (матрицами).
Реализует набор типовых операций.

Программа **кроссплатформенная** — работает на **Windows** и **Linux** (а также на macOS),
так как использует только стандартную библиотеку Python и не зависит от ОС.

## Возможности

- **Ввод размера матрицы** — количество строк и столбцов (с валидацией).
- **Создание матрицы** двумя способами:
  - вручную (поэлементный ввод с проверкой на целое число);
  - автоматически (случайные целые числа от 0 до 100).
- **Просмотр матрицы** с выравниванием столбцов.
- **Набор функций обработки:**
  1. Вывод элементов, кратных 5, с их индексами.
  2. Сортировка элементов каждого столбца по возрастанию.
  3. Поиск максимального элемента и его строки/столбца.
  4. Поиск всех неповторяющихся элементов.
  5. Удаление строки и столбца, на пересечении которых стоит минимальный элемент.

## Требования

- **Python 3.8 и выше**
- Сторонние библиотеки **не требуются** (используется только стандартная библиотека: `random`, `collections.Counter`).

### Как проверить версию Python:

**Windows (cmd / PowerShell):**
```powershell
python --version
```

**Linux (bash)**
```bash
python3 --version
```

### Быстрый старт (установка и запуск) на Linux и Windows
**Windows (cmd/powershell):**
```powershell
git clone https://github.com/ghostfaccee/MatrixToolkit.git
cd MatrixToolkit
python main.py
```

**Linux (bash):**
```bash
git clone https://github.com/ghostfaccee/MatrixToolkit.git
cd MatrixToolkit
python3 main.py
```

