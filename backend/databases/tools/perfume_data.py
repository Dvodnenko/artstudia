from backend.schemas.enums.currency import PriceCurrencyEnum

data_photos = {
    "Back to Black By Kilian.png": {
        "title": "Back to Black By Kilian",
        "price": 3200,
        "currency": PriceCurrencyEnum.uah,
        "available": 3,
        "weight": 0.5,
        "volume": [0.4],
        "description": (
            "Пʼянкий, медово-тютюновий характер з вишневою кислинкою та ванільною мʼякістю. "
            "Густий старт і тепла деревна база. Унісекс."
        ),
        "first_notes": ["honey", "cherry", "spice"],
        "perfume_heart": ["tobacco", "cedar", "vanilla"],
        "last_notes": ["amber", "tonka", "woody"],
        "sex": ["unisex"],
        "nature_of_the_aroma": ["sweet", "woody", "warm"]
    },

    "Changing Constance Penhaligon's.png": {
        "title": "Changing Constance Penhaligon's",
        "price": 2950,
        "currency": PriceCurrencyEnum.uah,
        "available": 2,
        "weight": 0.5,
        "volume": [0.75],
        "description": (
            "Пряно-гурманський характер: теплі спеції, карамельні відтінки і ваніль у мʼякій деревній базі."
        ),
        "first_notes": ["cardamom", "pimento", "citrus"],
        "perfume_heart": ["caramel", "vanilla", "musk"],
        "last_notes": ["sandalwood", "amber", "woody"],
        "sex": ["women", "unisex"],
        "nature_of_the_aroma": ["spicy", "gourmand", "warm"]
    },

    "Tom Ford Cherry.png": {
        "title": "Tom Ford Cherry",
        "price": 3100,
        "currency": PriceCurrencyEnum.uah,
        "available": 4,
        "weight": 0.5,
        "volume": [0.5],
        "description": (
            "Яскрава вишня з мигдальним акцентом, тепла бальзамічна база та ванільний шлейф."
        ),
        "first_notes": ["cherry", "almond", "liquor"],
        "perfume_heart": ["jasmine", "rose", "spice"],
        "last_notes": ["tonka", "balsamic", "vanilla"],
        "sex": ["unisex"],
        "nature_of_the_aroma": ["fruity", "gourmand", "sweet"]
    },

    "Tricheuse Prima Materia.png": {
        "title": "Tricheuse Prima Materia",
        "price": 2700,
        "currency": PriceCurrencyEnum.uah,
        "available": 5,
        "weight": 0.5,
        "volume": [0.5],
        "description": (
            "Елегантна квітково-деревна композиція з мʼякими смолистими відтінками."
        ),
        "first_notes": ["citrus", "green", "spice"],
        "perfume_heart": ["floral", "iris", "musk"],
        "last_notes": ["amber", "vetiver", "woody"],
        "sex": ["women", "unisex"],
        "nature_of_the_aroma": ["floral", "woody", "resinous"]
    },

    "Vicebomb Simone Andreoli.png": {
        "title": "Vicebomb Simone Andreoli",
        "price": 2850,
        "currency": PriceCurrencyEnum.uah,
        "available": 3,
        "weight": 0.5,
        "volume": [0.75],
        "description": (
            "Насичений гурманський аромат: цукрово-ванільні акорди з теплим деревним фоном."
        ),
        "first_notes": ["sugar", "coconut", "fruity"],
        "perfume_heart": ["vanilla", "tonka", "cream"],
        "last_notes": ["amber", "musk", "sandalwood"],
        "sex": ["unisex"],
        "nature_of_the_aroma": ["gourmand", "sweet", "warm"]
    },
}
