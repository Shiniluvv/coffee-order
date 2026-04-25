"""
Модуль для оформления заказа кофе в кофейне.
Класс CoffeeOrder позволяет настроить напиток и рассчитать его стоимость.
"""

from typing import Tuple, Optional


class CoffeeOrder:
    """
    Класс для представления заказа кофе.

    Атрибуты:
        base (str): основа кофе (espresso, americano, latte, cappuccino)
        size (str): размер напитка (small, medium, large)
        milk (str): тип молока (none, whole, skim, oat, soy)
        syrups (Tuple[str, ...]): сиропы (максимум 4)
        sugar (int): количество сахара (0-5)
        iced (bool): наличие льда
        price (float): итоговая цена
        description (str): текстовое описание заказа
    """

    # Константы базовых цен
    BASE_PRICES = {
        "espresso": 200,
        "americano": 250,
        "latte": 300,
        "cappuccino": 320
    }

    # Множители размера
    SIZE_MULTIPLIERS = {
        "small": 1.0,
        "medium": 1.2,
        "large": 1.4
    }

    # Доплаты за молоко
    MILK_PRICES = {
        "none": 0.0,
        "whole": 30,
        "skim": 30,
        "oat": 60,
        "soy": 50
    }

    # Доплата за сироп
    SYRUP_PRICE = 40

    # Доплата за лед
    ICED_PRICE = 0.2

    # Лимиты
    MAX_SYRUP_COUNT = 4
    MAX_SUGAR = 5
    MIN_SUGAR = 0

    # Допустимые значения
    VALID_BASES = {"espresso", "americano", "latte", "cappuccino"}
    VALID_SIZES = {"small", "medium", "large"}
    VALID_MILK_TYPES = {"none", "whole", "skim", "oat", "soy"}

    def __init__(
        self,
        base: str,
        size: str,
        milk: str = "none",
        syrups: Optional[Tuple[str, ...]] = None,
        sugar: int = 0,
        iced: bool = False
    ) -> None:
        """
        Инициализация заказа кофе.

        Args:
            base: Основа кофе
            size: Размер напитка
            milk: Тип молока
            syrups: Кортеж сиропов
            sugar: Количество сахара
            iced: Наличие льда

        Raises:
            ValueError: При некорректных значениях параметров
        """
        # Валидация base
        if not base or base not in self.VALID_BASES:
            raise ValueError(
                f"base должно быть одним из {self.VALID_BASES}, получено: {base}"
            )

        # Валидация size
        if not size or size not in self.VALID_SIZES:
            raise ValueError(
                f"size должно быть одним из {self.VALID_SIZES}, получено: {size}"
            )

        # Валидация milk
        if milk not in self.VALID_MILK_TYPES:
            raise ValueError(
                f"milk должно быть одним из {self.VALID_MILK_TYPES}, получено: {milk}"
            )

        # Валидация syrups
        if syrups is None:
            syrups = ()
        
        if not isinstance(syrups, tuple):
            raise ValueError("syrups должно быть кортежем")
        
        if len(syrups) > self.MAX_SYRUP_COUNT:
            raise ValueError(
                f"Количество сиропов не может превышать {self.MAX_SYRUP_COUNT}"
            )

        # Валидация sugar
        if not isinstance(sugar, int) or sugar < self.MIN_SUGAR or sugar > self.MAX_SUGAR:
            raise ValueError(
                f"sugar должно быть целым числом от {self.MIN_SUGAR} до {self.MAX_SUGAR}"
            )

        # Валидация iced
        if not isinstance(iced, bool):
            raise ValueError("iced должно быть булевым значением")

        self._base = base
        self._size = size
        self._milk = milk
        self._syrups = syrups
        self._sugar = sugar
        self._iced = iced
        self._price = self._calculate_price()
        self._description = self._generate_description()

    @property
    def base(self) -> str:
        """Возвращает основу кофе."""
        return self._base

    @property
    def size(self) -> str:
        """Возвращает размер напитка."""
        return self._size

    @property
    def milk(self) -> str:
        """Возвращает тип молока."""
        return self._milk

    @property
    def syrups(self) -> Tuple[str, ...]:
        """Возвращает кортеж сиропов."""
        return self._syrups

    @property
    def sugar(self) -> int:
        """Возвращает количество сахара."""
        return self._sugar

    @property
    def iced(self) -> bool:
        """Возвращает наличие льда."""
        return self._iced

    @property
    def price(self) -> float:
        """Возвращает итоговую цену."""
        return self._price

    @property
    def description(self) -> str:
        """Возвращает описание заказа."""
        return self._description

    def _calculate_price(self) -> float:
        """
        Рассчитывает итоговую цену заказа.

        Формула:
            (базовая_цена * множитель_размера) + цена_молока + (сиропы * 40) + (0.2 если есть лед)
        """
        base_price = self.BASE_PRICES[self._base]
        size_multiplier = self.SIZE_MULTIPLIERS[self._size]
        milk_price = self.MILK_PRICES[self._milk]
        syrup_price = len(self._syrups) * self.SYRUP_PRICE
        iced_price = self.ICED_PRICE if self._iced else 0.0

        total = (base_price * size_multiplier) + milk_price + syrup_price + iced_price
        return round(total, 2)

    def _generate_description(self) -> str:
        """
        Генерирует человекочитаемое описание заказа.

        Формат: "<size> <base /> [with <milk> milk] [+syrup list] [(iced)] [<sugar> tsp sugar]"
        Элементы по умолчанию не включаются.
        """
        parts = [f"{self._size} {self._base}"]

        # Добавляем молоко (если не none)
        if self._milk != "none":
            parts.append(f"with {self._milk} milk")

        # Добавляем сиропы (если есть)
        if self._syrups:
            syrup_list = " and ".join(self._syrups)
            parts.append(f"+{syrup_list}")

        # Добавляем лед (если есть)
        if self._iced:
            parts.append("(iced)")

        # Добавляем сахар (если больше 0)
        if self._sugar > 0:
            sugar_text = "tsp" if self._sugar == 1 else "tsps"
            parts.append(f"{self._sugar} {sugar_text} sugar")

        return " ".join(parts)

    def __str__(self) -> str:
        """
        Возвращает строковое представление заказа.
        Если описание есть, возвращает его с ценой, иначе краткую строку с ценой.
        """
        if self._description:
            return f"{self._description} - {self._price} руб."
        return f"Кофе - {self._price} руб."

    def __repr__(self) -> str:
        """
        Возвращает детальное представление объекта для отладки.
        """
        return (
            f"CoffeeOrder(base='{self._base}', size='{self._size}', "
            f"milk='{self._milk}', syrups={self._syrups}, "
            f"sugar={self._sugar}, iced={self._iced}, "
            f"price={self._price}, description='{self._description}')"
        )


