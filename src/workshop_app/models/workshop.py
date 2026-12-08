class Workshop:
    def __init__(
        self,
        workshop_id: int,
        title: str, 
        category: str, 
        price: float, 
        description: str,
    ):
        self.workshop_id = workshop_id
        self.title = title
        self.category = category
        self.price = price
        self.description = description

