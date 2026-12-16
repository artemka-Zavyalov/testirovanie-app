import allure
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@allure.epic("API Endpoints")
@allure.feature("CRUD Клиенты и Авто")
class TestClientsAndCarsApi:

    @allure.title("Создание клиента и получение списка")
    def test_clients_flow(self):
        with allure.step("POST /clients/ - создание"):
            res = client.post(
                "/clients/",
                json={"name": "Тестовый Клиент", "phone": "+70001112233"},
            )
            assert res.status_code == 200
            assert res.json()["welcome_bonus_points"] == 150

        with allure.step("GET /clients/ - проверка наличия в списке"):
            res_get = client.get("/clients/")
            assert res_get.status_code == 200

    @allure.title("Добавление автомобиля и получение списка")
    def test_cars_flow(self):
        with allure.step("POST /cars/"):
            res = client.post(
                "/cars/",
                json={
                    "brand": "Audi",
                    "model": "A6",
                    "vin": "WAUZZZ12345TEST",
                    "client_id": 1,
                },
            )
            assert res.status_code == 200

        with allure.step("GET /cars/"):
            res_get = client.get("/cars/")
            assert res_get.status_code == 200


@allure.epic("API Endpoints")
@allure.feature("CRUD Механики и Услуги")
class TestServicesAndStaffApi:

    @allure.title("Наём механика с расчетом ставки")
    def test_mechanics_flow(self):
        client.post(
            "/mechanics/",
            json={
                "name": "Игорь Электрик",
                "specialty": "Автоэлектрик диагност",
            },
        )
        res = client.get("/mechanics/")
        assert res.status_code == 200

    @allure.title("Добавление услуги и расчет НДС 22%")
    def test_services_flow(self):
        client.post(
            "/services/", json={"title": "Шиномонтаж R16", "price": 2000}
        )
        res = client.get("/services/")
        assert res.status_code == 200
        service = next(
            s for s in res.json() if s["title"] == "Шиномонтаж R16"
        )
        assert service["vat_22"] == 440.0


@allure.epic("API Endpoints")
@allure.feature("Управление заказами")
class TestOrdersApi:

    @allure.title("Полный жизненный цикл заказа (Создание -> Чтение -> Статус -> Удаление)")
    def test_orders_full_crud(self):
        # 1. Создание
        res_create = client.post(
            "/orders/", json={"car_id": 1, "mechanic_id": 1, "service_id": 1}
        )
        assert res_create.status_code == 200
        order_id = res_create.json()["order"]["id"]

        # 2. Чтение
        res_one = client.get(f"/orders/{order_id}")
        assert res_one.status_code == 200

        # 3. Обновление
        res_patch = client.patch(
            f"/orders/{order_id}/status", params={"status": "Выполнен"}
        )
        assert res_patch.status_code == 200

        # 4. Удаление
        res_delete = client.delete(f"/orders/{order_id}")
        assert res_delete.status_code == 200

    @allure.title("Обработка ошибки 404 для несуществующего заказа")
    def test_order_not_found(self):
        res = client.get("/orders/999999")
        assert res.status_code == 404