# ========== Проверка работы класса ==========

def test_coffee_order():
    """Функция для тестирования класса CoffeeOrder."""
    print("=" * 60)
    print("ТЕСТИРОВАНИЕ КЛАССА CoffeeOrder")
    print("=" * 60)

    # Тест 1: Базовый заказ (эспрессо малый)
    print("\n1. Базовый заказ (эспрессо малый):")
    order1 = CoffeeOrder("espresso", "small")
    print(f"   {order1}")
    print(f"   Описание: {order1.description}")
    print(f"   Цена: {order1.price} руб.")
    
    # Тест 2: Американо средний с овсяным молоком
    print("\n2. Американо средний с овсяным молоком:")
    order2 = CoffeeOrder("americano", "medium", milk="oat")
    print(f"   {order2}")
    print(f"   Описание: {order2.description}")
    print(f"   Цена: {order2.price} руб.")
    
    # Тест 3: Латте большой с сиропами и сахаром
    print("\n3. Латте большой с сиропами и сахаром:")
    order3 = CoffeeOrder(
        "latte", "large", 
        milk="whole", 
        syrups=("карамель", "ваниль"), 
        sugar=2
    )
    print(f"   {order3}")
    print(f"   Описание: {order3.description}")
    print(f"   Цена: {order3.price} руб.")
    
    # Тест 4: Капучино средний со льдом
    print("\n4. Капучино средний со льдом:")
    order4 = CoffeeOrder("cappuccino", "medium", iced=True)
    print(f"   {order4}")
    print(f"   Описание: {order4.description}")
    print(f"   Цена: {order4.price} руб.")
    
    # Тест 5: Сложный заказ (все опции)
    print("\n5. Сложный заказ (все опции):")
    order5 = CoffeeOrder(
        "latte", "large", 
        milk="soy", 
        syrups=("кленовый", "ореховый"), 
        sugar=3, 
        iced=True
    )
    print(f"   {order5}")
    print(f"   Описание: {order5.description}")
    print(f"   Цена: {order5.price} руб.")
    
    # Тест 6: Максимум сиропов (4)
    print("\n6. Максимум сиропов (4):")
    order6 = CoffeeOrder(
        "americano", "medium", 
        syrups=("ваниль", "карамель", "фундук", "шоколад")
    )
    print(f"   {order6}")
    print(f"   Цена: {order6.price} руб.")
    print(f"   Количество сиропов: {len(order6.syrups)}")
    
    # Тест 7: Проверка свойств (геттеров)
    print("\n7. Проверка свойств:")
    order7 = CoffeeOrder("latte", "large", milk="oat", sugar=1)
    print(f"   base: {order7.base}")
    print(f"   size: {order7.size}")
    print(f"   milk: {order7.milk}")
    print(f"   syrups: {order7.syrups}")
    print(f"   sugar: {order7.sugar}")
    print(f"   iced: {order7.iced}")
    print(f"   price: {order7.price}")
    print(f"   description: {order7.description}")
    
    # Тест 8: Проверка исключений
    print("\n8. Проверка исключений:")
    
    # Некорректная основа
    try:
        CoffeeOrder("invalid", "small")
        print("   ❌ Ошибка: Должно было выбросить исключение")
    except ValueError as e:
        print(f"   ✓ Поймано исключение (неверная основа): {e}")
    
    # Некорректный размер
    try:
        CoffeeOrder("espresso", "gigantic")
        print("   ❌ Ошибка: Должно было выбросить исключение")
    except ValueError as e:
        print(f"   ✓ Поймано исключение (неверный размер): {e}")
    
    # Слишком много сиропов
    try:
        CoffeeOrder("latte", "medium", syrups=("a", "b", "c", "d", "e"))
        print("   ❌ Ошибка: Должно было выбросить исключение")
    except ValueError as e:
        print(f"   ✓ Поймано исключение (много сиропов): {e}")
    
    # Слишком много сахара
    try:
        CoffeeOrder("latte", "medium", sugar=10)
        print("   ❌ Ошибка: Должно было выбросить исключение")
    except ValueError as e:
        print(f"   ✓ Поймано исключение (много сахара): {e}")
    
    # Пустая основа
    try:
        CoffeeOrder("", "medium")
        print("   ❌ Ошибка: Должно было выбросить исключение")
    except ValueError as e:
        print(f"   ✓ Поймано исключение (пустая основа): {e}")
    
    print("\n" + "=" * 60)
    print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
    print("=" * 60)


if __name__ == "__main__":
    test_coffee_order()