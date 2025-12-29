def koch_curve(level):
    """
    F - рух вперед
    + - поворот вліво
    - - поворот вправо
    """
    if level == 0:
        return "F"

    prev = koch_curve(level - 1)
    return prev + "+" + prev + "--" + prev + "+" + prev


def koch_snowflake(level):

    curve = koch_curve(level)
    return curve + "--" + curve + "--" + curve


if __name__ == "__main__":
    level = int(input("Введіть рівень рекурсії: "))

    result = koch_snowflake(level)

    print("\nСніжинка Коха (текстове представлення):\n")
    print(result)
    print("\nДовжина рядка:", len(result))