import allure
import pytest
from app.calculations import (
    calculate_average_check,
    calculate_bonus_points,
    calculate_cancellation_penalty,
    calculate_discount,
    calculate_final_price,
    calculate_hourly_rate,
    calculate_mechanic_salary,
    calculate_refund,
    calculate_vat,
    calculate_warranty_days,
)


@allure.epic("Бизнес-логика автосервиса")
@allure.feature("Расчет налогов и скидок")
class TestTaxesAndDiscounts:

    @allure.story("Расчет НДС 22%")
    @allure.title("Проверка стандартной ставки НДС 22%")
    def test_calculate_vat_standard(self):
        with allure.step("Вычисление 22% от 1000 руб"):
            assert calculate_vat(1000.0) == 2200.0

    @allure.story("Расчет НДС 22%")
    @allure.title("Проверка дробной суммы")
    def test_calculate_vat_fractional(self):
        assert calculate_vat(3550.0) == 781.0

    @allure.story("Расчет НДС 22%")
    @allure.title("Проверка нулевой стоимости")
    def test_calculate_vat_zero(self):
        assert calculate_vat(0.0) == 0.0

    @allure.story("Персональные скидки")
    @allure.title("Скидка 0% если меньше двух авто")
    def test_calculate_discount_under_limit(self):
        assert calculate_discount(0) == 0
        assert calculate_discount(1) == 0

    @allure.story("Персональные скидки")
    @allure.title("Скидка 10% для постоянных клиентов (2+ авто)")
    def test_calculate_discount_threshold(self):
        assert calculate_discount(2) == 10
        assert calculate_discount(5) == 10

    @allure.story("Итоговая цена")
    @allure.title("Применение скидки к базовой цене")
    def test_calculate_final_price(self):
        assert calculate_final_price(2000.0, 10) == 1800.0
        assert calculate_final_price(1500.0, 0) == 1500.0


@allure.epic("Бизнес-логика автосервиса")
@allure.feature("Выплаты мастерам и неустойки")
class TestSalariesAndPenalties:

    @allure.story("Зарплата механика")
    @allure.title("Выплата 35% механику от стоимости услуги")
    def test_mechanic_salary(self):
        assert calculate_mechanic_salary(2000.0) == 700.0
        assert calculate_mechanic_salary(1333.0) == 466.55

    @allure.story("Отмена заказа")
    @allure.title("Расчет штрафа 15% и суммы возврата")
    def test_penalty_and_refund(self):
        price = 4500.0
        penalty = calculate_cancellation_penalty(price)
        refund = calculate_refund(price, penalty)
        assert penalty == 675.0
        assert refund == 3825.0
        assert penalty + refund == price


@allure.epic("Бизнес-логика автосервиса")
@allure.feature("Квалификация, гарантия и статистика")
class TestOtherCalculations:

    @allure.story("Гарантийный период")
    @allure.title("Срок гарантии зависит от порога в 3000 руб")
    def test_warranty_days(self):
        assert calculate_warranty_days(2999.0) == 30
        assert calculate_warranty_days(3000.0) == 90
        assert calculate_warranty_days(10000.0) == 90

    @allure.story("Тарифная ставка")
    @allure.title("Почасовая ставка по специальности")
    def test_hourly_rate(self):
        assert calculate_hourly_rate("Главный Моторист") == 2000
        assert calculate_hourly_rate("АВТОЭЛЕКТРИК") == 1800
        assert calculate_hourly_rate("Слесарь") == 1300

    @allure.story("Бонусы")
    @allure.title("Кэшбэк баллами 3%")
    def test_bonus_points(self):
        assert calculate_bonus_points(10000.0) == 300
        assert calculate_bonus_points(25.0) == 0

    @allure.story("Аналитика")
    @allure.title("Расчет среднего чека")
    def test_average_check(self):
        assert calculate_average_check(9000.0, 3) == 3000.0
        assert calculate_average_check(0.0, 0) == 0.0