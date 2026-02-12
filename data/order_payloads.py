def base_order_payload() -> dict:

    return {
        "firstName": "Alexander",
        "lastName": "Pushkin",
        "address": "г. Москва, ул. Тверская, д. 1",
        "metroStation": 4,
        "phone": "+79990000000",
        "rentTime": 2,
        "deliveryDate": "2026-02-12",
        "comment": "API test order",
    }


def order_payload_with_colors(colors):
    payload = base_order_payload()
    if colors is None:
        return payload
    payload["color"] = colors
    return payload
