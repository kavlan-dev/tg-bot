import requests


class Services:
    @staticmethod
    async def get_random_dog_image():
        try:
            response = requests.get("https://random.dog/woof.json")
            response.raise_for_status()

            data = response.json()

            image_url = data.get("url")
            if not image_url:
                return None

            return image_url
        except requests.exceptions.RequestException as e:
            raise Exception(f"Произошла ошибка при запросе: {e}")
        except ValueError as e:
            raise Exception(f"Ошибка обработки ответа: {e}")
        except Exception as e:
            raise Exception(f"Неизвестная ошибка: {e}")